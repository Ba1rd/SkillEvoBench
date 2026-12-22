"""Offline factory traces. The two reference paths only take exported input files."""

import csv
import io
import math
from collections import defaultdict
from decimal import Decimal as D, ROUND_HALF_UP, localcontext
from fractions import Fraction as F
from itertools import pairwise
from random import Random


def _csv(columns, rows, seed):
    rows = list(rows)
    Random(seed).shuffle(rows)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(columns.split())
    writer.writerows(rows)
    return out.getvalue().encode()


def _parse(data):
    return csv.DictReader(io.StringIO(data.decode()))


def _prompt(title, key, body, kind, variant, changed):
    lines = list(body)
    at = {"A": (0, len(lines)), "B": (len(lines), 1), "C": (1, 0)}
    lines.insert(at[variant][int(kind == "M03" and changed)], key)
    return "# " + title + "\n\n" + "\n\n".join(lines) + "\n"


def _reflow(kind, variant, changed):
    # Synthetic controller playback. Calibrated crossing times can be solved
    # directly from the geometry of each trapezoid without integrating samples.
    b = "ABC".index(variant)
    seed = 19 * int(kind[-1]) + b
    scaled = kind == "M01" and changed
    low = (45 + b) if kind == "M02" and changed else 40
    held = kind == "M04" and not changed
    mes, links, traces, rows = [], [], [], []
    n = 180 + 48 * b if kind == "M06" else 7 + b
    for i in range(n):
        run = f"R{seed:03}{i:04}"
        thr = (217, 219, 221)[(seed + i) % 3]
        production = i % 7 != 6
        mes.append((run, "QA" if production else "SETUP", thr))
        # Hand cases include a tie, exact limits, and a brief
        # secondary peak separated by a plateau exactly at the threshold.
        base = (40, 43, 45 + b, 90, 91, 36 + b, 55)[i % 7]
        target = base if i < 7 else 32 + (i * 71 + seed) % 66
        order = [(i + seed + j) % 3 + 1 for j in range(3)]
        selected = (1, 2) if kind == "M05" and changed and i % 2 == 0 else (0, 1)
        candidates = []
        for j, num in enumerate(order):
            tc = f"T{num}"
            if j in selected:
                links.append((run, tc))
            duration = target + (0, 0 if i % 7 == 1 else 3 + b, -4)[j]
            # Rise crosses at 13 s, fall at x + 40/(10+drift). A secondary triangle
            # adds 4 s above threshold, including neither adjacent plateau.
            extra = 4 if b == 2 and i % 2 == 1 else 0
            x = duration + 9 - extra
            drift = (1 + (seed + i) % 6) if i % 7 in (1, 4, 5, 6) else 0
            shift = (seed + i * 3 + j) % 11
            points = [(0, -20), (10, -3), (18, 5), (24, 9 + shift), (x, 5),
                      (x + 8, -5 - drift), (x + 12, 0), (x + 15, 0)]
            if extra:
                points.extend([(x + 17, 2), (x + 19, 0)])
            points.append((x + 25, -8))
            for t, offset in points:
                clock = t + shift if t else 0
                traces.append((run, tc, clock * (1000 if scaled else 1), thr + offset))
            if j in selected:
                tal = (x - 10 + extra // 2) if held else duration - F(4 * drift, 10 + drift)
                candidates.append((tal, tc))
        tal, chosen = min(candidates)
        if production:
            rows.append(dict(run=run, tc=chosen, tal_ms=int(tal * 1000 + F(1, 2)),
                             status="ok" if low <= tal <= 90 else "review"))

    files = {
        "mes.csv": _csv("run mode liquidus_C", mes, seed),
        "active.csv": _csv("run tc", links, seed + 1),
        "traces.csv": _csv("run tc " + ("time_ms" if scaled else "time_s") +
                           " temp_C", traces, seed + 2),
    }
    method = ("相邻两点之间保持左端点温度，直到下一次采样。" if held else
              "相邻两点之间作线性插值，跨越液相线时只计实际高于阈值的那部分时间。")
    prompt = _prompt("回流焊炉仿真回放 · 液相线以上时间审核",
        "只交付 mes.csv 中 mode 为 QA 的炉次。", [
        "质量组在复查一批回流焊炉的历史模拟轨迹。inputs/mes.csv 给出每个炉次 run 的液相线温度 liquidus_C（摄氏度）。"
        "inputs/active.csv 用 (run, tc) 列出该炉次纳入审核的热电偶，其余测点忽略。",
        "在 inputs/traces.csv 按炉次、热电偶分别整理测温记录，按时间升序计算。time_s 表示秒，time_ms 表示毫秒，实际单位看表头。"
        "仅在每条曲线的首末采样之间，累计 temp_C 严格高于该炉次液相线的总时长 TAL。" + method,
        f"每炉取 TAL 最短的有效测点，若并列取 tc 字典序最小者。其时长在闭区间 [{low},90] 秒内标记 ok，否则标记 review。"
        "比较时使用精确时长，输出时才将时长转换为整数毫秒并四舍五入。",
        '提交 result.json，结构为 {"runs":[...]}。数组按 run 字典升序，每项只含 run、tc、tal_ms、status 四个字段，'
        "分别为炉次字符串、热电偶字符串、整数毫秒、状态字符串。"
    ], kind, variant, changed)
    wrong = [r.copy() for r in rows]
    wrong[0]["status"] = "review" if rows[0]["status"] == "ok" else "ok"
    delta = {
        "M01": "采集时标从秒切换为毫秒，热曲线不变。",
        "M02": f"审核时长窗口下限从 40 秒提高到 {45 + b} 秒，仍包含边界。",
        "M03": "只移动抽检炉次的筛选句。",
        "M04": "TAL 从左端点保持法切换到相邻样本线性插值。",
        "M05": "根据更新后的炉次与测点配对表重新确定审核范围。",
        "M06": "缩短整批回放报告的提交时限。",
    }[kind]
    return dict(prompt=prompt, files=files, expected={"runs": rows}, negative={"runs": wrong},
                trap="首个炉次的时长与状态不符合审核窗口。", delta=delta,
                basis="原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。")


def _reflow_reference(files, kind, variant, changed):
    # Independent replay: split all measured segments at crossing times.
    trace = defaultdict(list)
    for r in _parse(files["traces.csv"]):
        ms = int(r["time_ms"]) if "time_ms" in r else 1000 * int(r["time_s"])
        trace[r["run"], r["tc"]].append((ms, int(r["temp_C"])))
    enabled = defaultdict(set)
    for r in _parse(files["active.csv"]):
        enabled[r["run"]].add(r["tc"])
    minimum = {"A": 45000, "B": 46000, "C": 47000}[variant] if kind == "M02" and changed else 40000
    result = []
    for job in _parse(files["mes.csv"]):
        if job["mode"] != "QA":
            continue
        run = job["run"]
        threshold = int(job["liquidus_C"])
        times = {}
        for sensor in enabled[run]:
            duration = F(0)
            for (t, y), (u, z) in pairwise(sorted(trace[run, sensor])):
                if kind == "M04" and not changed:
                    z = y
                if min(y, z) > threshold:
                    duration += u - t
                elif max(y, z) > threshold:
                    duration += (u - t) * F(max(y, z) - threshold, abs(z - y))
            times[sensor] = duration
        tc = min(times, key=lambda k: (times[k], k))
        ms = times[tc]
        result.append({"run": run, "tc": tc, "tal_ms": int(ms + F(1, 2)),
                       "status": "ok" if minimum <= ms <= 90000 else "review"})
    return {"runs": sorted(result, key=lambda r: r["run"])}


def _hvac(kind, variant, changed):
    # Independent simulated fixtures. Models are quantised at the probe,
    # so the target is the specified estimate, not the hidden simulator tau.
    b = "ABC".index(variant)
    seed = 23 * int(kind[-1]) + b
    scaled = kind == "M01" and changed
    flag = kind == "M02" and changed
    half = kind == "M04" and changed
    ratio = F(1, 2) if half else F(632, 1000)
    records, traces, results = [], [], []
    for i in range(120 + 24 * b if kind == "M06" else 5 + b):
        run = f"H{seed:03}{i:04}"
        mode = "focus" if i % 5 != 4 else "spare"
        ambient = 16500 + (seed * 67 + i * 137) % 3000
        power = (30, 40, 50)[(seed + i) % 3]
        gain = 83 + (seed + i * 13) % 39
        span = gain * power
        probe = (b + i) % 2
        if kind == "M05" and changed and i % 3 != 1:
            probe = 1 - probe
        records.append((run, mode, f"P{probe}", power, ambient, ambient + span))
        for p in range(2):
            tau = 8 + (i * 5 + seed) % 11 + 4 * p
            ticks = [3000 * j + (430 if b and j % 3 == 2 else 0) for j in range(25)]
            if b == 2:
                ticks = [t for j, t in enumerate(ticks) if j not in (3, 6, 18)]
            wave = []
            for t in ticks:
                rise = round(-span * math.expm1(-t / (1000 * tau)))
                wave.append((t, rise))
                temp = str(D(ambient + rise) / 1000) if scaled else ambient + rise
                traces.append((run, f"P{p}", t, temp))
            if mode != "focus" or p != probe:
                continue
            for (start, v), (end, w) in pairwise(wave):
                if v < ratio * span <= w:
                    estimate = start + (end - start) * (ratio * span - v) / (w - v)
                    break
            else:
                raise ValueError(f"missing rise point: {run}")
            ms = math.floor(float(estimate) / math.log(2) + 0.5) if half else int(estimate + F(1, 2))
            result = dict(run=run, k_mC=gain, tau_ms=ms)
            if flag:
                result["slow"] = int(ms >= 15000)
            results.append(result)
    files = {
        "steps.csv": _csv("run mode probe power_pct base_mC steady_mC", records, seed),
        "log.csv": _csv("run probe t_ms " + ("temp_C" if scaled else "temp_mC"), traces, seed + 1)
    }
    method = ("取首次达到稳态温升 50% 的时刻，除以自然对数 ln(2) 得 τ。" if half else
              "用首次达到稳态温升 63.2% 的时刻估计 τ，比例精确采用 0.632。")
    extra = ("每项再加整数 slow，若已舍入的 tau_ms ≥ 15000 则为 1，否则为 0。" if flag else "")
    prompt = _prompt("工厂恒温车间 · 暖通仿真阶跃回放",
        "仅纳入 steps.csv 中 mode 为 focus 的试验。", [
        "请根据历史模拟日志辨识车间暖通系统的一阶升温响应。inputs/steps.csv 每次试验一行，run 是试验号，probe 是指定测点。"
        "功率从 0 阶跃到 power_pct 个百分点，时刻原点为阶跃发生时。base_mC 和 steady_mC 分别是标定的初温和稳态温度，单位毫摄氏度。",
        "inputs/log.csv 有多个测点，只取 (run, probe) 精确匹配的记录。按毫秒时刻 t_ms 升序计算。温度表头 temp_C 表示摄氏度，"
        "temp_mC 表示毫摄氏度。稳态温升取标定稳态温度减初温。增益 K = 稳态温升（毫摄氏度）除以功率变化的百分点数。",
        method + "以初温为基准计算各时刻温升。相邻样点之间按温度线性插值。不得提前舍入，最终 K 和 τ 均四舍五入到整数。",
        '提交 result.json，格式为 {"estimates":[...]}。按 run 字典升序，每项包含 run（字符串）、'
        "k_mC（K，整数毫摄氏度/百分点）、tau_ms（τ，整数毫秒）。" + extra + "不要返回其他字段。"
    ], kind, variant, changed)
    wrong = [r.copy() for r in results]
    wrong[0]["k_mC"] *= 100
    delta = {
        "M01": "采集日志由毫摄氏度改为摄氏度小数，标定表不变。",
        "M02": "辨识结果增报时间常数达到 15 秒的慢响应标记。",
        "M03": "只移动目标试验的筛选句。",
        "M04": "时间常数从 63.2% 到达时间改按半升温时间除以 ln(2) 估计。",
        "M05": "更新部分试验与指定测点的对应关系。",
        "M06": "缩短整批阶跃回放结果的交付时限。",
    }[kind]
    return dict(prompt=prompt, files=files, expected={"estimates": results},
                negative={"estimates": wrong}, trap="首条记录把百分点当成小数比例，增益放大了 100 倍。",
                delta=delta, basis="原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。")


def _hvac_reference(files, kind, changed):
    series = defaultdict(list)
    for item in _parse(files["log.csv"]):
        temp = D(item["temp_C"]) * 1000 if "temp_C" in item else D(item["temp_mC"])
        series[item["run"], item["probe"]].append((D(item["t_ms"]), temp))
    outputs = []
    with localcontext() as ctx:
        ctx.prec = 44
        ctx.rounding = ROUND_HALF_UP
        midpoint = kind == "M04" and changed
        for step in _parse(files["steps.csv"]):
            if step["mode"] != "focus":
                continue
            run = step["run"]
            points = sorted(series[run, step["probe"]])
            initial, final = D(step["base_mC"]), D(step["steady_mC"])
            cutoff = (initial + final) / 2 if midpoint else (initial * 368 + final * 632) / 1000
            j = next(k for k, point in enumerate(points) if point[1] >= cutoff)
            left, lower = points[j - 1]
            right, upper = points[j]
            crossing = right - (upper - cutoff) * (right - left) / (upper - lower)
            tau = crossing / D(2).ln() if midpoint else crossing
            k = (final - initial) / D(step["power_pct"])
            row = {"run": run, "k_mC": int(k.to_integral_value()), "tau_ms": int(tau.to_integral_value())}
            if kind == "M02" and changed:
                row["slow"] = int(row["tau_ms"] >= 15000)
            outputs.append(row)
    return {"estimates": sorted(outputs, key=lambda r: r["run"])}


def make(fam, kind, variant, changed):
    return {"reflow": _reflow, "hvac": _hvac}[fam](kind, variant, changed)


def reference(fam, files, kind, variant, changed):
    if fam == "reflow":
        return _reflow_reference(files, kind, variant, changed)
    if fam == "hvac":
        return _hvac_reference(files, kind, changed)
    raise KeyError(fam)
