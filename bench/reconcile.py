"""Synthetic store ledgers and independent verification from exported sheets."""

import csv
import hashlib
from copy import deepcopy
from io import StringIO
from pathlib import Path

TITLE = "门店季度台账的缺项恢复与归属"
SCENARIO = "零售财务团队在季度关账前补齐已过账门店的月销售净额，并按归属区域汇总补录金额。"
FIT = "门店月净额与季度合计构成行约束，区域归属和分摊规则引入跨表核对及比例分配。"

_MONTHS = ("jan", "feb", "mar")
_AREAS = ("东区", "西区", "南区", "北区")
_THRESHOLDS = {"A": 3000, "B": 4150, "C": 1975}


def _brief(kind, limit, count):
    before, after = {
        "base": ("门店月度净额存在缺项。", "按季度合计恢复已过账的缺项，并按所在区域汇总。"),
        "M01": ("负金额带前置减号。", "引入会计括号记负数，保留原有负号写法和负季度合计。"),
        "M02": ("报告全部过账补录。", f"只上报单项补录金额达到 {limit} 元的项，汇总同步过滤。"),
        "M03": ("status 位于 tags 首段。", "将相同的 status 标签移至中间或末尾，其余标签的相对顺序不变。"),
        "M04": ("一行最多缺一个月。", "门店可能缺两个月，按缺月营业天数用最大余数法分摊未归属金额。"),
        "M05": ("每家门店整季归属固定区域。", "门店可在季度中转区，必须按月查询门店归属的生效区间。"),
        "M06": ("常规规模的台账按行还原。", f"在交付时限内核对全量 {count} 家门店的台账。"),
    }[kind]
    parts = [
        f"我们在做一季度关账。请帮我核对这 {count} 家门店的销售台账，列出需要补录的月净额，并按区域汇总补录金额。",
        "ledger.csv 每行对应一家门店，store 是唯一编号。tags 用 | 分隔各项标签。"
        "只处理 status=posted 的已过账记录，跳过 status=draft。"
        "jan、feb、mar 分别是一至三月的销售净额，quarter 是三个月的完整合计。金额以整数元计。"
        "月净额空白才表示缺项，0 是有效记录。"
        + ("账里同时有括号和减号两种负数写法，例如 (125) 与 -125 均表示负 125 元，季度合计也可能为负。"
           if kind == "M01" else ""),
        ("只有一个月缺失时，补入季度合计与已知月净额之和的差额。若缺两个月，我们约定按缺月营业天数，"
         "用最大余数法分摊这笔非负差额 D。对应的 days_jan、days_feb 或 days_mar 是营业天数 w，"
         "W 为两个缺月营业天数之和。先给每月分配 D×w 除以 W 的整数商，再将剩余整元按余数从大到小分配，"
         "每月至多加 1 元。若余数相同，较早的月份优先。"
         if kind == "M04" else "每家门店最多缺一个月，请根据季度合计和已知月净额还原。"),
        ("有门店在季中转区，ledger.csv 中的 region 仅表示季末归属。请用 history.csv 对照门店编号 store，"
         "按缺项所在月份确定当时的 region。每条记录覆盖 start 到 end 的月份，含两端，1、2、3 分别对应一至三月。"
         "每家门店每月只匹配一条记录，明细与汇总均按当月区域填列。"
         if kind == "M05" else "门店所属区域以 ledger.csv 的 region 为准。")
        + (f"本次仅上报单项补录金额大于或等于 {limit} 元的记录，按实际金额判断，不取绝对值。汇总也只计入上报项。"
           if kind == "M02" else "所有符合条件的缺项都要列出，即使补录金额为零或负数。"),
        "请交付一个 JSON 对象。repairs 数组记录每个补录项，字段为 store（门店编号字符串）、"
        "month（jan、feb 或 mar）、region（区域字符串）和 amount（补录整数金额）。"
        "按 store 字典序升序排列，同店按月份先后排列。by_region 对象以区域名为键，"
        "值为 repairs 中该区域的补录金额之和，仅含有补录项的区域。"
        + ("请附上 allocation_steps 数组供复核，每个双缺月门店的每个缺月各占一项，排序与 repairs 一致。"
           "每项包含 store、month 及四个整数 floor（商）、remainder（余数）、divisor（W）、"
           "extra（分配的额外元数，为 0 或 1）。" if kind == "M04" else "")
        + "不添加其他字段。",
    ]
    return dict(prompt="\n\n".join(parts), before=before, after=after,
                invariants=["仅处理已过账门店", "季度合计等于三个月净额之和", "汇总只计入明细中的补录项"])


def _csv(rows):
    buf = StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def make(kind, variant):
    v = "ABC".index(variant)
    limit = _THRESHOLDS[variant]
    count = (24000, 33000, 40000)[v] if kind == "M06" else (12, 17, 23)[v]
    task = _brief(kind, limit, count)
    # Hidden variants use different books. The position controls use identical
    # records, including draft noise, and change only the ordering of tags.
    seed = "visible" if v == 0 else f"{variant}/{kind}"
    header = ["store", "region", "tags", *_MONTHS, "quarter"]
    if kind == "M04":
        header.extend("days_" + month for month in _MONTHS)
    rows, controls = [header], [header]
    history = []
    repairs, evidence = [], []
    for i in range(count):
        digest = hashlib.sha256(f"store/{seed}/{i}".encode()).digest()
        store = f"{'ESW'[v]}{count - i:05}"
        area = (i + v) % 4
        ownership = [_AREAS[area]] * 3
        if kind == "M05":
            # The quarter-end area remains the third month's area.
            if i % 4 != 3:
                ownership[0] = _AREAS[area - 1]
                if i % 4 == 0:
                    ownership[1] = ownership[0]
                elif i % 4 == 2:
                    ownership[1] = _AREAS[area - 2]
            start = 1
            for end in range(1, 4):
                if end == 3 or ownership[end] != ownership[end-1]:
                    history.append([store, start, end, ownership[end-1]])
                    start = end + 1
        posted = i % 8 != 6
        tags = ["status=posted" if posted else "status=draft", "source=pos", f"batch={digest[7]}"]
        original = "|".join(tags)
        if kind == "M03":
            tags.insert(1 + (v + i) % 2, tags.pop(0))
        amounts = [500 + int.from_bytes(digest[j:j+2], "big") % 6200 for j in (0, 2, 4)]
        m = (i + v) % 3
        gaps = [] if i % 8 == 5 else [m]
        if kind == "M06":
            gaps = [m] if int.from_bytes(digest[8:10], "big") < 125 else []
        if i % 8 == 0:
            amounts[m] = limit
            amounts[(m + 1) % 3] = -125 - digest[6]
        elif i % 8 == 1:
            amounts[m] = -limit - 7000 - 3 * digest[11]
            if kind == "M01":
                # A return-heavy month forces a signed quarterly control total.
                amounts[m] = -15000 - int.from_bytes(digest[12:14], "big") % 4000
        elif i % 8 == 2:
            amounts[m] = 0
        elif i == 3:
            amounts[m] = limit + 1
        elif i == 4:
            amounts[m] = limit - 1
        elif i % 8 == 7:
            amounts[(m + 2) % 3] = -500
        days = [22, 20, 23]
        if kind == "M04" and i % 8 < 4:
            # The full ledger is constructed from a chosen residual. For two
            # missing months, nearest-integer rounding of the earlier share
            # (ties up) equals largest remainder with chronological tie-break.
            p, q = sorted((m, (m + 1) % 3))
            gaps = [p, q]
            x, y = ((20, 20), (15, 23), (24, 13), (16, 24))[i % 8]
            days[p], days[q] = x, y
            total = 3000 + 2 * digest[9] + 1
            if i % 8 == 3:
                total = 40 * (90 + digest[9])
            w = x + y
            amounts[p] = (2 * total * x + w) // (2 * w)
            amounts[q] = total - amounts[p]
            if posted:
                for index in gaps:
                    share = total * days[index]
                    evidence.append(dict(store=store, month=_MONTHS[index], floor=share // w,
                                         remainder=share % w, divisor=w, extra=amounts[index] - share // w))
        cells = []
        for j, value in enumerate([*amounts, sum(amounts)]):
            if j in gaps:
                cells.append("")
                if posted and (kind != "M02" or value >= limit):
                    repairs.append(dict(store=store, month=_MONTHS[j], region=ownership[j], amount=value))
            elif kind == "M01" and value < 0 and i % 8 != 7:
                cells.append(f"({-value})")
            else:
                cells.append(value)
        if kind == "M04":
            cells.extend(days)
        rows.append([store, ownership[2], "|".join(tags), *cells])
        if kind == "M03":
            controls.append([store, ownership[2], original, *cells])
    expected = dict(repairs=sorted(repairs, key=lambda r: r["store"]),
                    by_region={area: sum(r["amount"] for r in repairs if r["region"] == area)
                               for area in _AREAS if any(r["region"] == area for r in repairs)})
    if kind == "M04":
        expected["allocation_steps"] = sorted(evidence, key=lambda r: r["store"])
    files = {"ledger.csv": _csv(rows)}
    if kind == "M03":
        task["control_files"] = {"ledger.csv": _csv(controls)}
    elif kind == "M05":
        files["history.csv"] = _csv([["store", "start", "end", "region"], *reversed(history)])
    negative = deepcopy(expected)
    items = negative["repairs"]
    if kind == "M01":
        # Reproduce a sign error on one concrete accounting entry.
        row = next(row for row in rows[1:] if str(row[6]).startswith("(") and "status=posted" in row[2])
        item = next(item for item in items if item["store"] == row[0])
        item["amount"] += 2 * int(row[6][1:-1])
        trap = "把带括号的一笔季度负合计当作正数，导致补录和区域汇总错误。"
    elif kind == "M02":
        items[:] = [r for r in items if r["amount"] > limit]
        trap = "严格大于筛选遗漏恰好达到上报门槛的补录。"
    elif kind == "M03":
        items.clear()
        trap = "只在 tags 首段识别过账关键字，误判为没有待补记录。"
    elif kind == "M04":
        negative["allocation_steps"][0]["remainder"] += 1
        trap = "补录金额正确，但第一项分摊的余数核算有误。"
    elif kind == "M05":
        closing = {r[0]: r[1] for r in rows[1:]}
        for item in items:
            item["region"] = closing[item["store"]]
        trap = "统一使用季末归属，忽略调区生效月份。"
    elif kind == "M06":
        items.pop()
        trap = "合并批量核对结果时遗漏一个门店。"
    else:
        items[:] = [r for r in items if r["amount"] != 0]
        trap = "将已恢复的零值当作无记录，遗漏零销售月。"
    negative["by_region"] = {area: sum(r["amount"] for r in items if r["region"] == area)
                             for area in _AREAS if any(r["region"] == area for r in items)}
    return dict(**task, files=files, expected=expected, negative=negative, trap=trap)


def reference(folder: Path, kind: str, variant: str) -> dict:
    """Reconstruct the requested report from CSV values alone."""
    def stream(name):
        with (folder / name).open(encoding="utf-8-sig", newline="") as src:
            yield from csv.DictReader(src)

    def amount(value):
        if kind == "M01" and value.startswith("(") and value.endswith(")"):
            return -int(value[1:-1])
        return int(value)

    regions = {}
    if kind == "M05":
        for record in stream("history.csv"):
            for n in range(int(record["start"]), int(record["end"]) + 1):
                key = record["store"], _MONTHS[n - 1]
                if key in regions:
                    raise ValueError("Overlapping regions")
                regions[key] = record["region"]
    repairs, by_region, evidence = [], {}, []
    for row in stream("ledger.csv"):
        if dict(tag.split("=", 1) for tag in row["tags"].split("|"))["status"] != "posted":
            continue
        store = row["store"]
        missing = [key for key in _MONTHS if not row[key]]
        residual = amount(row["quarter"]) - sum(amount(row[key]) for key in _MONTHS if row[key])
        if not missing:
            if residual:
                raise ValueError("Inconsistent complete row")
            continue
        if len(missing) == 1:
            allocated = {missing[0]: residual}
        elif kind == "M04":
            days = {key: int(row["days_" + key]) for key in missing}
            divisor = sum(days.values())
            parts = {key: divmod(residual * days[key], divisor) for key in missing}
            left = residual - sum(x for x, _ in parts.values())
            extra = sorted(missing, key=lambda key: -parts[key][1])[:left]
            allocated = {}
            for key, (floor, remainder) in parts.items():
                bonus = int(key in extra)
                allocated[key] = floor + bonus
                evidence.append(dict(store=store, month=key, floor=floor, remainder=remainder,
                                     divisor=divisor, extra=bonus))
        else:
            raise ValueError("Missing allocation rule")
        for key, value in allocated.items():
            if kind == "M02" and value < _THRESHOLDS[variant]:
                continue
            region = regions[store, key] if regions else row["region"]
            repairs.append(dict(store=store, month=key, region=region, amount=value))
            by_region[region] = by_region.get(region, 0) + value
    repairs.sort(key=lambda r: r["store"])
    evidence.sort(key=lambda r: r["store"])
    result = dict(repairs=repairs, by_region=by_region)
    if kind == "M04":
        result["allocation_steps"] = evidence
    return result
