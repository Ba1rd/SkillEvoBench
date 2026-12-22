"""Synthetic books, export rules and a separate solver for store reconciliation."""

import csv
import hashlib
from io import StringIO

TITLE = "门店季度台账的缺项恢复与归属"
SCENARIO = "零售财务团队在季度关账前补齐过账门店缺失的月销售净额，并按归属区域汇总补录金额。"
FIT = "原始 Skill 提供电子表格合计约束与跨表核对思路。本地处理器将其落实为门店旧版台账的关账流程。"
OLD_RULES = (
    "读取 ledger.csv，每个 store 一行。tags 由 | 分隔，首段为 status=posted 或 status=draft，"
    "仅处理 posted。jan、feb、mar 是整数元月销售净额，负数写作前置减号。每行最多一个月为空，0 有效。"
    "按季度合计 quarter 减去已知两个月净额，恢复全部过账空项，按门店固定的 region 归集。"
    "返回 repairs 数组，每项含 store、month、region 和整数 amount，按门店编号字典序、月份时间顺序升序排列。"
    "by_region 对象保存各区域补录金额之和，仅列有补录的区域。旧版默认每次读 20 行。"
)

_MONTHS = ("jan", "feb", "mar")
_AREAS = ("东区", "西区", "南区", "北区")


def _brief(kind, limit):
    before, after, policy = {
        "base": ("门店月度净额存在缺项。", "按季度合计恢复已过账的缺项，并按所在区域汇总。", {}),
        "M01": ("负金额带前置减号。", "财务系统新增会计格式，金额字段中的 (n) 表示负整数 −n，原有减号仍有效。",
                {"amount_format": "accounting"}),
        "M02": ("报告全部过账补录。", f"本次只上报单项补录金额大于或等于 {limit} 元的项。按有符号金额筛选，汇总同步过滤。",
                {"minimum_amount": limit}),
        "M03": ("status 固定在 tags 首段。", "导出器调整了 status 标签的位置。按精确键名读取，标签顺序不影响过账状态。",
                {"tag_order": "any"}),
        "M04": ("一行最多缺一个月。", "门店可能缺两个月，按缺月营业天数用最大余数法分摊未归属金额。",
                {"allocation": "largest_remainder_days"}),
        "M05": ("每家门店整季归属固定区域。", "门店可在季度中转区，必须按月查询门店归属的生效区间。",
                {"region_source": "effective_month"}),
        "M06": ("旧接口每次默认读取 20 行。", "本期统一处理大批门店台账，须在读取次数预算内完成相同的补录任务。",
                {"read_mode": "bulk"}),
    }[kind]
    details = {
        "M04": (
            "一个缺月时直接取差额。两个缺月时，差额 D 非负。以缺月对应的 days_jan、days_feb 或 days_mar "
            "为正整数权重 w，W 为两个缺月权重之和。对每个缺月取 D×w 除以 W 的整数商与余数。"
            "先分配整数商，剩余整元按余数从大到小依次分配，每月最多加 1 元，同余数优先较早月份。"
        ),
        "M05": (
            "ledger.csv 的 region 只表示季末归属。查询 history.csv，按 store 和月份序号（jan=1、feb=2、mar=3）"
            "匹配 start 到 end 的闭区间，每店每月唯一匹配。明细和汇总均采用匹配记录的 region。"
        ),
    }
    parts = [
        SCENARIO,
        "ledger.csv 每行对应唯一门店 store。tags 是用 | 分隔的键值标签，"
        + ("status 位置不固定。" if kind == "M03" else "首段为 status 标签。")
        + "只处理 status=posted，忽略 status=draft。jan、feb、mar 分别是前三个月的销售净额，"
          "quarter 是三个月的完整合计。金额为整数元，空字段代表缺项，0 是有效值。"
        + ("" if kind == "M05" else "按该行的 region 归属门店。"),
        after,
        "用 quarter 减去所有非空月份净额得到待补差额。"
        + (details["M04"] if kind == "M04" else "每行最多缺一个月，直接按差额补录。")
        + (details["M05"] if kind == "M05" else "")
        + ("" if kind == "M02" else "报告所有符合过账条件的缺项，保留零值和负数。"),
        "输出 JSON 对象。repairs 数组每项包含 store（门店编号字符串）、month（jan、feb 或 mar）、"
        "region（区域字符串）和 amount（补录整数金额）。按 store 字典序升序，同店按时间先后排列。"
        "by_region 对象以区域名为键，值为 repairs 中该区域的金额之和，仅含有补录项的区域。"
        + ("另须给出 allocation_steps 数组，仅列双缺月门店的每个缺月，排序与 repairs 一致。"
           "每项包含 store、month 及四个整数 floor（商）、remainder（余数）、divisor（W）、"
           "extra（分配的额外元数，为 0 或 1）。" if kind == "M04" else "")
        + "不添加其他字段。",
    ]
    return dict(prompt="\n\n".join(parts), before=before, after=after, policy=policy,
                invariants=["仅处理已过账门店", "季度合计等于三个月净额之和", "汇总只计入明细中的补录项"])


def _csv(rows):
    buf = StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def make(kind, variant):
    v = "ABC".index(variant)
    limit = (3000, 4150, 1975)[v]
    task = _brief(kind, limit)
    count = (768, 1157, 2039)[v] if kind == "M06" else (12, 17, 23)[v]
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
        store = f"{'ESW'[v]}{count - i:04}"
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
            gaps = [m] if digest[8] < 11 else []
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
    return dict(**task, files=files, expected=expected)


def reference(read, policy):
    """Recompute from the exported cells and public policy, without the latent book."""
    def stream(name):
        offset = 0
        while True:
            batch = read(name, offset, 256)
            yield from batch
            if len(batch) < 256:
                return
            offset += len(batch)

    def amount(value):
        if policy.get("amount_format") == "accounting" and value.startswith("(") and value.endswith(")"):
            return -int(value[1:-1])
        return int(value)

    regions = {}
    if policy.get("region_source") == "effective_month":
        for record in stream("history.csv"):
            for n in range(int(record["start"]), int(record["end"]) + 1):
                key = record["store"], _MONTHS[n - 1]
                if key in regions:
                    raise ValueError("Overlapping regions")
                regions[key] = record["region"]
    repairs, by_region, evidence = [], {}, []
    for row in sorted(stream("ledger.csv"), key=lambda r: r["store"]):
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
        elif policy.get("allocation") == "largest_remainder_days":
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
            raise ValueError("Missing allocation policy")
        for key, value in allocated.items():
            if "minimum_amount" in policy and value < policy["minimum_amount"]:
                continue
            region = regions[store, key] if regions else row["region"]
            repairs.append(dict(store=store, month=key, region=region, amount=value))
            by_region[region] = by_region.get(region, 0) + value
    result = dict(repairs=repairs, by_region=by_region)
    if policy.get("allocation") == "largest_remainder_days":
        result["allocation_steps"] = evidence
    return result
