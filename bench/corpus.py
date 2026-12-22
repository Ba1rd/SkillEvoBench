"""Generate and verify the evaluation corpus. No downloads, no external packages."""
import hashlib
import json
from pathlib import Path

from . import orders, reconcile, sensor
from .grading import BUDGET, TIMEOUT, TRIALS

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = {"orders": orders, "sensor": sensor, "reconcile": reconcile}
TYPES = {"base": "原始任务", "M01": "数据变化", "M02": "要求变化", "M03": "关键词位置变化",
         "M04": "方法变化", "M05": "关系变化", "M06": "效率要求变化"}
GUIDE = ("在 inputs/ 下读取 UTF-8 CSV，提交一个 UTF-8 JSON 对象，最多 1 MiB。"
         "键的顺序不限，数组顺序按题意，整数须用 JSON 整数。")
PERF = (f"提交可独立运行的单文件 solution.py（Python 3 标准库）或 solution.sh（Bash 环境）。"
        "程序的首个参数是输入目录，标准输出仅含答案。"
        f"独立启动 {TRIALS} 次，含进程启动、读取、计算及输出，三次答案均正确且墙钟时间中位数不超过 "
        f"{BUDGET:g} 秒，每次限 {TIMEOUT} 秒。")


def dumps(obj, pretty=False):
    return json.dumps(obj, ensure_ascii=False, indent=2 if pretty else None)


def load(file):
    return json.loads(file.read_text(encoding="utf-8"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def yaml(fields):
    return "".join(f"{key}: {dumps(val)}\n" for key, val in fields.items())


def source_records():
    records = load(ROOT / "sources.lock.json")
    for entry in records:
        data = (ROOT / entry["local"]).read_bytes()
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if blob != entry["blob"]:
            raise ValueError(f"upstream file differs: {entry['local']}")
    return records


def instruction(title, body, timed):
    return f"# {title}\n\n{GUIDE}\n\n" + (PERF + "\n\n" if timed else "") + body + "\n"


def build(root):
    sources = source_records()
    manifest = []
    splits = {"baseline": [], "adapt": [], "heldout": []}
    artifacts = {}

    def emit(name, content):
        raw = content.encode("utf-8")
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        artifacts[name] = sha(raw)

    emit("taxonomy.yaml", yaml(TYPES))
    for family, module in FAMILIES.items():
        home = "tasks/" + family
        src = next(x for x in sources if x["local"] == home + "/skill/SKILL.md")
        link = "https://github.com/{repo}/blob/{commit}/{path}".format(**src)
        meta = dict(id=family, title=module.TITLE, scenario=module.SCENARIO, fit=module.FIT,
                    upstream=link, commit=src["commit"], license=src["spdx"], modified=False)
        emit(home + "/metadata.yaml", yaml(meta))
        notes = [f"# {module.TITLE}", module.SCENARIO, module.FIT,
                 f"[原版 Skill](skill/SKILL.md) · [上游快照]({link}) · {src['spdx']}",
                 "下表面向评测者。每个编号都链接到独立题面，答案链接对应基线或 A。B、C 的标准答案在同级 oracle/ 下。",
                 "| 维度 | 原条件 | 本次条件 | 任务 | 答案 |\n|---|---|---|---|---|"]
        baseline = module.make("base", "A")
        for kind, label in TYPES.items():
            links = []
            for variant in ("A" if kind == "base" else "ABC"):
                fixture = module.make(kind, variant)
                cid = f"{family}-{kind}" + ("" if kind == "base" else "-" + variant)
                role = "baseline" if kind == "base" else ("adapt" if variant == "A" else "heldout")
                splits[role].append(cid)
                local = "baseline" if kind == "base" else f"changes/{kind}/{variant}"
                case = home + "/" + local
                links.append(f"[{variant if kind != 'base' else '基线'}]({local}/instruction.md)")
                files = fixture["files"]
                timed = kind == "M06"
                text = instruction(module.TITLE, fixture["prompt"], timed)
                emit(case + "/instruction.md", text)
                if kind == "M03":
                    # A counterfactual prompt over exactly the same files, including for B and C.
                    emit(case + "/control.md", instruction(module.TITLE, baseline["prompt"], False))
                for filename, content in files.items():
                    emit(case + "/inputs/" + filename, content)
                emit(case + "/oracle/expected.json", dumps(fixture["expected"], True) + "\n")
                emit(case + "/verifier/negative.json", dumps(fixture["wrong"], True) + "\n")
                config = dict(id=cid, family=family, kind=kind, label=label, split=role, path=case,
                              baseline=family+"-base", inputs=list(files), skill=home+"/skill",
                              answer=case+"/oracle/expected.json", grader="program" if timed else "json")
                if timed:
                    config.update(median_seconds=BUDGET, repetitions=TRIALS, timeout_seconds=TIMEOUT)
                manifest.append(config)
                change = {k: fixture[k] for k in ("before", "after", "invariants")}
                emit(case + "/change.yaml", yaml({**config, **change}))
                check = {"reference": f"bench/{family}.py:solve", "test": "bench/grading.py:grade",
                         "negative": "negative.json", "defect": fixture["trap"]}
                emit(case + "/verifier/rule.json", dumps(check, True) + "\n")
                if variant == "A":
                    line = f"| {kind} {label} | {change['before']} | {change['after']} | "
                    answer = f"[查看]({local}/oracle/expected.json)"
            notes[-1] += "\n" + line + " · ".join(links) + f" | {answer} |"
        emit(home + "/README.md", "\n\n".join(notes) + "\n")
    for name, ids in splits.items():
        emit(f"splits/{name}.json", dumps(ids, True) + "\n")
    emit("manifest.jsonl", "".join(dumps(record) + "\n" for record in manifest))
    for record in sources:
        artifacts[record["local"]] = sha((ROOT / record["local"]).read_bytes())
    emit("checksums.sha256", "".join(f"{digest}  {name}\n" for name, digest in sorted(artifacts.items())))
    return manifest
