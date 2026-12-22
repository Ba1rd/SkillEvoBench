"""Offline corpus builder and result evaluator. No substitute Skill or model calls."""
import argparse
import json
import hashlib
import math
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
from bench import orders, sensor, reconcile

ROOT = Path(__file__).resolve().parent
FAMILIES = {"orders": ("csv", orders), "sensor": ("csv-processing", sensor),
            "reconcile": ("data-reconciliation", reconcile)}
TYPES = dict(base="原任务", M01="数据变化", M02="要求变化", M03="关键词位置变化",
             M04="方法变化", M05="关系变化", M06="效率要求变化")
BUDGET = 120000


def js(v, pretty=True):
    return json.dumps(v, ensure_ascii=False, indent=2 if pretty else None, allow_nan=False)


def write(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_bytes((data if isinstance(data, str) else js(data)+"\n").encode())


def check(cond, why):
    if not cond:
        raise ValueError(why)


def source_lock():
    lock = json.loads((ROOT/"sources.lock.json").read_bytes())
    expected = set()
    for row in lock:
        blob = (ROOT/row["local"]).read_bytes()
        check(hashlib.sha1(b"blob %d\0"%len(blob) + blob).hexdigest()==row["blob"]
              and hashlib.sha256(blob).hexdigest()==row["sha256"],row["local"])
        if row["local"].startswith("skills/"):
            expected.add(row["local"])
    actual = {p.relative_to(ROOT).as_posix() for p in (ROOT/"skills").rglob("*") if p.is_file()}
    check(actual == expected and len(actual)==7, "Skill contents differ from upstream")
    return lock


def unique(pairs):
    obj = dict(pairs)
    check(len(obj)==len(pairs), "duplicate fields")
    return obj


def grade(raw, gold, budget, elapsed=None):
    try:
        actual = json.loads(raw.decode("utf-8-sig"),object_pairs_hook=unique)
        # Object key order is immaterial. Numeric types, array order and fields are exact.
        canonical = lambda x: json.dumps(x, sort_keys=True, allow_nan=False, ensure_ascii=True)
        if canonical(actual) != canonical(gold):
            return "wrong_answer"
    except (ValueError,RecursionError):
        return "invalid_json"
    if budget is not None:
        if elapsed is None or not math.isfinite(elapsed) or elapsed <= 0:
            return "timing_required"
        if elapsed > budget:
            return "over_budget"
    return "pass"


def generate(root):
    lock = source_lock()
    manifest = []
    review = ["# 三个上游 Skill 与十八组变更", "点任务名查看 A 的完整题面。B、C 为另外两批数据。最后一列给出 A 的标准答案。"]
    for family,(skill,mod) in FAMILIES.items():
        folder = f"skills/{skill}"
        entry = folder+"/SKILL.md"
        src = next(row for row in lock if row["local"] == entry)
        url = "https://github.com/{repo}/blob/{commit}/{path}".format(**src)
        review += [f"## {mod.TITLE}",mod.SCENARIO,
                   f"[{skill}]({entry}) · [上游文件]({url}) · {src['spdx']}",mod.FIT,
                   "| 任务 | 场景原条件 | 当前需求 | 留出题 | 答案 |\n|---|---|---|---|---|"]
        for k, label in TYPES.items():
            for v in "ABC":
                cid = family+"-"+k+("-"+v if (k,v)!=("base","A") else "")
                stage = (("baseline" if v=="A" else "regression") if k=="base" else
                         ("adapt" if v=="A" else "heldout"))
                row = dict(id=cid, skill=folder, family=family, kind=k, variant=v, split=stage,
                           path="tasks/"+cid, budget_ms=BUDGET if k=="M06" else None)
                manifest.append(row)
                sample = mod.make(k,v)
                path = root/row["path"]
                note = "给出一个 UTF-8 JSON 结果文件 result.json。对象字段顺序不限，数组顺序按题意，整数用 JSON 整数。"
                budget = ""
                if k=="M06":
                    budget = "本批需在 120 秒内交付。从收到任务和数据开始计时，至提交结果为止。"
                text = f"# {mod.TITLE}\n\n{note}{budget}\n\n{sample['prompt']}\n"
                check(not any(w in text for w in ["处理器","policy.","processor.py","分页","solve("]),cid)
                write(path/"instruction.md",text)
                for key,sub in [("files","inputs"),("control_files","original_position")]:
                    for name,content in sample.get(key,{}).items():
                        write(path/sub/name,content)
                meta = {key:sample[key] for key in ("before","after","invariants")}
                meta["after"] += budget
                write(path/"change.json", {**row,"type":label,**meta})
                write(path/"oracle/expected.json",sample["expected"])
                write(path/"oracle/negative.json",sample["negative"])
                write(path/"oracle/check.json", {"mistake":sample["trap"],"reference":f"bench/{family}.py:reference"})
                if v=="A":
                    b,c = [family+"-"+k+"-"+suffix for suffix in "BC"]
                    prior,new = (meta[key].replace("|","∣").replace("\n"," ") for key in ("before","after"))
                    review[-1] += (f"\n| [{label}](tasks/{cid}/instruction.md) | {prior} | {new} | "
                                   f"[B](tasks/{b}/instruction.md) · [C](tasks/{c}/instruction.md) | "
                                   f"[查看](tasks/{cid}/oracle/expected.json) |")
    write(root/"REVIEW.md","\n\n".join(review)+"\n")
    write(root/"manifest.jsonl","".join(js(r,False)+"\n" for r in manifest))
    return manifest


def export(row,dest,skill=None):
    dest.mkdir(parents=True,exist_ok=False)
    path = ROOT/row["path"]
    shutil.copyfile(path/"instruction.md",dest/"instruction.md")
    shutil.copytree(path/"inputs",dest/"inputs")
    shutil.copytree(skill or ROOT/row["skill"],dest/row["skill"])
    name = "bash-tool-LICENSE" if row["family"]=="orders" else "SkillsBench-LICENSE"
    shutil.copyfile(ROOT/"licenses"/name,dest/"LICENSE")


def verify():
    evidence = []
    with tempfile.TemporaryDirectory() as tmp:
        rebuilt = Path(tmp)/"rebuilt"
        rows = generate(rebuilt)
        check(len(set(row["id"] for row in rows)) == 63, "case count")
        for p in rebuilt.rglob("*"):
            if p.is_file():
                rel = p.relative_to(rebuilt)
                check(p.read_bytes()==(ROOT/rel).read_bytes(),str(rel))
        for row in rows:
            cid,k,v = row["id"],row["kind"],row["variant"]
            module = FAMILIES[row["family"]][1]
            path = ROOT/row["path"]
            gold = json.loads((path/"oracle/expected.json").read_bytes())
            bad = (path/"oracle/negative.json").read_bytes()
            candidate = js(module.reference(path/"inputs",k,v)).encode()
            cap = row["budget_ms"]
            check(grade(candidate,gold,cap,cap)=="pass",cid+" label")
            check(grade(bad,gold,cap,cap)=="wrong_answer",cid+" negative")
            if cap:
                check(grade(candidate,gold,cap)=="timing_required" and
                      grade(candidate,gold,cap,cap+1)=="over_budget",cid+" timer")
            if k=="M03":
                paired = js(module.reference(path/"original_position",k,v)).encode()
                check(grade(paired,gold,None)=="pass",cid+" position")
            dest = Path(tmp)/cid
            export(row,dest)
            actual = {p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file()}
            expected = {"instruction.md","LICENSE"} | {"inputs/"+p.name for p in (path/"inputs").glob("*.csv")}
            expected.update(p.relative_to(ROOT).as_posix() for p in (ROOT/row["skill"]).rglob("*") if p.is_file())
            check(actual==expected,cid+" export")
            evidence.append(dict(id=cid,correct=True,negative_rejected=True,export_verified=True,
                                 position_control=k=="M03",timing_boundary_test=bool(cap)))
    return dict(summary=dict(original_skill_files=7,answers=len(evidence),rejected=len(evidence),
        exports=len(evidence),paired_controls=sum(r["position_control"] for r in evidence),
        timing_rule_checks=sum(r["timing_boundary_test"] for r in evidence),agent_runs=0),cases=evidence)


def main():
    parser = argparse.ArgumentParser()
    cmds = parser.add_subparsers(dest="op",required=True)
    for op in ["build","verify","export","grade"]:
        sub = cmds.add_parser(op)
        if op in ("export","grade"):
            sub.add_argument("case")
            sub.add_argument("path",type=Path)
        if op=="grade":
            sub.add_argument("--elapsed-ms", type=float)
        if op=="export":
            sub.add_argument("--skill-dir",type=Path,help="optional revised Skill directory")
    args = parser.parse_args()
    if args.op in ("build","verify"):
        if args.op=="build":
            generate(ROOT)
        report = verify()
        if args.op=="build":
            write(ROOT/"validation.json",report)
        print(js(report["summary"]))
        return 0
    row = next((r for r in map(json.loads,(ROOT/"manifest.jsonl").read_bytes().splitlines())
                if r["id"]==args.case),None)
    if not row:
        parser.error("unknown case")
    if args.op=="export":
        if args.skill_dir and not (args.skill_dir/"SKILL.md").is_file():
            parser.error("missing SKILL.md")
        export(row,args.path,args.skill_dir)
        return 0
    answer = json.loads((ROOT/row["path"]/"oracle/expected.json").read_bytes())
    status = grade(args.path.read_bytes(),answer,row["budget_ms"],args.elapsed_ms)
    print(js(dict(id=args.case,status=status)))
    return 0 if status=="pass" else 1


if __name__=="__main__":
    sys.exit(main())
