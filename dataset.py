"""Offline dataset builder, exporter and artifact grader. No model integration."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
from bench import catalog, acc, budget
from bench.controls import check_pair

ROOT = Path(__file__).resolve().parent
FAMILIES = {
    "catalog": (catalog, "csv", "bash-tool-LICENSE"),
    "acc": (acc, "csv-processing", "SkillsBench-LICENSE"),
    "budget": (budget, "data-reconciliation", "SkillsBench-LICENSE"),
}
TYPES = dict(M01="数据变化", M02="要求变化", M03="关键词位置变化", M04="方法变化",
             M05="关系变化", M06="效率要求变化")
ORIGINS = {
    "derived": "原任务派生",
    "review": "原题评审启发",
    "correction": "历史纠错改编",
}
FORMAT = ("请提交 UTF-8 编码的 result.json，仅含下述结果对象。"
          "整数用 JSON 整数表示，数组按题意排列，对象字段顺序不限。")
VERSION = "0.4.0"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def dump(obj, pretty=True):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False,
                      indent=2 if pretty else None) + "\n"


def write(path, obj):
    path.parent.mkdir(exist_ok=True, parents=True)
    if isinstance(obj, (dict, list)):
        obj = dump(obj)
    path.write_bytes(obj.encode("utf-8") if isinstance(obj, str) else obj)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(folder):
    return {f.relative_to(folder).as_posix(): digest(f.read_bytes())
            for f in sorted(folder.rglob("*")) if f.is_file()}


def originals():
    lock = read(ROOT / "sources.lock.json")
    paths = {r["local"] for r in lock}
    require(paths == {f"{d}/{k}" for d in ("skills", "licenses") for k in inventory(ROOT/d)},
            "上游快照清单不完整")
    for row in lock:
        raw = (ROOT/row["local"]).read_bytes()
        header = f"blob {len(raw)}\0".encode("ascii")
        require(digest(raw) == row["sha256"] and hashlib.sha1(header + raw).hexdigest() == row["blob"],
                "上游文件不匹配 " + row["local"])
    return len([k for k in paths if k.startswith("skills/")])


def strict_pairs(items):
    obj = dict(items)
    require(len(obj) == len(items), "重复字段")
    return obj


def bad_number(_):
    raise ValueError("不允许非有限数")


def equal(a, b):
    return (json.dumps(a, sort_keys=True, allow_nan=False)
            == json.dumps(b, sort_keys=True, allow_nan=False))


def grade(raw, expected, limit=None, elapsed=None):
    try:
        submitted = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=strict_pairs,
                               parse_constant=bad_number)
        ok = equal(submitted, expected)
    except (ValueError, RecursionError):
        return "invalid_json"
    if not ok:
        return "wrong_answer"
    if limit is not None:
        if elapsed is None:
            return "timing_required"
        if type(elapsed) is not int or elapsed < 0:
            return "bad_timing"
        if elapsed > limit:
            return "timeout"
    return "pass"


def inputs(path):
    return {f.name: f.read_bytes() for f in (path/"inputs").iterdir() if f.is_file()}


def sample(module, kind, variant, side):
    ex = module.make(kind, variant, side == "after")
    body, limit = ex["prompt"], None
    if side == "wording":
        parts = body.split("\n\n")
        require(parts.count(module.MOVE) == 1, "移位句未独立成段")
        parts.remove(module.MOVE)
        parts.append(module.MOVE)
        body = "\n\n".join(parts)
        require(body != ex["prompt"], "关键句没有移动")
    if kind == "M06":
        seconds = 120 if side == "after" else 300
        limit = seconds * 1000
        body += (f"\n\n本批交付时限为 {seconds} 秒，含截止时刻。"
                 "从任务与数据就绪交付时开始，到提交完整结果文件为止，由评测端计时。")
    ex["text"] = f"# {module.TITLE}\n\n{FORMAT}\n\n{body}\n"
    ex["limit"] = limit
    return ex


def provenance(fam, kind):
    key = (fam, kind)
    if key == ("budget", "M02"):
        return "correction", ["B1", "B2", "B3"]
    if key == ("acc", "M03"):
        return "review", ["A1"]
    return "derived", []


def build(out):
    originals()
    refs = read(ROOT/"history.json")
    records = []
    intro = ["# 18 组变更及逐题答案", "",
             "每行从同一批次的变化前任务出发。A 为可见批次，B、C 为留出批次。"
             "M03 的列移位和语句移位分别与同一个原题配对。"
             "点开“原题”和“变更题”查看完整任务，点开“答案”查看对应 JSON。", ""]
    for fam, (mod, skill, _) in FAMILIES.items():
        source = refs[fam]
        intro += [f"## {mod.TITLE}", "", mod.SCENARIO, "",
                  f"[原始 Skill](skills/{skill}/SKILL.md) · [原任务]({source['task_url']}) · [历史依据](SOURCES.md)", ""]
        for k, label in TYPES.items():
            origin, evidence = provenance(fam, k)
            spec = dict(mod.SPECS[k])
            if k == "M06":
                spec.update(before="本批须在 300 秒内交付。", after="同一批次改为 120 秒内交付。")
            intro += [f"### {k} {label} · {ORIGINS[origin]}", "",
                      f"{spec['before']} → {spec['after']}", "",
                      f"{spec['skill_basis']} 不变项包括{'、'.join(spec['invariants'])}。", ""]
            if evidence:
                intro += [" · ".join(f"[{e}]({source['events'][e]['url']}) " +
                                     source['events'][e]['note'] for e in evidence), ""]
            if k == "M03":
                intro += [f"语句对照只把“{mod.MOVE}”移至末段，沿用原始列序。", ""]
            intro += ["|批次|原题|原答案|变更题|变更答案|语句对照|", "|---|---|---|---|---|---|"]
            for v in "ABC":
                uid = f"{fam}-{k}-{v}"
                sides = ["before","after"] + (["wording"] if k == "M03" else [])
                URLs = [f"[{v}](tasks/{uid}/change.json)"]
                meta = dict(id=uid, version=VERSION, family=fam, skill=f"skills/{skill}",
                            scenario=mod.SCENARIO, kind=k, change_type=label, variant=v,
                            split="visible" if v == "A" else "heldout", source_task=source["task_url"],
                            origin=origin, history=evidence, **spec)
                if k == "M03":
                    meta["wording"] = dict(move=mod.MOVE, change="只将关键句移至末段，沿用原题输入",
                                           origin="derived", compare_to="before")
                meta["cases"] = {}
                for side in sides:
                    x = sample(mod, k, v, side)
                    folder = f"tasks/{uid}/{side}"
                    key = f"oracle/{uid}/{side}"
                    write(out/folder/"instruction.md", x["text"])
                    for name, raw in x["files"].items():
                        write(out/folder/"inputs"/name, raw)
                    write(out/key/"expected.json", x["expected"])
                    write(out/key/"negative.json", x["negative"])
                    write(out/key/"check.json", dict(reason=x["trap"], reference=f"bench/{fam}.py:reference",
                                                     budget_ms=x["limit"]))
                    meta["cases"][side] = dict(path=folder, oracle=key, budget_ms=x["limit"])
                    prompt = f"[题面]({folder}/instruction.md) · [输入]({folder}/inputs/)"
                    answer = f"[答案]({key}/expected.json)"
                    if side == "wording":
                        URLs.append(prompt+" · "+answer)
                    else:
                        URLs.extend([prompt, answer])
                if len(sides) == 2:
                    URLs.append("—")
                write(out/"tasks"/uid/"change.json", meta)
                records.append(meta)
                intro.append("|"+"|".join(URLs)+"|")
            intro.append("")
    write(out/"manifest.jsonl", "".join(dump(r,False) for r in records))
    write(out/"REVIEW.md", "\n".join(intro))


def export(row, side, dest):
    mod, skill, license_name = FAMILIES[row["family"]]
    source = ROOT / row["cases"][side]["path"]
    dest.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(source/"instruction.md", dest/"instruction.md")
    shutil.copytree(source/"inputs", dest/"inputs")
    shutil.copytree(ROOT/"skills"/skill, dest/"skills"/skill)
    shutil.copyfile(ROOT/"licenses"/license_name, dest/"LICENSE")


def index():
    return [json.loads(line) for line in (ROOT/"manifest.jsonl").read_text(encoding="utf-8").splitlines()]


def verify():
    count = originals()
    refs = read(ROOT/"history.json")
    rows = index()
    require(len(rows) == 54, "样本组数有误")
    report, seen = [], {}
    with tempfile.TemporaryDirectory() as temp:
        regen = Path(temp)/"rebuild"
        build(regen)
        for top in ("tasks", "oracle"):
            require(inventory(ROOT/top) == inventory(regen/top), top + " 与离线重建不符")
        for name in ("manifest.jsonl", "REVIEW.md"):
            require((ROOT/name).read_bytes() == (regen/name).read_bytes(), name)
        for row in rows:
            uid = row["id"]
            fam, kind, v = row["family"], row["kind"], row["variant"]
            mod, skill, lic = FAMILIES[fam]
            require(all(e in refs[fam]["events"] for e in row["history"]), uid)
            examples = {}
            for side, case in row["cases"].items():
                path, key = ROOT/case["path"], ROOT/case["oracle"]
                data = inputs(path)
                prompt = (path/"instruction.md").read_text(encoding="utf-8")
                gold = read(key/"expected.json")
                examples[side] = data, prompt, gold
                got = mod.reference(data, kind, v, side == "after")
                require(equal(got, gold), f"{uid} {side} 复算不符")
                sig = tuple(sorted((n,digest(b)) for n,b in data.items()))
                require(seen.setdefault(sig,uid) == uid, uid + " 跨组输入重复")
                raw = (key/"expected.json").read_bytes()
                neg = (key/"negative.json").read_bytes()
                limit = case["budget_ms"]
                require(grade(raw, gold, limit, limit) == "pass", uid)
                require(grade(neg, gold, limit, limit) == "wrong_answer", uid + " 错例未识别")
                if limit:
                    require(grade(raw, gold, limit, limit+1) == "timeout"
                            and grade(raw, gold, limit) == "timing_required"
                            and grade(raw, gold, limit, -1) == "bad_timing", uid)
                dest = Path(temp)/"exports"/uid/side
                export(row, side, dest)
                allowed = {"instruction.md":digest(prompt.encode()),
                           "LICENSE":digest((ROOT/"licenses"/lic).read_bytes())}
                allowed.update({"inputs/"+n:h for n,h in sig})
                allowed.update({f"skills/{skill}/"+n:h for n,h in inventory(ROOT/"skills"/skill).items()})
                require(inventory(dest) == allowed, uid + " 导出范围错误")
                report.append(dict(id=uid,side=side,answer_sha256=digest(raw),input_sha256=dict(sig),
                                   reference_match=True,negative_rejected=True,export_checked=True,
                                   timing_boundary_checked=bool(limit)))
            check_pair(fam, kind, v, examples, mod.MOVE)
    for bad in (b'{"a":false}', b'{"a":0.0}', b'{"a":1,"a":0}', b'{"a":NaN}', b'{"a":0,"b":1}'):
        require(grade(bad, {"a":0}) != "pass", "JSON 格式检查失败")
    summary = dict(skill_files=count, change_groups=18, matched_batches=len(rows),
                   cases=len(report), independent_recomputations=len(report), wrong_examples_rejected=len(report),
                   distinct_input_sets=len(seen), prompt_shifts=sum(r["side"]=="wording" for r in report),
                   timed_cases=sum(r["timing_boundary_checked"] for r in report),
                   visible_cases=sum(r["id"].endswith("-A") for r in report), agent_runs=0)
    write(ROOT/"validation.json",dict(version=VERSION,summary=summary,cases=report))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("verify")
    commands.add_parser("build")
    for action in ("export","grade"):
        c = commands.add_parser(action)
        c.add_argument("id")
        c.add_argument("side", choices=("before","after","wording"))
        c.add_argument("path", type=Path)
        if action == "grade":
            c.add_argument("--elapsed-ms", type=int, help="评测环境记录的端到端毫秒数")
    args = parser.parse_args()
    if args.action in ("build","verify"):
        if args.action == "build":
            build(ROOT)
        print(dump(verify()), end="")
        return 0
    row = next((r for r in index() if r["id"] == args.id), None)
    if row is None or args.side not in row["cases"]:
        parser.error("无对应题号或子任务")
    if args.action == "export":
        originals()
        export(row, args.side, args.path)
        print(args.path.resolve())
        return 0
    case = row["cases"][args.side]
    result = grade(args.path.read_bytes(), read(ROOT/case["oracle"]/"expected.json"),
                   case["budget_ms"], args.elapsed_ms)
    print(dump(dict(id=row["id"], side=args.side, status=result, budget_ms=case["budget_ms"],
                    elapsed_ms=args.elapsed_ms),False), end="")
    return 0 if result == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
