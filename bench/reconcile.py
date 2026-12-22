"""Synthetic branch ledgers. Mask a complete book, then solve the export independently."""

import csv
import hashlib
from io import StringIO
from pathlib import Path

TITLE = "门店销售台账缺项恢复"
SCENARIO = "零售财务团队要在季度关账前补齐销售台账的空白月份，并排除尚未过账的记录。"
FIT = "使用电子表格的行合计、分区列合计和跨表约束恢复缺失值，覆盖逐项反推和连锁求解。"

_MONTHS = ("jan", "feb", "mar")
_SCOPE = "仅处理 status 为 posted 的门店，完全排除 draft 草稿。"


def _brief(kind):
    before, after = {
        "base": ("季度台账导出后有空白。", "按门店季度合计恢复已过账的缺项。"),
        "M01": ("缺失的销售净额均为正。", "本期出现零销售和退款超过销售的月份，须还原零值和负值。"),
        "M02": ("报告所有恢复值。", "复核清单只接收恢复金额达到 3000 元的项，含恰好 3000 元。"),
        "M03": (f"首段为“{_SCOPE}”", f"将“{_SCOPE}”原句移至输出说明之后，其余文字保持不变。"),
        "M04": ("依据每家门店的季度合计反推。", "缺项行的季度合计被遮盖，改用分区月合计求差，随结果提供列合计及已知项之和。"),
        "M05": ("一个受损门店只缺一个月。", "同店缺多月，且多店可缺同一月，需联立两个工作表的合计。"),
        "M06": ("常规规模的台账按行还原。", "对批量台账执行同一还原任务，并满足运行预算。"),
    }[kind]
    parts = [
        _SCOPE,
        "财务部在季度关账时发现电子表格导出的月销售净额有缺项。请恢复缺项，生成复核清单。",
        "ledger.csv 每行对应唯一门店 store，所属分区为 region。jan、feb、mar 是前三个月的净额，"
        "quarter 是这三项之和。金额均为整数元，可以为负。只有月净额的空字段表示缺失，数字 0 是有效值。",
        "controls.csv 给出每个 region 各月已过账门店的完整合计，不含草稿。两表的已知数字均准确。",
        {
            "M04": "为独立核算，缺项行的 quarter 在导出时有意留空，无须恢复该列。"
                   "本次审计须按分区的月合计减去该分区该月已知的过账金额之和反推。"
                   "每个分区每月只有一个过账缺项。请提供列差法的核算依据。",
            "M05": "部分门店缺多个月，且同一分区的多家门店可缺同一月。请结合门店季度合计与分区月合计还原。",
        }.get(kind, "每家门店最多缺一个月，请依据该行的季度合计减去其余两个月的净额反推。"),
        ("复核清单仅报告恢复值大于或等于 3000 元的空字段，按单个缺项判断。"
         if kind == "M02" else "复核清单须报告全部符合范围的空字段，每项恰好一次。"),
        '输出 JSON 对象，仅含数组 `repairs`。每项仅含 `store`（门店编号字符串）、`month`'
        '（jan、feb 或 mar）和 `amount`（恢复的整数金额）'
        + ("，另须包含整数 `region_total`（分区该月完整合计）和 `known_sum`"
           "（该分区该月原表非空的过账金额之和）" if kind == "M04" else "")
        + "。按 store 字典序升序，同店按 jan、feb、mar 的时间顺序排列。",
    ]
    if kind == "M03":
        parts.append(parts.pop(0))
    return "\n\n".join(parts), before, after


def make(kind, variant):
    prompt, before, after = _brief(kind)
    v = "ABC".index(variant)
    regions = [("E", "W"), ("N", "S", "W"), ("H", "K", "P", "Y")][v]
    n = (12000, 11000, 10000)[v] if kind == "M06" else (6, 7, 8)[v]
    # The visible variants share the same ledger unless a change requires new data.
    seed = "retail" if variant == "A" and kind != "M06" else f"{kind}-{variant}"
    ledger, controls = StringIO(), StringIO()
    rows = csv.writer(ledger, lineterminator="\n")
    totals = csv.writer(controls, lineterminator="\n")
    rows.writerow(("store", "region", "status", *_MONTHS, "quarter"))
    totals.writerow(("region", *_MONTHS))
    repairs, drafts = [], []
    for i, region in enumerate(regions):
        start = (i + v) % 3
        a, b, c = (start, (start + 1) % 3, (start + 2) % 3)
        # The M05 bipartite graph is a path with no cycles: the solution is unique.
        holes = [(a, b), (b, c), (c,)] if kind == "M05" else [(a,), (b,), (c,)]
        if kind == "M06":
            # Sample distinct positions and months reproducibly for each region.
            masks = {}
            counter = 0
            while len(masks) < 12:
                h = hashlib.sha256(f"{seed}/{region}/mask/{counter}".encode()).digest()
                masks[int.from_bytes(h[:4], "big") % n] = (h[4] % 3,)
                counter += 1
            draft_rows = set(list(masks)[-2:])
        else:
            masks = {1: holes[0], n // 2: holes[1], n - 1: holes[2], 2: (c,)}
            draft_rows = {2}
        sum_by_month = [0, 0, 0]
        for j in range(n):
            posted = j not in draft_rows
            store = f"{region}{(j * (n - 1) + i + v) % n + 1:05}"
            data = hashlib.sha256(f"{seed}/{store}".encode()).digest()
            amounts = [300 + int.from_bytes(data[k:k+2], "big") % 6401 for k in (0, 2, 4)]
            if j == 1:
                if kind == "M01":
                    amounts[a] = 0 if i == 0 else -175 * i - 9 * v
                elif kind == "M02" or seed == "retail":
                    amounts[a] = 3000
            if j == n // 2:
                amounts[b] = 1170 + 120 * i + data[6]
            if j == n - 1:
                amounts[c] = 4780 + data[7]
            if posted:
                for m in range(3):
                    sum_by_month[m] += amounts[m]
            exported = amounts.copy()
            for m in masks.get(j, ()):
                exported[m] = ""
                item = dict(store=store, month=_MONTHS[m], amount=amounts[m])
                (repairs if posted else drafts).append(item)
            quarter = "" if kind == "M04" and j in masks else sum(amounts)
            rows.writerow((store, region, "posted" if posted else "draft", *exported, quarter))
        totals.writerow((region, *sum_by_month))
        if kind == "M04":
            for item in repairs:
                if item["store"].startswith(region):
                    t = sum_by_month[_MONTHS.index(item["month"])]
                    item.update(region_total=t, known_sum=t - item["amount"])

    def ordered(items):
        return sorted(items, key=lambda r: (r["store"], _MONTHS.index(r["month"])))

    if kind == "M02":
        repairs = [r for r in repairs if r["amount"] >= 3000]
    repairs = ordered(repairs)
    wrong = [r.copy() for r in repairs]
    if kind == "M01":
        wrong = [r for r in wrong if r["amount"] != 0]
        trap = "将已恢复的零值作为空值丢弃。"
    elif kind == "M02":
        wrong = [r for r in wrong if r["amount"] > 3000]
        trap = "使用严格大于，遗漏恰好 3000 元的缺项。"
    elif kind == "M04":
        wrong[0]["known_sum"] += 1
        trap = "恢复金额正确，但第一项的列差核算依据错误。"
    elif kind == "M05":
        for left, right in zip(wrong, wrong[1:]):
            if left["store"] == right["store"]:
                left["amount"] += right["amount"]
                right["amount"] = 0
                break
        trap = "将两个月的差额并到一个月，行合计仍成立但分区月合计不成立。"
    elif kind == "M06":
        wrong.pop()
        trap = "分批处理遗漏一条应恢复的记录。"
    else:
        wrong = ordered(wrong + drafts)
        trap = "把草稿门店的缺项也列入结果。"
    return dict(prompt=prompt, files={"ledger.csv": ledger.getvalue(), "controls.csv": controls.getvalue()},
                before=before, after=after, invariants=["仅处理已过账门店", "季度合计等于三个月净额之和", "金额为整数元"],
                expected={"repairs": repairs}, wrong={"repairs": wrong}, trap=trap)


def solve(folder: Path, kind: str) -> dict:
    """Read only the two exported worksheets. Keep one residual per constraint."""
    with (folder / "controls.csv").open(encoding="utf-8", newline="") as f:
        totals = {(r["region"], m): int(r[m]) for r in csv.DictReader(f) for m in _MONTHS}
    remaining = totals.copy()
    missing, evidence = {}, {}
    by_row, by_col = {}, {key: set() for key in totals}
    with (folder / "ledger.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["status"] != "posted":
                continue
            store, region = r["store"], r["region"]
            balance = None if kind == "M04" and r["quarter"] == "" else int(r["quarter"])
            gaps = set()
            for m in _MONTHS:
                if r[m] == "":
                    gaps.add((store, m))
                    by_col[region, m].add((store, m))
                    missing[store, m] = region, m
                else:
                    value = int(r[m])
                    if balance is not None:
                        balance -= value
                    remaining[region, m] -= value
            if gaps:
                by_row[store] = [gaps, balance]
            elif balance:
                raise ValueError("Inconsistent complete row")
    pending = set(missing)
    values = {}
    while pending:
        progress = False
        for key in tuple(pending):
            col = missing[key]
            row = by_row[key[0]]
            if kind == "M04" and len(by_col[col]) == 1:
                amount = remaining[col]
                evidence[key] = dict(region_total=totals[col], known_sum=totals[col]-amount)
            elif kind != "M04" and len(row[0]) == 1:
                amount = row[1]
            elif kind == "M05" and len(by_col[col]) == 1:
                amount = remaining[col]
            else:
                continue
            values[key] = amount
            row[0].remove(key)
            if row[1] is not None:
                row[1] -= amount
            by_col[col].remove(key)
            remaining[col] -= amount
            pending.remove(key)
            progress = True
        if not progress:
            raise ValueError("Insufficient constraints")
    if any(remaining.values()) or any(b for _, b in by_row.values()):
        raise ValueError("Residual mismatch")
    return {"repairs": [
        dict(store=s, month=m, amount=values[s, m], **evidence.get((s, m), {}))
        for s, m in sorted(values, key=lambda cell: (cell[0], _MONTHS.index(cell[1])))
        if kind != "M02" or values[s, m] >= 3000
    ]}
