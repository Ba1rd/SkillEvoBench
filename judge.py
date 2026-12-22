"""Local trusted-code harness. Only CSV pages and the current policy reach solve()."""
import csv
import io
import json
import subprocess
import shutil
import sys
import tempfile
from pathlib import Path


def table_data(files):
    return {filename: list(csv.DictReader(io.StringIO(text, newline=""))) for filename, text in files.items()}


def invoke(solve, tables, policy):
    calls = 0

    def read(name, offset, limit):
        nonlocal calls
        if (name not in tables or type(offset) is not int or offset < 0 or
                type(limit) is not int or not 1 <= limit <= 256):
            raise ValueError("invalid page request")
        calls += 1
        if calls > 100000:
            raise ValueError("too many requests")
        return [row.copy() for row in tables[name][offset:offset+limit]]

    try:
        result = solve(read, policy.copy())
        json.dumps(result, allow_nan=False)
        return {"value": result, "calls": calls}
    except Exception as exc:
        return {"error": type(exc).__name__, "calls": calls}


def replay(processor, tables, policy):
    # Reset state between inputs. Never copy reference answers to the working directory.
    payload = json.dumps([tables, policy]).encode()
    with tempfile.TemporaryDirectory(prefix="revision-") as folder:
        root = Path(folder)
        shutil.copyfile(processor, root/"processor.py")
        shutil.copyfile(__file__, root/"judge.py")
        try:
            proc = subprocess.run([sys.executable, "-B", "-I", "judge.py"], input=payload,
                                  cwd=root, timeout=10, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            if proc.returncode == 0:
                return json.loads(proc.stdout)
        except subprocess.TimeoutExpired:
            return {"error": "timeout"}
        except ValueError:
            pass
        return {"error": "invalid program"}


def diff(a, b, key="$"):
    if type(a) is not type(b):
        return key
    if isinstance(a, dict):
        if a.keys() != b.keys():
            return key + " (fields)"
        for k, value in b.items():
            error = diff(a[k], value, key + "." + k)
            if error:
                return error
    elif isinstance(a, list):
        if len(a) != len(b):
            return key + " (length)"
        for i, value in enumerate(b):
            error = diff(a[i], value, f"{key}[{i}]")
            if error:
                return error
    elif a != b:
        return key
    return None


def verdict(result, expected, budget):
    if "error" in result:
        return "error/" + result["error"]
    mismatch = diff(result["value"], expected)
    if mismatch:
        return "wrong/" + mismatch
    if budget is not None and result["calls"] > budget:
        return "over_budget"
    return "pass"


if __name__ == "__main__":
    import contextlib
    import runpy
    data, config = json.load(sys.stdin.buffer)
    with contextlib.redirect_stdout(io.StringIO()):
        fn = runpy.run_path("processor.py")["solve"]
        response = invoke(fn, data, config)
    print(json.dumps(response, allow_nan=False))
