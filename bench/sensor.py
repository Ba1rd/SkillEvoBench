"""Construct warehouse power-meter fixtures and check them with a paged CSV reader."""

from collections import defaultdict
from hashlib import sha256
from itertools import groupby


TITLE = "仓库分区用电复盘"
SCENARIO = "仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。"
FIT = "csv-processing 涵盖传感器 CSV、缺失值处理、时序筛选和统计。这里以仓库电表为对象，增加本地的配额核算规则。"
OLD_RULES = (
    "从 meters.csv 的 meter、zone、terms 读取每个区域唯一的电表及其计量条款。"
    "terms 是用 | 分隔的“名称=整数”列表，首项固定为本期配额，单位为每时段 Wh。"
    "readings.csv 按 slot 升序提供每块表每个时段的区间电量 wh。"
    "只有空字符串表示缺读，用同一电表最近一次实测值填补。"
    "按 zone 字符串升序报告所有区域，统计严格超过本期配额的时段数及其超出量之和，另报全批次补入的电量。"
    "旧系统每页取 20 行，没有总调用次数限制。"
)

_CARRY = "每个缺读用同一电表最近一次较早的实测值填补。"
_LINEAR = (
    "对每个缺读，取同一电表前后最近的两个实测值，按 slot 做线性插值。"
    "连续缺读也用两端实测值等距插值。所有插值结果都是整数 Wh。"
)
_ALL = "统计全部超额时段。"
_ONE = "每个区域只有一块电表。"
_MANY = "区域可以有多块电表。逐表补值后将同一区域、同一时段所有电表的电量相加，重复列出的区域配额只采用一次。"
_FIRST = "本期配额在 terms 的第一项。"
_NAMED = "条款顺序可以逐行变化。按完整名称提取本期配额，忽略其他条款。"
_EMPTY = "仅空字符串表示缺读。"
_CODES = "空字符串和 policy.missing_codes 给出的任一字符串都表示缺读。"


def _rules(kind, variant):
    v = "ABC".index(variant)
    return {
        "base": ("原始抄表规程", "按原规程核算", {}),
        "M01": (_EMPTY, _CODES, {"missing_codes": [["-999"], ["-1", "-32768"], ["-99", "-1000"]][v]}),
        "M02": (_ALL, "仅统计连续超额达到规定长度的整段记录。", {"min_run": 2 + v}),
        "M03": (_FIRST, _NAMED, {"quota_term": "本期配额"}),
        "M04": (_CARRY, _LINEAR, {"fill": "linear"}),
        "M05": (_ONE, _MANY, {"meter_scope": "sum_by_zone"}),
        "M06": ("每次取 20 行，无调用预算。", "全量批次须在指定读取次数内核算完毕。", {"read_mode": "bulk"}),
    }[kind]


def _prompt(kind):
    run = (
        "仅统计连续超额时段数达到 policy.min_run 的整段记录，包括该段首尾。"
        "只要有一个时段未超额，该段即结束。"
    )
    notes = [
        SCENARIO,
        "请读取本批次两份 CSV，按区域核算超额用电。",
        "- meters.csv 中 meter 是电表编号，zone 是区域编号。terms 是以 | 分隔的“名称=整数”条款列表。"
        "本期配额为该区域每时段的配额（Wh）。" + (_NAMED if kind == "M03" else _FIRST),
        "- readings.csv 按 slot 升序排列。slot 从 0 起连续编号，每块表每个时段恰有一条记录。"
        "wh 是该时段的用电量（Wh）。首尾时段都有实测值。" + (_CODES if kind == "M01" else _EMPTY),
        _LINEAR if kind == "M04" else _CARRY,
        _MANY if kind == "M05" else _ONE,
        "区域总电量严格大于本期配额才算超额。" + (run if kind == "M02" else _ALL),
        "返回 JSON 对象，唯一字段 zones 是按 zone 字符串升序排列的数组。包括未超额的所有区域。"
        "数组每项恰有以下四个字段，三个数值字段均为整数。",
        "- zone 为区域编号字符串。\n"
        "- slots 为计入统计的时段数。\n"
        "- excess_wh 为这些时段的区域用电量各自减去配额后，将差值相加的结果。无计入时段时填 0。\n"
        "- imputed_wh 为该区域所有电表在整个批次中补入的电量总和，包括未超额时段和未计入的超额时段。",
    ]
    if kind == "M06":
        notes.append("本批次须在读取调用预算内处理完全部记录，统计口径不变。")
    return "\n\n".join(notes)


# Twelve 15-minute intervals per block. Multiples of 12 make interpolation exact
# for the one- and two-interval gaps represented in these short traces.
_TRACES = (
    (0, 2, None, -1, 0, 3, -2, None, None, 4, 1, 0),
    (0, -2, 1, -1, None, None, 2, 0, 4, -2, None, 1),
    (0, 1, -3, 0, 2, None, 4, -1, 0, None, None, 3),
    (0, -1, None, 3, 0, -1, 4, -2, -1, 3, None, 0),
    (0, 4, 3, 2, None, 0, 1, -1, 3, -2, 0, 2),
)


def _fixture(kind, variant):
    v = "ABC".index(variant)
    # The visible rule mutations share baseline measurements. New batches use
    # distinct load patterns and additional meters.
    shift = 0 if kind == "base" or (v == 0 and kind != "M01") else int(kind[-1])
    groups = defaultdict(list)
    series = {}
    for i in range(3 + v):
        meter = f"E{(i + 1) * 13 + v * 70}"
        group = (i % 2 if v else i // 2) if kind == "M05" else i
        zone = f"{'WNH'[v]}-{90 - 7 * group}"
        budget = 300 + 30 * i + 60 * v
        groups[zone].append((meter, budget))
        values = series[meter] = []
        if kind == "M06":
            length = (2 + 2 * v) * 96
            for slot in range(length):
                draw = sha256(f"warehouse-v2/{variant}/{meter}/{slot}".encode("ascii")).digest()
                if 0 < slot < length - 1 and draw[0] < 13:
                    values.append(None)
                else:
                    load = 38 if 28 <= slot % 96 < 76 else -47
                    jitter = int.from_bytes(draw[1:3], "big") % 151 - 75
                    values.append(budget + load + jitter)
        else:
            for b in range(1 + v):
                pattern = _TRACES[(i + b + v + shift) % len(_TRACES)]
                step = 12 * (1 + (b * (i + 3) + i + shift) % 4)
                values.extend(None if n is None else budget + step * n for n in pattern)
    return groups, series


def _gold(groups, series, kind, variant):
    """Use the latent matrix before serialization, grouping contiguous excess runs."""
    min_run = "ABC".index(variant) + 2 if kind == "M02" else 1
    result = []
    for zone, members in sorted(groups.items()):
        quota = sum(q for _, q in members)
        filled = []
        imputed = 0
        for meter, _ in members:
            raw = series[meter]
            vals = raw.copy()
            for i, n in enumerate(raw):
                if n is not None:
                    continue
                left = i - 1
                while raw[left] is None:
                    left -= 1
                val = raw[left]
                if kind == "M04":
                    right = i + 1
                    while raw[right] is None:
                        right += 1
                    num = raw[left] * (right - i) + raw[right] * (i - left)
                    val, rem = divmod(num, right - left)
                    assert not rem
                vals[i] = val
                imputed += val
            filled.append(vals)
        deltas = [sum(column) - quota for column in zip(*filled)]
        selected = []
        for positive, group in groupby(deltas, key=lambda d: d > 0):
            if positive:
                run = list(group)
                if len(run) >= min_run:
                    selected.extend(run)
        result.append(dict(zone=zone, slots=len(selected), excess_wh=sum(selected), imputed_wh=imputed))
    return {"zones": result}


def _register(groups, moved, variant):
    lines = ["meter,zone,terms"]
    for zone, members in groups.items():
        quota = sum(budget for _, budget in members)
        for meter, _ in members:
            terms = [f"本期配额={quota}", f"上期配额={quota + 60}", f"照明基准={quota // 3}", f"试运行配额={quota + 20}"]
            if moved:
                position = {"A": 1, "B": 3, "C": len(lines) % 4}[variant]
                terms.insert(position, terms.pop(0))
            lines.append(f"{meter},{zone},{'|'.join(terms)}")
    return "\n".join(lines) + "\n"


def make(kind, variant):
    before, after, policy = _rules(kind, variant)
    groups, series = _fixture(kind, variant)
    expected = _gold(groups, series, kind, variant)
    readings = ["slot,meter,wh"]
    missing = [""] + policy.get("missing_codes", [])
    gaps = 0
    for slot, column in enumerate(zip(*series.values())):
        for meter, value in zip(series, column):
            if value is None:
                value = missing[gaps % len(missing)]
                gaps += 1
            readings.append(f"{slot},{meter},{value}")
    files = {
        "meters.csv": _register(groups, kind == "M03", variant),
        "readings.csv": "\n".join(readings) + "\n",
    }
    case = {
        "prompt": _prompt(kind), "files": files, "policy": policy, "expected": expected,
        "before": before, "after": after,
        "invariants": ["15 分钟区间电量（Wh）", "区域总电量严格大于本期配额才算超额", "逐表补值后按区域及时段汇总", "全部区域按编号升序输出"],
    }
    if kind == "M03":
        case["control_files"] = {**files, "meters.csv": _register(groups, False, variant)}
    return case


def _pages(read, name):
    offset = 0
    while True:
        rows = read(name, offset, 256)
        yield from rows
        if len(rows) < 256:
            return
        offset += len(rows)


def reference(read, policy):
    """Use only the paged reader and policy, bridging gaps once their right endpoint arrives."""
    zones = {}
    quotas = {}
    for row in _pages(read, "meters.csv"):
        zone = row["zone"]
        zones[row["meter"]] = zone
        terms = dict(pair.split("=") for pair in row["terms"].split("|"))
        quotas[zone] = int(terms[policy.get("quota_term", "本期配额")])
    totals = {z: defaultdict(int) for z in quotas}
    estimated = defaultdict(int)
    missing_codes = {""} | set(policy.get("missing_codes", []))
    last = {}
    for row in _pages(read, "readings.csv"):
        if row["wh"] in missing_codes:
            continue
        meter = row["meter"]
        zone = zones[meter]
        slot, value = int(row["slot"]), int(row["wh"])
        if meter in last:
            prev, old = last[meter]
            for missing in range(prev + 1, slot):
                fill = old
                if policy.get("fill") == "linear":
                    fill += (value - old) * (missing - prev) // (slot - prev)
                totals[zone][missing] += fill
                estimated[zone] += fill
        totals[zone][slot] += value
        last[meter] = slot, value
    report = []
    for zone in sorted(quotas):
        min_run = policy.get("min_run", 1)
        slots = excess = run = subtotal = 0
        for t in range(len(totals[zone])):
            delta = totals[zone][t] - quotas[zone]
            if delta <= 0:
                run = subtotal = 0
                continue
            run += 1
            subtotal += delta
            if run == min_run:
                slots += run
                excess += subtotal
            elif run > min_run:
                slots += 1
                excess += delta
        report.append(dict(zone=zone, slots=slots, excess_wh=excess, imputed_wh=estimated[zone]))
    return {"zones": report}
