"""Generate, inspect and evaluate the Skill evolution pilot without network access."""
import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
from bench import orders, sensor, reconcile
from judge import table_data, invoke, replay, verdict

ROOT = Path(__file__).resolve().parent
FAMILIES = {"orders": orders, "sensor": sensor, "reconcile": reconcile}
LABELS = dict(base="原业务", M01="数据变化", M02="要求变化", M03="关键词位置变化",
              M04="方法变化", M05="关系变化", M06="效率要求变化")
API = """处理器入口为 Python 函数 solve(read, policy)，返回题目指定的 JSON 对象。policy 是本批业务参数字典，旧批次传入空字典。
通过 read(filename, offset, limit) 分页读取 CSV。文件名包含 .csv，offset 从 0 起，不含表头。一次可取 1 到 256 行，返回按原列序排列的字典列表，值均为字符串。返回行数小于 limit 即为末页。每次调用都计数，包括空页。"""
DELIVERY = """在提供的业务 Skill 上修改 processor.py，同步更新 SKILL.md 中的适用条件。保留旧批次的处理能力。同一份处理器还会收到新批次的表和业务参数。只依赖 Python 标准库及以上接口，无文件路径或样本编号参数。"""


def dump(obj, pretty=True):
    return json.dumps(obj, ensure_ascii=False, indent=2 if pretty else None, allow_nan=False)


def load(path):
    return json.loads(path.read_bytes())


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((value if isinstance(value, str) else dump(value)+"\n").encode())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, message):
    if not ok:
        raise ValueError(message)


def inspect_sources():
    rows = load(ROOT/"sources.lock.json")
    for row in rows:
        raw = (ROOT/row["local"]).read_bytes()
        check(hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == row["blob"], row["local"])
    return rows


def build(root):
    lock = inspect_sources()
    manifest = []
    index = ["# 从原业务到新需求", "每个分支有一份可见变更 A。点击题面、旧输出和标准答案检查具体差异。B、C 留在评测端。"]
    for family, module in FAMILIES.items():
        folder = root/"tasks"/family
        src = next(row for row in lock if row["local"] == f"tasks/{family}/skill/SKILL.md")
        link = "https://github.com/{repo}/blob/{commit}/{path}".format(**src)
        write(folder/"starter/SKILL.md", f"---\nname: {family}-operations\ndescription: {module.SCENARIO}\n---\n\n"
              f"# {module.TITLE}\n\n{module.OLD_RULES}\n\n{API}\n\n"
              f"使用同目录的 processor.py。通用资料见 [上游 Skill](../skill/SKILL.md)。本地业务规则由本项目编写。\n")
        index += [f"## {module.TITLE}", module.SCENARIO, f"{module.FIT} [上游原件]({link}) · "
                  f"[旧业务说明](tasks/{family}/starter/SKILL.md) · [旧处理器](tasks/{family}/starter/processor.py)",
                  "| 任务 | 旧规则 | 新要求 | 复现 | 标准答案 |\n|---|---|---|---|---|"]
        for k, label in LABELS.items():
            for v in "ABC":
                item = module.make(k, v)
                path = (folder/("baseline" if v == "A" else "regression/"+v) if k == "base"
                        else folder/"changes"/k/v)
                rel = path.relative_to(root).as_posix()
                tables = table_data(item["files"])
                limit = sum(len(t)//256+1 for t in tables.values()) if k == "M06" else None
                row = {"id": family+"-"+k+("-"+v if k != "base" or v != "A" else ""),
                       "family": family, "kind": k, "variant": v, "path": rel,
                       "split": (("baseline" if v == "A" else "regression") if k == "base"
                                 else ("adapt" if v == "A" else "heldout")), "max_calls": limit}
                manifest.append(row)
                policy = item["policy"]
                spec = [f"# {module.TITLE}", item["prompt"], "本批业务参数见 policy.json。", API]
                if limit:
                    spec.append(f"本批最多共调用 read {limit} 次。统计所有输入表的累计调用，仍须返回精确结果。")
                if k != "base":
                    spec.append(DELIVERY)
                write(path/"instruction.md", "\n\n".join(spec)+"\n")
                write(path/"policy.json", policy)
                write(path/"change.json", {**row, **{x:item[x] for x in ("before","after","invariants")}})
                for filename, text in item["files"].items():
                    write(path/"inputs"/filename, text)
                for filename, text in item.get("control_files", {}).items():
                    write(path/"control"/filename, text)
                write(path/"oracle/expected.json", item["expected"])
                if v == "A":
                    old = item["before"].replace("|", "∣")
                    new = item["after"].replace("|", "∣")
                    if limit:
                        new += f" 最多 {limit} 次。"
                    index[-1] += (f"\n| [{label}]({rel}/instruction.md) | {old} | {new} | "
                                  f"[旧输出]({rel}/oracle/previous.json) | [查看]({rel}/oracle/expected.json) |")
    write(root/"manifest.jsonl", "".join(dump(r,False)+"\n" for r in manifest))
    write(root/"REVIEW.md", "\n\n".join(index)+"\n")
    return manifest


def read_case(row, control=False):
    path = ROOT/row["path"]
    files = {p.name:p.read_text(encoding="utf8") for p in (path/("control" if control else "inputs")).glob("*.csv")}
    return table_data(files), load(path/"policy.json"), load(path/"oracle/expected.json")


def get_rows():
    return [json.loads(s) for s in (ROOT/"manifest.jsonl").read_bytes().splitlines()]


def verify(save):
    if not save:
        with tempfile.TemporaryDirectory() as out:
            tmp = Path(out)
            build(tmp)
            for p in tmp.rglob("*"):
                if p.is_file():
                    name = p.relative_to(tmp)
                    check(p.read_bytes() == (ROOT/name).read_bytes(), f"modified: {name}")
    rows = get_rows()
    check(len(rows)==63 and len(set(r["id"] for r in rows))==63, "incomplete set")
    report = []
    for row in rows:
        tables, policy, gold = read_case(row)
        family, k, cap = row["family"], row["kind"], row["max_calls"]
        start = ROOT/"tasks"/family/"starter/processor.py"
        module = FAMILIES[family]
        ref = invoke(module.reference, tables, policy)
        old = replay(start, tables, policy)
        mark = verdict(old, gold, cap)
        check(verdict(ref, gold, cap) == "pass", row["id"]+" reference")
        if k == "base":
            check(mark == "pass", row["id"]+" old task")
        elif k == "M06":
            check(mark == "over_budget", row["id"]+" expected correct but over budget")
        else:
            check(mark.startswith("wrong/") or mark in ("error/ValueError","error/KeyError"), row["id"]+mark)
        if k == "M03":
            ctrl, _, _ = read_case(row, True)
            check(verdict(replay(start, ctrl, policy),gold,None) == "pass", row["id"]+" control")
            check(verdict(invoke(module.reference,ctrl,policy),gold,None)=="pass",row["id"]+" ref control")
        previous = ROOT/row["path"]/"oracle/previous.json"
        if save:
            write(previous, old)
        else:
            check(old == load(previous), row["id"]+" unexpected old result")
        report.append(dict(id=row["id"], previous=mark, previous_calls=old["calls"],
                           reference="pass", reference_calls=ref["calls"], max_calls=cap,
                           position_control="pass" if k=="M03" else None))
    summary = {"old_business_pass":sum(r["previous"]=="pass" for r in report),
               "changes_with_gap":sum(r["previous"]!="pass" for r in report),
               "wrong_value":sum(r["previous"].startswith("wrong/") for r in report),
               "parse_or_format_error":sum(r["previous"].startswith("error/") for r in report),
               "correct_but_over_budget":sum(r["previous"]=="over_budget" for r in report),
               "reference_pass":len(report),"original_position_pass":sum(bool(r["position_control"]) for r in report)}
    path = ROOT/"validation.json"
    result = {"summary":summary, "cases":report}
    if save:
        write(path, result)
    else:
        check(load(path)==result, "validation.json differs")
    print(dump(summary))


def branch(family, kind):
    return [r for r in get_rows() if r["family"]==family and r["kind"] in ("base",kind)]


def export(family, kind, dest):
    dest.mkdir(parents=True, exist_ok=False)
    src = ROOT/"tasks"/family
    for sub in ("starter","skill"):
        shutil.copytree(src/sub,dest/sub,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copyfile(ROOT/"licenses"/("bash-tool-LICENSE" if family=="orders" else "SkillsBench-LICENSE"),
                    dest/"LICENSE")
    for row in branch(family, kind):
        if row["variant"] != "A":
            continue
        folder = ROOT/row["path"]
        target = dest/("original" if row["kind"]=="base" else "request")
        shutil.copytree(folder/"inputs",target/"inputs")
        for name in ("policy.json","instruction.md"):
            shutil.copyfile(folder/name,target/name)
    write(dest/"README.md", "# 业务更新\n\n请阅读 [原任务](original/instruction.md) 和 [新需求](request/instruction.md)。"
          "更新 [业务说明](starter/SKILL.md) 及同目录的 processor.py，确保两套规则都能使用。"
          "skill/ 保存通用上游资料。仅提供本次业务更新，不包含评测端的标准答案。\n")


def grade(family, kind, processor):
    records = {}
    passed = True
    for row in branch(family, kind):
        tables, policy, gold = read_case(row)
        output = replay(processor, tables, policy)
        result = verdict(output, gold, row["max_calls"])
        passed &= result == "pass"
        records[row["id"]] = {"result":result, "calls":output.get("calls")}
    print(dump(dict(passed=passed, details=records)))
    return 0 if passed else 1


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    cmds = p.add_subparsers(dest="cmd",required=True)
    cmds.add_parser("build")
    cmds.add_parser("verify")
    for op, path in [("export","destination"),("grade","processor")]:
        sub = cmds.add_parser(op)
        sub.add_argument("family",choices=FAMILIES)
        sub.add_argument("kind",choices=list(LABELS)[1:])
        sub.add_argument(path,type=Path)
    args = p.parse_args()
    if args.cmd == "build":
        build(ROOT)
        verify(True)
    elif args.cmd == "verify":
        verify(False)
    elif args.cmd == "export":
        export(args.family,args.kind,args.destination)
    else:
        sys.exit(grade(args.family,args.kind,args.processor))
