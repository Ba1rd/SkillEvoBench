"""Assemble an evaluator archive and a separate, answer-free practice archive."""
import json
import re
import zipfile
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from bench.corpus import ROOT, source_records, sha, dumps, load

INTRO = """# Skill 需求变化评测集 · 练习包 0.1.0

本包提供 3 个原版 Skill、3 个基线任务和 18 个适配任务。输入均为合成 CSV。完整评分与留出题由评测方保管。

先从下表选一题。每题的 instruction.md 说明当前要求，两份输入位于同级 inputs/ 中。对应 Skill 在所属任务族的 skill/ 中。实验时只将单题及其 Skill 挂载到新会话。计时题提交单文件程序，其余题提交 JSON。机器可读的清单见 [cases.jsonl](cases.jsonl)。

[第三方许可](THIRD_PARTY_NOTICES.md) · [引用](CITATIONS.bib) · [固定版本](sources.lock.json)

| 任务 | 维度 | 对应 Skill |
|---|---|---|"""


def archive(path, contents, count):
    for name, data in contents.items():
        if name.endswith(".md") and "/skill/" not in name:
            for link in re.findall(r"\]\(([^)]+)\)", data.decode("utf-8")):
                if not link.startswith(("https://", "http://", "#")):
                    dest = (ROOT / name).parent.joinpath(link).resolve().relative_to(ROOT).as_posix()
                    if dest not in contents:
                        raise ValueError(f"missing {dest} linked from {name}")
    with zipfile.ZipFile(path, "w") as z:
        for name, data in sorted(contents.items()):
            info = zipfile.ZipInfo("SkillEvoBench/" + name, date_time=(2026, 12, 18, 0, 0, 0))
            info.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None or sum(n.endswith("/instruction.md") for n in z.namelist()) != count:
            raise ValueError("bad archive")
    print(path.name, count, "cases,", len(contents), "files,", path.stat().st_size, "bytes")


def release():
    sources = source_records()
    files = {entry["local"] for entry in sources} | {"sources.lock.json", "CITATIONS.bib", "THIRD_PARTY_NOTICES.md"}
    public = {name: (ROOT / name).read_bytes() for name in files}
    public["THIRD_PARTY_NOTICES.md"] = public["THIRD_PARTY_NOTICES.md"].replace(
        "运行 ".encode() + b"\x60python pilot.py verify\x60" + " 可离线复核原文字节。".encode(),
        "完整评测包可离线复核原文字节。".encode())
    intro = [INTRO]
    index = []
    rows = [json.loads(line) for line in (ROOT / "manifest.jsonl").read_bytes().splitlines()]
    for case in rows:
        if case["split"] == "heldout":
            continue
        folder = case["path"]
        for tail in ["instruction.md", *["inputs/" + n for n in case["inputs"]]]:
            public[folder + "/" + tail] = (ROOT / folder / tail).read_bytes()
        intro.append("| [{id}]({path}/instruction.md) | {label} | [{family}]({skill}/SKILL.md) |".format(**case))
        index.append(dumps({k: v for k, v in case.items() if k != "answer"}))
    public["cases.jsonl"] = ("\n".join(index) + "\n").encode()
    public["README.md"] = ("\n".join(intro) + "\n").encode()
    if len(index) != 21 or any(re.search(r"/(B|C|oracle|verifier)/", path) for path in public):
        raise ValueError("unexpected public material")
    full = {}
    checksums = (ROOT / "checksums.sha256").read_bytes()
    report = load(ROOT / "reports/validation.json")
    if report["summary"]["corpus_sha256"] != sha(checksums):
        raise ValueError("rerun verify --report reports/validation.json")
    for line in checksums.decode().splitlines():
        digest, name = line.split("  ", 1)
        full[name] = (ROOT / name).read_bytes()
        if sha(full[name]) != digest:
            raise ValueError("modified " + name)
    extra = files | {"README.md", "REVIEW.md", "DATASET_CARD.md", "checksums.sha256",
                     "reports/validation.json", "reports/cli-probes.json", "pilot.py", "package_pilot.py",
                     "schemas/manifest.schema.json", ".gitignore", ".gitattributes"}
    for name in extra | {"bench/"+n+".py" for n in ("__init__", "audit", "corpus", "grading", "orders", "reconcile", "sensor")}:
        full[name] = (ROOT / name).read_bytes()
    archive(ROOT.parent / "SkillEvoBench-0.1.0-full.zip", full, 57)
    archive(ROOT.parent / "SkillEvoBench-0.1.0-practice.zip", public, 21)


if __name__ == "__main__":
    release()
