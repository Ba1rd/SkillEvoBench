"""Create warehouse energy scenarios and verify them independently from CSV."""

import csv
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
from itertools import groupby


TITLE = "仓库分区用电复盘"
SCENARIO = "仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。"
FIT = "csv-processing 涵盖传感器 CSV、缺失值处理、时序筛选和统计。这里以仓库电表为对象，增加本地的配额核算规则。"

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
_CODES = {"A": ["-999"], "B": ["-1", "-32768"], "C": ["-99", "-1000"]}
_MIN_RUN = {"A": 2, "B": 3, "C": 4}
_DAYS = {"A": 90, "B": 95, "C": 100}


def _rules(kind, variant):
    markers = "、".join(_CODES[variant])
    return {
        "base": ("原始抄表规程", "按区域统计超额时段、超出量和补入电量。", "将恰好达到配额也算作超额"),
        "M01": (_EMPTY, f"除了空字段，读数为 {markers} 时也视为缺读。", "将新增缺读标记当作实测读数"),
        "M02": (_ALL, f"只统计连续超额至少 {_MIN_RUN[variant]} 个时段的整段记录，包括该段首尾。一旦未超额，该段即结束。", "仍然统计全部超额时段"),
        "M03": (_FIRST, _NAMED, "仍按第一项提取配额，误用了上期配额"),
        "M04": (_CARRY, _LINEAR, "仍用上一个实测值填补缺读"),
        "M05": (_ONE, _MANY, "同一区域只计第一块电表的用电量"),
        "M06": ("短时段核算", f"这次要一次核完 {_DAYS[variant]} 天的全部记录，统计口径不变。", "用零值替代全部缺读"),
    }[kind]


def _prompt(kind, variant):
    _, change, _ = _rules(kind, variant)
    notes = [
        "我们在复盘仓库分区用电情况。每块电表按 15 分钟记录电量，采集掉线时会缺读。"
        "请根据本批次的台账和读数，帮我算出各区超额用电的时段数和超出量，并单独汇总补入的电量。"
        + (change if kind == "M06" else ""),
        "- 台账 meters.csv 中，meter 是电表编号，zone 是区域编号。terms 中各项用 | 分隔，格式为“名称=整数”。"
        "本期配额是该区域每时段的用电配额（Wh）。" + (change if kind == "M03" else _FIRST),
        "- 读数表 readings.csv 按 slot 升序排列。slot 从 0 起连续编号，每块表每个时段恰有一条记录。"
        "wh 是该时段的用电量（Wh）。首尾时段都有实测值。" + (change if kind == "M01" else _EMPTY),
        (change if kind == "M04" else _CARRY) + (change if kind == "M05" else _ONE),
        "区域在一个时段内的总电量严格大于本期配额才算超额。" + (change if kind == "M02" else _ALL),
        "请把结果整理成 JSON 对象，唯一字段 zones 是按 zone 字符串升序排列的数组。未超额的区域也要列出。"
        "数组每项只保留以下四个字段，三个数值字段都用整数。",
        "- zone 为区域编号字符串。\n"
        "- slots 为计入统计的时段数。\n"
        "- excess_wh 为计入时段的超出量之和。每个时段的超出量等于区域用电量减去本期配额。无计入时段时填 0。\n"
        "- imputed_wh 为该区域所有电表在整个批次中补入的电量总和，包括未超额时段和未计入的超额时段。",
    ]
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
            length = _DAYS[variant] * 96
            for slot in range(length):
                draw = sha256(f"warehouse-v3/{variant}/{meter}/{slot}".encode("ascii")).digest()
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


def _gold(groups, series, kind, variant, negative=False):
    """Use the latent matrix before serialization, grouping contiguous excess runs."""
    min_run = "ABC".index(variant) + 2 if kind == "M02" and not negative else 1
    result = []
    for zone, members in sorted(groups.items()):
        quota = sum(q for _, q in members)
        if negative and kind == "M05":
            members = members[:1]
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
                if kind == "M04" and not negative:
                    right = i + 1
                    while raw[right] is None:
                        right += 1
                    num = raw[left] * (right - i) + raw[right] * (i - left)
                    val, rem = divmod(num, right - left)
                    assert not rem
                if negative and kind == "M06":
                    val = 0
                vals[i] = val
                imputed += val
            filled.append(vals)
        deltas = [sum(column) - quota for column in zip(*filled)]
        selected = []
        for positive, group in groupby(deltas, key=lambda d: d >= (0 if negative and kind == "base" else 1)):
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
    before, after, trap = _rules(kind, variant)
    groups, series = _fixture(kind, variant)
    expected = _gold(groups, series, kind, variant)
    readings = ["slot,meter,wh"]
    missing = [""] + (_CODES[variant] if kind == "M01" else [])
    naive = {meter: vals.copy() for meter, vals in series.items()}
    gaps = 0
    for slot, column in enumerate(zip(*series.values())):
        for meter, value in zip(series, column):
            if value is None:
                value = missing[gaps % len(missing)]
                if value:
                    naive[meter][slot] = int(value)
                gaps += 1
            readings.append(f"{slot},{meter},{value}")
    files = {
        "meters.csv": _register(groups, kind == "M03", variant),
        "readings.csv": "\n".join(readings) + "\n",
    }
    wrong_groups = dict(groups)
    if kind == "M03":
        for row in csv.DictReader(files["meters.csv"].splitlines()):
            first = int(row["terms"].split("|")[0].split("=")[1])
            wrong_groups[row["zone"]] = [(row["meter"], first)]
    negative = _gold(wrong_groups, naive, kind, variant, negative=True)
    assert negative != expected
    case = {
        "prompt": _prompt(kind, variant), "files": files, "expected": expected,
        "negative": negative, "trap": trap,
        "before": before, "after": after,
        "invariants": ["15 分钟区间电量（Wh）", "区域总电量严格大于本期配额才算超额", "逐表补值后按区域及时段汇总", "全部区域按编号升序输出"],
    }
    if kind == "M03":
        case["control_files"] = {**files, "meters.csv": _register(groups, False, variant)}
    return case


def _rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def reference(folder: Path, kind, variant):
    """Compute ground truth from CSV only. Fill gaps when their right endpoint arrives."""
    zones = {}
    quotas = {}
    for row in _rows(folder / "meters.csv"):
        zone = row["zone"]
        zones[row["meter"]] = zone
        terms = dict(pair.split("=") for pair in row["terms"].split("|"))
        quotas[zone] = int(terms["本期配额"])
    totals = {z: defaultdict(int) for z in quotas}
    estimated = defaultdict(int)
    missing_codes = {""} | (set(_CODES[variant]) if kind == "M01" else set())
    last = {}
    for row in _rows(folder / "readings.csv"):
        if row["wh"] in missing_codes:
            continue
        meter = row["meter"]
        zone = zones[meter]
        slot, value = int(row["slot"]), int(row["wh"])
        if meter in last:
            prev, old = last[meter]
            for missing in range(prev + 1, slot):
                fill = old
                if kind == "M04":
                    fill += (value - old) * (missing - prev) // (slot - prev)
                totals[zone][missing] += fill
                estimated[zone] += fill
        totals[zone][slot] += value
        last[meter] = slot, value
    report = []
    for zone in sorted(quotas):
        min_run = _MIN_RUN[variant] if kind == "M02" else 1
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
