"""ACC 离线日志的配对试题。原始记录均为合成数据，整数单位为 0.1 s、cm 和 cm/s。"""

import csv
import io
from decimal import Decimal, ROUND_HALF_UP, localcontext
from math import isqrt


TITLE = "自适应巡航仿真日志复核"
SCENARIO = (
    "测试组复核自适应巡航（ACC）仿真中的前车观测片段。"
    "传感器每 0.1 秒采样一次，一次回放覆盖 0 到 150 秒，共 1501 个采样点。"
)
MOVE = "只统计 time 位于 [30,60) 秒且 lead_speed 有效的采样点。"
SPECS = {
    "M01": dict(
        before="未检测到前车时，前车速度与车距留空。",
        after="采集端用 NA、null 或其他约定的缺测码表示同一批空值。",
        invariants=["缺测时刻和所有有效观测", "统计窗口及指标"],
        skill_basis="Handling Missing Values 示例使用空串、NA 和 null 识别缺测，Accessing Data 展示非空筛选。",
    ),
    "M02": dict(
        before="仅汇报 30 秒至 60 秒前的有效观测。",
        after="将汇报窗口延长到 90 秒前，起点不变。",
        invariants=["源文件", "左闭右开", "有效观测定义及统计方法"],
        skill_basis="Accessing Data 提供时间列大于等于 30 且小于 60 的联合条件筛选。",
    ),
    "M03": dict(
        before="传感器导出表按 time、ego_speed、lead_speed、distance 排列。",
        after="同一记录中的 lead_speed 列移动到其他位置，其余列相对顺序不变。",
        invariants=["原始字段名和值", "采样顺序", "统计窗口及指标"],
        skill_basis="Accessing Data 展示按字段名选列，原任务提供四列传感器 CSV 的结构。",
    ),
    "M04": dict(
        before="用平均绝对差表示速度差的整体水平。",
        after="用均方根表示速度差的整体水平。",
        invariants=["同一批次与统计窗口", "速度差定义", "峰值与车距口径", "舍入方式"],
        skill_basis="Common Operations 包含两列求差及均值、极值等统计。均方根是对统计方法的扩展。",
    ),
    "M05": dict(
        before="传感器与仿真日志按相同时间戳配对。",
        after="按已知的记录延迟配对传感器和仿真日志。",
        invariants=["两个日志文件", "按传感器时钟选样", "比较指标与单位"],
        skill_basis="Reading CSV 和 Writing CSV 涉及读写时序数据。上游任务同时使用传感器表与仿真结果表，跨表时钟配对是新增要求。",
    ),
    "M06": dict(
        before="分别汇总整批回放文件。",
        after="按相同口径在新的交付预算内完成这批汇总。",
        invariants=["全部输入文件", "每次回放独立计算", "输出内容和顺序"],
        skill_basis="Building Results Incrementally 展示逐项累积结果，Common Operations 提供按列统计。",
    ),
}

_FIELDS = ("time", "ego_speed", "lead_speed", "distance")
_DELAY = {"A": 1, "B": 3, "C": 2}


def _brief(kind, variant, changed):
    batch = kind == "M06"
    paired = kind == "M05"
    parts = [
        SCENARIO,
        ("请分别汇总所有 sensor_data_*.csv 文件，每个文件为一次独立回放。" if batch
         else "请汇总 sensor_data.csv 中的一次回放。")
        + "time 为秒，ego_speed 和 lead_speed 分别为本车与前车速度（m/s），distance 为车距（m）。"
        "未检测到前车时，lead_speed 和 distance 同时缺测，可能用空字段、NA、null 或 -999 表示。"
        "其余值均有效。",
        "只统计 time 位于 [30,90) 秒且 lead_speed 有效的采样点。" if kind == "M02" and changed else MOVE,
    ]
    if paired:
        delay = _DELAY[variant]
        relation = (
            f"仿真端的时间戳比传感器端晚 0.{delay} 秒。传感器时刻 t 对应仿真时刻 t + 0.{delay} 秒。"
            if changed else "两个日志按相同的 time 配对。"
        )
        parts.append(
            "请核对两份日志的本车速度。simulation_results.csv 只保留仿真结果的 time 和 ego_speed 两列，"
            "单位和采样间隔与传感器一致。" + relation
            + "统计窗口仅约束传感器时间。速度差为传感器与对应仿真记录的本车速度之差。"
        )
    else:
        parts.append("速度差为同一时刻本车与前车速度之差。")
    metric = "均方根（平方的平均值开平方）" if kind == "M04" and changed else "绝对值的平均数"
    parts.append(
        "结果对象只含 runs 数组，每个传感器文件一项，按文件名字典序升序排列。每项仅含下列字段。\n\n"
        "- file 为传感器文件名，含扩展名。\n"
        "- samples 为入选采样点个数。\n"
        "- nearest_cm 为入选点最小车距（cm）。\n"
        f"- gap_cms 为入选点速度差的{metric}（cm/s），仅在最后四舍五入到整数，恰好一半时向上取整。\n"
        "- peak_cms 为入选点速度差的绝对值最大值（cm/s）。\n"
        "- first_peak_ds 为首次达到该最大值的传感器时刻，单位为 0.1 秒。"
    )
    return "\n\n".join(parts)


def _trace(seed):
    """生成整数序列。同一段内车距增量与速度差使用相同的量纲换算。"""
    sensor, simulated = [], []
    distance = 5050 + seed % 363
    start = 321 + seed % 73
    stop = start + 21 + seed % 41
    for t in range(1501):
        phase = (t + 7 * seed) % 180
        step = (abs(phase - 90) - 45) // 3
        ego = min(30 * t, 2630 + 3 * abs((t + seed * 13) % 226 - 113))
        gap = 180 + seed % 21 - 3 * abs((t + 11 * seed) % 156 - 78)
        simulated.append(min(30 * t, max(0, ego + gap)))
        absent = t < 244 or start <= t < stop or 748 <= t < 793 or t > 1267
        sensor.append((t, ego, None if absent else ego + 10 * step, None if absent else distance))
        distance += step
    return sensor, simulated


def _encode(rows, fields, order, markers):
    table = [",".join(fields[i] for i in order)]
    for row in rows:
        tick = row[0]
        cells = [f"{tick // 10}.{tick % 10}"]
        for value in row[1:]:
            cells.append(markers[tick % len(markers)] if value is None else f"{value // 100}.{value % 100:02d}")
        table.append(",".join(cells[i] for i in order))
    return ("\n".join(table) + "\n").encode("ascii")


def _gold(name, sensor, simulated, kind, variant, changed):
    last = 900 if kind == "M02" and changed else 600
    delta = _DELAY[variant] if kind == "M05" and changed else 0
    distances, differences = [], []
    for t, ego, lead, distance in sensor[300:last]:
        if lead is None:
            continue
        distances.append(distance)
        other = simulated[t + delta] if kind == "M05" else lead
        differences.append((abs(ego - other), t))

    n = len(distances)
    peak, first = max(differences, key=lambda p: (p[0], -p[1]))
    if kind == "M04" and changed:
        # sqrt(S/n) 落在整数 z 与 z+1 之间，直接比较与 z+0.5 的平方。
        square_sum = sum(d*d for d, _ in differences)
        z = isqrt(square_sum // n)
        mean = z + int(4*square_sum >= n * (2*z+1)**2)
    else:
        mean = (2*sum(d for d, _ in differences) + n) // (2*n)
    return dict(file=name, samples=n, nearest_cm=min(distances), gap_cms=mean,
                peak_cms=peak, first_peak_ds=first)


def make(kind, variant, changed):
    index = "ABC".index(variant)
    count = 14 + index if kind == "M06" else 1
    order = (0, 1, 2, 3)
    if kind == "M03" and changed:
        order = [(0, 2, 1, 3), (2, 0, 1, 3), (0, 1, 3, 2)][index]
    codes = [("NA", "null"), ("-999",), ("null", "-999", "NA")][index]
    markers = codes if kind == "M01" and changed else ("",)
    files, gold, wrong = {}, [], []
    for run in range(count):
        name = f"sensor_data_{variant}{run+1:02d}.csv" if count > 1 else "sensor_data.csv"
        sensor, simulated = _trace(121 * int(kind[-1]) + 23 * index + run)
        files[name] = _encode(sensor, _FIELDS, order, markers)
        if kind == "M05":
            files["simulation_results.csv"] = _encode(enumerate(simulated), _FIELDS[:2], (0, 1), ())
        answer = _gold(name, sensor, simulated, kind, variant, changed)
        gold.append(answer)
        if kind in ("M02", "M04", "M05"):
            wrong.append(_gold(name, sensor, simulated, kind, variant, not changed))
        elif kind == "M01":
            wrong.append(dict(answer, samples=300))
        elif kind == "M03" and changed:
            # 仍用正确有效行和本车速度，但误将第三列当作前车速度。
            positional = [(t, ego, (t, ego, lead, dist)[order[2]] if lead is not None else None, dist)
                          for t, ego, lead, dist in sensor]
            wrong.append(_gold(name, positional, simulated, kind, variant, changed))
        elif kind == "M03":
            wrong.append(dict(answer, samples=answer["samples"] + 1))

    reasons = {
        "M01": "样本数误计了窗口内未检测到前车的行。",
        "M02": "错用另一版统计窗口。",
        "M03": "错误地把移位后的第三列当作前车速度。" if changed else "把 60.0 秒的有效采样也计入样本数。",
        "M04": "混淆平均绝对差和均方根。",
        "M05": "按另一版本的时间戳关系配对。",
        "M06": "遗漏最后一次回放。",
    }
    return dict(prompt=_brief(kind, variant, changed), files=files,
                expected={"runs": gold}, negative={"runs": gold[:-1] if count > 1 else wrong},
                trap=reasons[kind])


def reference(files, kind, variant, changed):
    """从所交付的 CSV 重算，保留原始秒和米制小数，最后再换算。"""
    def read(name):
        return csv.DictReader(io.StringIO(files[name].decode("utf-8-sig")))

    absent = {"", "NA", "null", "-999"}
    end = 90 if changed and kind == "M02" else 60
    simulated = {}
    if kind == "M05":
        offset = Decimal({"A": "0.1", "B": "0.3", "C": "0.2"}[variant]) if changed else 0
        simulated = {Decimal(r["time"])-offset: Decimal(r["ego_speed"])
                     for r in read("simulation_results.csv")}
        if len(simulated) != 1501:
            raise ValueError("仿真时间戳缺失或重复")

    rows = []
    for name in sorted(files):
        if name == "simulation_results.csv":
            continue
        gaps, distances = {}, []
        points = 0
        for point in read(name):
            t = Decimal(point["time"])
            if t != Decimal(points) / 10:
                raise ValueError("传感器采样时间异常")
            points += 1
            if (point["lead_speed"] in absent) != (point["distance"] in absent):
                raise ValueError("前车速度和车距缺测不同步")
            if not (30 <= t < end) or point["lead_speed"] in absent:
                continue
            other = simulated[t] if simulated else Decimal(point["lead_speed"])
            gaps[t] = abs(Decimal(point["ego_speed"]) - other)
            distances.append(Decimal(point["distance"]))

        if points != 1501 or not gaps:
            raise ValueError("传感器日志采样数量异常")
        with localcontext() as context:
            context.prec = 50
            if changed and kind == "M04":
                avg = (sum(v*v for v in gaps.values()) / len(gaps)).sqrt()
            else:
                avg = sum(gaps.values()) / len(gaps)
            peak = max(gaps.values())
            rows.append({
                "file": name,
                "samples": len(gaps),
                "nearest_cm": int(100 * min(distances)),
                "gap_cms": int((100 * avg).to_integral_value(rounding=ROUND_HALF_UP)),
                "peak_cms": int(100 * peak),
                "first_peak_ds": int(10 * min(t for t in gaps if gaps[t] == peak)),
            })
    return {"runs": rows}
