"""Warehouse electricity telemetry. Fixtures use synthetic interval readings in Wh."""

import csv
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from pathlib import Path


TITLE = "仓库分区用电复盘"
SCENARIO = "仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。"
FIT = "csv-processing 涵盖传感器 CSV、缺失值处理、时间序列筛选与统计，适用于电表补值和分区汇总。"

_STRICT = "仅将区域用电量严格大于该区域配额的时段标为超额。"
_CARRY = "每个空读数用同一电表最近一个有读数的较早时段的值填补。"
_LINEAR = (
    "每个空读数改用同一电表前后最近的两个实测值，按时段编号做线性插值。"
    "连续缺读也用两端实测值等距插值。所有插值结果都是整数 Wh。"
)
_ALL = "按区域统计全部超额时段。"
_RUN = "按区域仅统计连续超额至少两个时段的整段记录，包括该段首尾。孤立的一次超额不计。"
_ONE = "每个区域仅有一块电表。"
_MANY = "一个区域可以有多块电表。同一区域的 quota_wh 会在台账中重复列出，每个时段只采用一次。"


def _prompt(kind):
    parts = [
        SCENARIO,
        "请读取两份 CSV，按区域核算本批次的超额用电。",
        "- meters.csv 是固定台账，meter 为电表编号，zone 为区域编号，quota_wh 是该区域每个时段的配额（Wh）。"
        + (_MANY if kind == "M05" else _ONE),
        "- readings.csv 按 slot 升序给出各电表的读数。slot 从 0 起连续编号，每个时段每块表恰有一行。"
        "wh 为该时段的用电量（Wh），空字段表示缺读。首尾时段均有实测值。",
        _LINEAR if kind == "M04" else _CARRY,
        "先逐表补值，再按区域汇总同一时段的用电量。",
        _RUN if kind == "M02" else _ALL,
        "输出 JSON 对象，唯一字段 zones 是按 zone 字符串升序排列的数组。每个区域都要输出，包括未超额的区域。"
        "每项只含以下字段。",
        "- zone 为区域编号字符串。",
        "- slots 为计入统计的时段数。",
        "- excess_wh 为这些时段的区域用电量减去对应配额后，将差值相加的结果。无计入时段时填 0。",
        "- imputed_wh 为该区域全部电表在整个批次中所有补入读数的总和，包括未超额时段。",
        "三个数值字段均为整数。",
    ]
    parts.insert(len(parts) if kind == "M03" else 1, _STRICT)
    return "\n\n".join(parts)


# Each pattern describes a three-hour block, relative to a meter's usual budget.
# Missing spans are bounded by observations. Steps of 12 permit exact interpolation
# over both one-slot and two-slot outages.
_CYCLES = (
    (0, 2, None, -1, 0, 3, -2, None, None, 4, 1, 0),
    (0, -2, 1, -1, None, None, 2, 0, 4, -2, None, 1),
    (0, 1, -3, 0, 2, None, 4, -1, 0, None, None, 3),
    (0, -1, None, 3, 0, -1, 4, -2, -1, 3, None, 0),
    (0, 4, 3, -2, None, 0, 1, -1, 3, -2, 0, 2),
)


def _fixture(kind, variant):
    v = "ABC".index(variant)
    count = 3 + v
    blocks = (90 + 5 * v) * 8 if kind == "M06" else 1 + v
    # Visible rule mutations reuse the baseline readings. Hidden cases never reuse
    # another mutation's readings. M01 changes only readings, not the register.
    shift = 0 if kind == "base" or (v == 0 and kind != "M01") else int(kind[-1])
    groups = defaultdict(list)
    series = {}
    for i in range(count):
        meter = f"E{(i + 1) * 13 + v * 70}"
        group = (i % 2 if v else i // 2) if kind == "M05" else i
        zone = f"{'WNH'[v]}-{90 - 7 * group}"
        budget = 300 + 30 * i + 60 * v
        groups[zone].append((meter, budget))
        values = series[meter] = []
        if kind == "M06":
            # Stable, independently keyed variation for each meter and interval.
            # Day shifts have higher load, with jitter and occasional missing readings.
            length = blocks * 12
            for slot in range(length):
                key = f"warehouse-v1/{variant}/{meter}/{slot}".encode("ascii")
                draw = sha256(key).digest()
                if 0 < slot < length - 1 and draw[0] < 13:
                    values.append(None)
                else:
                    shift_load = 38 if 28 <= slot % 96 < 76 else -47
                    jitter = int.from_bytes(draw[1:3], "big") % 151 - 75
                    values.append(budget + shift_load + jitter)
            continue
        for b in range(blocks):
            pattern = _CYCLES[(i + b + v + shift) % len(_CYCLES)]
            step = 12 * (1 + (b * (i + 3) + i + shift) % 4)
            values.extend(None if n is None else budget + step * n for n in pattern)
    return groups, series


def _gold(groups, series, kind, defect=None):
    """Derive labels directly on the original synthetic matrix before CSV export."""
    result = []
    for zone, members in sorted(groups.items()):
        quota = sum(q for _, q in members)
        filled = []
        imputed = 0
        for meter, _ in members[:1] if defect == "first" else members:
            raw = series[meter]
            vals = raw.copy()
            for i, n in enumerate(raw):
                if n is not None:
                    continue
                left = i - 1
                while raw[left] is None:
                    left -= 1
                val = raw[left]
                if kind == "M04" and defect != "carry":
                    right = i + 1
                    while raw[right] is None:
                        right += 1
                    # Weighted mean of the two observed endpoints.
                    num = raw[left] * (right - i) + raw[right] * (i - left)
                    val, rem = divmod(num, right - left)
                    assert not rem
                vals[i] = 0 if defect == "zero" else val
                imputed += vals[i]
            filled.append(vals)
        deltas = [sum(column) - quota for column in zip(*filled)]
        selected = []
        for positive, group in groupby(deltas, key=lambda d: d >= (0 if defect == "equal" else 1)):
            if positive:
                run = list(group)
                if kind != "M02" or defect == "isolated" or len(run) > 1:
                    selected.extend(run)
        result.append(dict(zone=zone, slots=len(selected), excess_wh=sum(selected), imputed_wh=imputed))
    return {"zones": result}


def make(kind, variant):
    groups, series = _fixture(kind, variant)
    expected = _gold(groups, series, kind)
    before, after, defect, trap = {
        "base": ("原始采集记录", "逐表补值并统计各区超额用电", "equal", "把恰好达到配额的时段也计入超额"),
        "M01": ("上一批次读数", "更换采集批次，读数及缺读位置变化", "zero", "将缺读视为零用电"),
        "M02": (_ALL, _RUN, "isolated", "仍然计入孤立的超额时段"),
        "M03": (f"场景后写明「{_STRICT}」", f"将「{_STRICT}」移至文末", "equal", "忽略末尾限制，将等于配额的时段计入"),
        "M04": (_CARRY, _LINEAR, "carry", "缺读仍按前值填充"),
        "M05": (_ONE, _MANY, "first", "每个区域仅提取台账中的第一块电表"),
        "M06": ("短时抽样核算", "连续多月的全量核算，按执行预算验收", "zero", "为压缩处理时间将空读数直接按零计"),
    }[kind]
    wrong = _gold(groups, series, kind, defect)
    assert wrong != expected
    register = ["meter,zone,quota_wh"]
    for zone, members in groups.items():
        quota = sum(budget for _, budget in members)
        register.extend(f"{meter},{zone},{quota}" for meter, _ in members)
    readings = ["slot,meter,wh"]
    for slot, column in enumerate(zip(*series.values())):
        readings.extend(f"{slot},{meter},{'' if value is None else value}" for meter, value in zip(series, column))
    return {
        "prompt": _prompt(kind),
        "files": {"meters.csv": "\n".join(register) + "\n", "readings.csv": "\n".join(readings) + "\n"},
        "before": before, "after": after, "expected": expected, "wrong": wrong, "trap": trap,
        "invariants": ["15 分钟区间电量（Wh）", "区域用电量严格大于配额才标为超额", "逐表补值后按区域及时段汇总", "全部区域按编号升序输出"],
    }


def solve(folder: Path, kind: str) -> dict:
    """Independent CSV solver. Process observations in order, closing gaps on the right."""
    zones = {}
    quotas = {}
    with (folder / "meters.csv").open(encoding="utf-8", newline="") as src:
        for row in csv.DictReader(src):
            zone = row["zone"]
            zones[row["meter"]] = zone
            quotas[zone] = int(row["quota_wh"])
    totals = {z: defaultdict(int) for z in quotas}
    estimated = defaultdict(int)
    last = {}
    with (folder / "readings.csv").open(encoding="utf-8", newline="") as src:
        for row in csv.DictReader(src):
            if not row["wh"]:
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
        limit = quotas[zone]
        above = {t: n - limit for t, n in totals[zone].items() if n > limit}
        if kind == "M02":
            above = {t: d for t, d in above.items() if t - 1 in above or t + 1 in above}
        report.append(dict(zone=zone, slots=len(above), excess_wh=sum(above.values()), imputed_wh=estimated[zone]))
    return {"zones": report}
