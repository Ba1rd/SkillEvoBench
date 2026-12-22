"""Offline entry point. Run python pilot.py -h from the dataset root."""
import argparse
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from bench.corpus import ROOT, FAMILIES, build, dumps, load
from bench.grading import grade, parse, run


def cases():
    rows = (ROOT / "manifest.jsonl").read_bytes().splitlines()
    return {record["id"]: record for record in map(parse, rows)}


def export(case, dest, control=False, no_skill=False):
    if control and case["kind"] != "M03":
        raise ValueError("--control is only available for M03")
    path = ROOT / case["path"]
    dest.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(path / ("control.md" if control else "instruction.md"), dest / "instruction.md")
    (dest / "inputs").mkdir()
    for name in case["inputs"]:
        shutil.copyfile(path / "inputs" / name, dest / "inputs" / name)
    if not no_skill:
        # Include only the locked files, with their corresponding license.
        source = case["skill"] + "/"
        for row in load(ROOT / "sources.lock.json"):
            if row["local"].startswith(source):
                license_id = row["spdx"]
                target = dest / "skill" / row["local"][len(source):]
                target.parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(ROOT / row["local"], target)
        for row in load(ROOT / "sources.lock.json"):
            if row["local"].startswith("licenses/") and row["spdx"] == license_id:
                shutil.copyfile(ROOT / row["local"], dest / "LICENSE")


def main():
    parser = argparse.ArgumentParser(description="Skill 需求变化试点集 v0.1")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("build", help="从确定性生成器重建题库，会覆盖生成文件")
    check = commands.add_parser("verify", help="核对快照、题库、正反例及计时")
    check.add_argument("--report", type=Path, help="写入 JSON 报告")
    for action, help_text in (("export", "导出独立题面与输入"), ("reference", "从 CSV 重新计算答案"),
                              ("grade", "评测 JSON，限基线及 M01–M05"), ("run", "运行可信单文件程序并评测")):
        sub = commands.add_parser(action, help=help_text)
        sub.add_argument("id")
        if action == "export":
            sub.add_argument("destination", type=Path)
            sub.add_argument("--control", action="store_true", help="M03 原句位置")
            sub.add_argument("--no-skill", action="store_true")
        if action in ("grade", "run"):
            sub.add_argument("submission", type=Path)
    args = parser.parse_args()
    if args.action == "build":
        print(f"Built {len(build(ROOT))} cases")
        return 0
    if args.action == "verify":
        from bench.audit import verify
        report = verify(cases(), export)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_bytes((dumps(report, True) + "\n").encode("utf-8"))
        print(dumps(report["summary"], True))
        return 0
    case = cases().get(args.id)
    if not case:
        parser.error("unknown id; see manifest.jsonl")
    if args.action == "export":
        export(case, args.destination, args.control, args.no_skill)
        return 0
    folder = ROOT / case["path"] / "inputs"
    if args.action == "reference":
        print(dumps(FAMILIES[case["family"]].solve(folder, case["kind"]), True))
        return 0
    expected = load(ROOT / case["answer"])
    timed = case["grader"] == "program"
    if args.action == "grade":
        if timed:
            parser.error("M06 requires timed execution via run")
        with args.submission.open("rb") as f:
            error = grade(f.read(1024 * 1024 + 1), expected)
        result = dict(passed=not error, error=error)
    else:
        result = run(args.submission, folder, expected, timed)
    print(dumps(result))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(2)
