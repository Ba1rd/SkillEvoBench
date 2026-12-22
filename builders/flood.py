"""合成站网的历史水位达标统计。台账用整数厘米，独立复算用有理数米。"""

import csv
import random
from collections import defaultdict
from datetime import date, timedelta
from fractions import Fraction
from io import StringIO


_SPEC = {
    "M01": ("水位统一按米记录 → 改用厘米或混合单位，表示同一读数。",
            "Best Practices 要求比较水位和阈值之前统一单位。"),
    "M02": ("至少有一个达标日的站点 → 达标天数达到指定下限的站点。",
            "上游 task.md 和 Processing Multiple Stations 均保留至少一天的站点。"),
    "M03": ("站点入选条件由开头移至后文，文字和数据不变。",
            "Best Practices 及原题只报告有达标日的站点。"),
    "M04": ("日最大值 → 日内观测值的算术平均数，重新统计历史水位达标天数。",
            "Why Daily Maximum? 区分捕捉峰值的最大值与趋势统计使用的平均值。"),
    "M05": ("按原始分区匹配阈值 → 调整部分站点所属分区，水位和分区阈值不变。",
            "Processing Multiple Stations 按站点查阈值，分区关系为本地派生。"),
    "M06": ("常规时限处理整批水位观测 → 收紧同一批次的交付时限。",
            "Processing Multiple Stations 对站点逐一聚合。时限为试点设置。"),
}


def _csv(rows):
    stream = StringIO(newline="")
    csv.writer(stream, lineterminator="\n").writerows(rows)
    return stream.getvalue().encode()


def _prompt(kind, n, changed, minimum, mean):
    level = "全部读数的算术平均值（不舍入）" if mean else "全部读数的最大值"
    clauses = [
        "统计合成站网的历史水位达标天数，数据均在 inputs/ 下。",
        "stations.csv 给出站号 station_id 与分区 zone，limits.csv 给出每区阈值 limit_cm（厘米）。",
        "levels.csv 每行是一次有效观测。value 的单位 unit 为 m（米）或 cm（厘米）。"
        "day 是本地日期，hour 是采样小时。",
        f"按站和日期求{level}。日值大于或等于本站所在区阈值算达标一天，每站每天最多计一次。"
        "没有观测的日期跳过。",
        "提交 result.json，只含数组 stations。每项只含 station_id（原字符串）和 days（达标天数整数）。"
        "按 days 降序，同天数按 station_id 字典序升序。",
    ]
    pos = (5, 3, 4)[n] if kind == "M03" and changed else 1
    clauses.insert(pos, f"只列出达标天数至少为 {minimum} 天的站点。")
    return "\n\n".join(clauses)


def make(fam, kind, variant, changed):
    if fam != "flood":
        raise ValueError(fam)
    delta, basis = _SPEC[kind]
    n = "ABC".index(variant)
    k = int(kind[-1])
    rng = random.Random(107 * k + 79 * n)
    minimum = 2 + n if kind == "M02" and changed else 1
    mean = kind == "M04" and changed
    count, days = ((170 + 40 * n, 28) if kind == "M06" else (3 + 2 * n, 3 + n))
    start = date(2025, n * 4 + 1, k)
    zones = {"Z1": 200 + n * 35, "Z2": 260 + n * 35, "Z3": 320 + n * 35}
    route, records = [], []
    summary = []
    codes = rng.sample(range(100000, 999999), count)
    active = list(zones)
    rng.shuffle(active)
    # 确保次站在重新分区后有更低的阈值。
    if active[1] == "Z1":
        active[1], active[2] = active[2], active[1]
    for i, code in enumerate(codes):
        station = f"S{code}"
        zone = active[i % 3]
        owner = "Z1" if kind == "M05" and changed and i % 3 == 1 else zone
        route.append((station, owner))
        target_days = (days - 1, 1, 0)[i] if i < 3 else rng.randint(0, days)
        offset_days = rng.randrange(days)
        observed = 0
        for d in range(days):
            if n == 2 and i == 2 and d == 1:
                continue
            # 第一天峰值恰达标，第二天日均恰达标，其余读数远离边界。
            offsets = (-7, -1)
            if d < target_days:
                offsets = [(-1, 0), (-3, 3), (2, 5)][min(d, 2)]
            cm = [zones[zone] + offset for offset in offsets]
            if n == 2 and i >= 3 and d % 2:
                cm.append(cm[0])
            threshold = zones[owner]
            hit = sum(cm) >= threshold * len(cm) if mean else max(cm) >= threshold
            observed += int(hit)
            for j, value in enumerate(cm):
                use_cm = kind == "M01" and changed and (not n or (j + i + d) % 2 == 0)
                encoded = str(value) if use_cm else f"{value // 100}.{value % 100:02d}"
                records.append((station, start + timedelta(days=(d + offset_days) % days), 6 + 6 * j, encoded,
                                "cm" if use_cm else "m"))
        summary.append({"station_id": station, "days": observed})
    rng.shuffle(route)
    if n:
        rng.shuffle(records)
    else:
        records.sort(key=lambda row: row[:3])
    summary.sort(key=lambda x: (-x["days"], x["station_id"]))
    selected = [s for s in summary if s["days"] >= minimum]
    files = {
        "stations.csv": _csv([("station_id", "zone"), *route]),
        "limits.csv": _csv([("zone", "limit_cm"), *zones.items()]),
        "levels.csv": _csv([("station_id", "day", "hour", "value", "unit"), *records]),
    }
    return dict(prompt=_prompt(kind, n, changed, minimum, mean), files=files,
                expected={"stations": selected}, negative={"stations": summary},
                trap="漏看入选条件，连没有达标日的站点也一并提交。",
                delta=delta, basis=basis)


def reference(fam, files, kind, variant, changed):
    """仅按三个实际 CSV 表的列名、记录和连接关系计算，以米为单位做精确比较。"""
    def read(path):
        return csv.DictReader(StringIO(files[path].decode("utf-8")))
    zones = {r["zone"]: Fraction(int(r["limit_cm"]), 100) for r in read("limits.csv")}
    limits = {r["station_id"]: zones[r["zone"]] for r in read("stations.csv")}
    by_day = defaultdict(list)
    for row in read("levels.csv"):
        factor = {"cm": 100, "m": 1}[row["unit"]]
        by_day[row["station_id"], row["day"]].append(Fraction(row["value"]) / factor)
    qualified = defaultdict(set)
    for (station, day), values in by_day.items():
        if kind == "M04" and changed:
            ok = sum(values) / len(values) >= limits[station]
        else:
            ok = any(value >= limits[station] for value in values)
        if ok:
            qualified[station].add(day)
    limit = {"A": 2, "B": 3, "C": 4}[variant] if kind == "M02" and changed else 1
    rows = [{"station_id": s, "days": len(qualified[s])} for s in sorted(limits)
            if len(qualified[s]) >= limit]
    return {"stations": sorted(rows, key=lambda x: x["days"], reverse=True)}
