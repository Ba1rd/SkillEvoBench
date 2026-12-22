"""Metamorphic checks across the two versions of each matched input."""
import csv
from io import StringIO

from bench.sheets import read_book


def normalize(family, files, data_change):
    def clean(v):
        if not data_change:
            return v
        if family == "catalog":
            return v.replace(",", "")
        if family == "acc":
            return "" if v in {"NA","null","-999"} else v
        return "???" if v in {"缺报","待补","N/A"} else v

    if family == "budget":
        tables = read_book(next(iter(files.values())))
    else:
        tables = {name:list(csv.reader(StringIO(raw.decode("utf-8")))) for name,raw in files.items()}
    return {name:[{k:clean(v) for k,v in zip(t[0],row,strict=True)} for row in t[1:]]
            for name,t in tables.items()}


def check_pair(family, kind, variant, examples, sentence):
    old, prompt, gold = examples["before"]
    new, updated, result = examples["after"]
    def check(ok):
        if not ok:
            raise ValueError(f"对照条件不符 {family}-{kind}-{variant}")
    check((gold == result) == (kind in ("M01","M03","M06")))
    if kind in ("M01","M03"):
        check(old.keys() == new.keys() and old != new and prompt == updated)
        check(normalize(family,old,kind=="M01") == normalize(family,new,kind=="M01"))
    if kind == "M03":
        fixed, moved, same = examples["wording"]
        check(fixed == old and gold == same)
        parts = prompt.strip().split("\n\n")
        parts.remove(sentence)
        check(moved.strip().split("\n\n") == parts + [sentence])
    if kind in ("M02","M04","M06") or (kind == "M05" and family=="acc"):
        check(prompt != updated and old == new)
    if kind == "M05" and family=="catalog":
        check(prompt == updated and old["sales.csv"] == new["sales.csv"]
              and old["groups.csv"] != new["groups.csv"])
    if kind == "M05" and family=="budget":
        a, b = (read_book(next(iter(files.values()))) for files in (old,new))
        check(prompt == updated and a.pop("Assignments") != b.pop("Assignments") and a == b)
    if kind == "M06":
        check(prompt.replace("300 秒","120 秒") == updated)
