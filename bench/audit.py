"""Release checks. Rebuild separately, then grade the actual on-disk tasks."""
import json
import os
import platform
import tempfile
from collections import Counter
from pathlib import Path

from .corpus import ROOT, FAMILIES, TYPES, build, sha, load, source_records
from .grading import grade, run, BUDGET, TRIALS, TIMEOUT


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integrity(tmp):
    sources = source_records()
    generated = build(tmp)
    expected = (tmp / "checksums.sha256").read_bytes()
    require(expected == (ROOT / "checksums.sha256").read_bytes(), "non-reproducible index")
    records = expected.decode("utf-8").splitlines()
    for record in records:
        digest, name = record.split("  ", 1)
        require(sha((ROOT / name).read_bytes()) == digest, f"file changed: {name}")
    return generated, dict(source_blobs=len(sources), checksums=len(records), corpus_sha256=sha(expected))


def exercise_control(path, baseline, answer, inputs, solver):
    origin = (path / "control.md").read_text(encoding="utf-8").strip().split("\n\n")
    changed = (path / "instruction.md").read_text(encoding="utf-8").strip().split("\n\n")
    moved = changed[-1]
    require(moved != origin[-1] and origin.count(moved) == 1, f"{path}: no unique move")
    origin.remove(moved)
    require(origin == changed[:-1], f"{path}: second change")
    require(solver(inputs, "base") == answer, f"{path}: changed meaning")
    if path.name == "A":
        for f in inputs.iterdir():
            require(f.read_bytes() == (baseline / "inputs" / f.name).read_bytes(), f"{path}: different A")


def verify(cases, export):
    evidence = []
    fingerprints = set()
    with tempfile.TemporaryDirectory(prefix="check-pilot-") as tmp:
        work = Path(tmp)
        generated, info = integrity(work / "rebuilt")
        require(list(cases.values()) == generated and len(cases) == 57, "incomplete release")
        require(Counter(c["kind"] for c in generated) == {k: 3 if k == "base" else 9 for k in TYPES},
                "change coverage")
        for cid, case in cases.items():
            family, kind = case["family"], case["kind"]
            path = ROOT / case["path"]
            inputs = path / "inputs"
            answer = load(ROOT / case["answer"])
            module = FAMILIES[family]
            candidate = json.dumps(module.solve(inputs, kind)).encode()
            require(grade(candidate, answer) is None, f"{cid}: incorrect label")
            failure = grade((path / "verifier/negative.json").read_bytes(), answer)
            require(failure and failure != "invalid JSON", f"{cid}: weak negative")
            extra = json.dumps({**answer, "spurious": 7}).encode()
            require(grade(extra, answer), f"{cid}: extra key accepted")
            sample = work / "exports" / cid
            export(case, sample)
            files = [p.relative_to(sample).as_posix() for p in sample.rglob("*") if p.is_file()]
            allowed = ["instruction.md", "LICENSE", *["inputs/" + n for n in case["inputs"]]]
            require("skill/SKILL.md" in files and all(n in allowed or n.startswith("skill/") for n in files),
                    f"{cid}: bad agent export")
            sig = tuple(sha((inputs / n).read_bytes()) for n in case["inputs"])
            if case["split"] == "heldout":
                require(sig not in fingerprints, f"{cid}: duplicate heldout inputs")
            fingerprints.add(sig)
            record = dict(id=cid, reference_pass=True, negative_rejected=failure,
                          rows={f.name: f.read_bytes().count(b"\n") - 1 for f in sorted(inputs.iterdir())})
            if kind == "M03":
                exercise_control(path, ROOT / "tasks" / family / "baseline", answer, inputs, module.solve)
                record["paired_control"] = True
            if kind == "M06":
                # Replay as a standalone program through exactly the candidate CLI.
                driver = work / "reference.py"
                source = Path(module.__file__).read_text(encoding="utf-8")
                driver.write_bytes((source + '\nimport sys, json\nprint(json.dumps(solve(Path(sys.argv[1]), "M06")))\n').encode())
                metric = run(driver, inputs, answer, True)
                require(metric["passed"], f"{cid}: reference timing failed {metric}")
                record["timed"] = metric
            evidence.append(record)
        bad = [b'{"n":true}', b'{"n":1.0}', b'{"n":0,"n":1}', b'{"n":NaN}', b'1']
        require(all(grade(x, {"n": 1}) for x in bad), "strict JSON checks failed")
    timed = [row["timed"]["median"] for row in evidence if "timed" in row]
    summary = {**info, "reference_passed": len(evidence), "negative_rejected": len(evidence),
               "paired_controls": sum("paired_control" in r for r in evidence), "exports": len(evidence),
               "timed_passed": len(timed), "slowest_median_seconds": max(timed)}
    return dict(summary=summary, environment=dict(python=platform.python_version(), os=platform.platform(),
                cpu=platform.processor(), logical_cpus=os.cpu_count()),
                budget=dict(median_seconds=BUDGET, runs=TRIALS, timeout_seconds=TIMEOUT), cases=evidence)
