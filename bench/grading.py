"""Exact JSON grading and timed replay of trusted, single-file programs."""
import json
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TRIALS = 3
BUDGET = 2.0
TIMEOUT = 6
MAX_BYTES = 1024 * 1024


def _pairs(pairs):
    obj = {}
    for key, val in pairs:
        if key in obj:
            raise ValueError("duplicate JSON field")
        obj[key] = val
    return obj


def _invalid(value):
    raise ValueError("non-finite number")


def parse(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("output > 1 MiB")
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_pairs, parse_constant=_invalid)


def compare(actual, expected, pos="$"):
    """First difference, without revealing the missing value."""
    if type(actual) is not type(expected):
        return f"{pos}: type"
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            return f"{pos}: fields"
        for k in expected:
            error = compare(actual[k], expected[k], f"{pos}.{k}")
            if error:
                return error
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            return f"{pos}: length"
        for i, (a, e) in enumerate(zip(actual, expected)):
            error = compare(a, e, f"{pos}[{i}]")
            if error:
                return error
    elif actual != expected:
        return f"{pos}: value"
    return None


def grade(raw, expected):
    try:
        return compare(parse(raw), expected)
    except (ValueError, RecursionError):
        return "invalid JSON"


def run(program, folder, expected, timed):
    """The caller provides isolation for untrusted code. Clock and inputs are external."""
    interpreter = {".py": [sys.executable, "-I", "-B"], ".sh": ["bash"]}
    if program.suffix not in interpreter:
        raise ValueError("program must be .py or .sh")
    seconds = []
    trials = TRIALS if timed else 1
    for _ in range(trials):
        with tempfile.TemporaryDirectory(prefix="skill-case-") as tmp:
            root = Path(tmp)
            shutil.copytree(folder, root / "inputs")
            entry = "solution" + program.suffix
            shutil.copyfile(program, root / entry)
            with tempfile.TemporaryFile() as out:
                start = time.perf_counter()
                try:
                    proc = subprocess.run([*interpreter[program.suffix], entry, "inputs"],
                                          cwd=root, stdout=out, stderr=subprocess.DEVNULL,
                                          stdin=subprocess.DEVNULL, timeout=TIMEOUT if timed else 60)
                except subprocess.TimeoutExpired:
                    return dict(passed=False, error="timeout", seconds=seconds)
                seconds.append(time.perf_counter() - start)
                out.seek(0)
                error = f"exit {proc.returncode}" if proc.returncode else grade(out.read(MAX_BYTES + 1), expected)
                if error:
                    return dict(passed=False, error=error, seconds=seconds)
    median = statistics.median(seconds)
    passed = not timed or median <= BUDGET
    return dict(passed=passed, seconds=[round(t, 6) for t in seconds], median=round(median, 6),
                error=None if passed else "time budget exceeded")
