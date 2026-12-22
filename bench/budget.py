"""航天预算工作簿。出题用完整账本，复核时只使用已遮蔽的工作簿。"""

from copy import deepcopy
from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction
from hashlib import sha256

from bench.sheets import read_book, write_book


TITLE = "航天预算工作簿的缺项恢复与增长分析"
SCENARIO = (
    "航天项目办公室要补齐六个财年的项目预算，并核对 Science 领域的年度汇总与分析指标。"
    "本题使用合成工作簿，以可回填的单元格清单交付。"
)
MOVE = "Growth Analysis 各财年的汇总只计入该财年归属 Science 的项目。"
YEARS = [f"FY{year}" for year in range(2019, 2025)]
FILE = "space_budget_incomplete.xlsx"
SPECS = {
    "M01": dict(
        before="项目预算只用 ??? 标记缺项。",
        after="另一套导出模板引入不同的缺项标记。",
        invariants=["项目金额和缺项坐标", "跨表约束", "汇总口径"],
        skill_basis="Recovery Strategy 的缺项识别和可解性判断，原任务用 ??? 标记缺项。",
    ),
    "M02": dict(
        before="Growth Analysis!B8 统计 FY2019 至 FY2023 的年均预算。",
        after="年均预算范围纳入 FY2024。",
        invariants=["六个财年的原始记录", "年度汇总", "精确到十分之一的算术平均值"],
        skill_basis="Cross-Validation 要求核对汇总约束。以原题分析指标的财年范围争议为依据。",
    ),
    "M03": dict(
        before="Budget 中六个财年按时间升序排列。",
        after="财年表头随数据列一起移动，财年顺序发生变化。",
        invariants=["项目与财年对应的金额", "同比所属财年", "缺项的逻辑地址"],
        skill_basis="Year-over-Year Change 和 Chain Dependencies 依赖财年对应关系。",
    ),
    "M04": dict(
        before="使用五次年度同比增幅的算术平均。",
        after="改用首末财年间的复合年增长率。",
        invariants=["六个财年的工作簿", "Science 年度金额", "按基点报告"],
        skill_basis="Year-over-Year Change 与 Compound Annual Growth Rate 对应两种增长口径。",
    ),
    "M05": dict(
        before="各项目在六个财年内归属不变。",
        after="部分项目的领域归属从指定财年起调整。",
        invariants=["项目原始预算", "合计与同比约束", "各财年按当年归属汇总"],
        skill_basis="Chain Dependencies 涉及跨表约束，需核对分项与汇总的一致性。",
    ),
    "M06": dict(
        before="整批恢复全部项目和汇总项。",
        after="在更严格的交付预算内完成同一批次。",
        invariants=["工作簿字节", "缺项数量", "汇总口径与精度"],
        skill_basis="整批执行 Recovery Strategy 中的跨表恢复和复核流程。",
    ),
}


def _brief(kind, changed):
    if kind == "M04":
        growth = "FY2019 至 FY2024 的复合年增长率" if changed else "FY2020 至 FY2024 各年相对上一财年的同比增长率的算术平均值"
        metric = (
            f"B8 需要填入 Science 年度汇总金额在 {growth}，以整数基点报告（1% 为 100 基点）。"
        )
    else:
        last = "FY2023" if kind == "M02" and not changed else "FY2024"
        metric = (
            f"B8 需要填入 Science 在 FY2019 至 {last}（含首尾）的年均预算，取算术平均。"
            "以千美元的十分之一为单位报告整数，例 12.3 千美元记为 123。"
        )
    flags = "“???”、“缺报”、“待补”或“N/A”" if kind == "M01" else "“???”"
    return "\n\n".join([
        f"请为航天项目办公室整理 {FILE} 的回填清单，补齐 FY2019 至 FY2024 的预算和分析表。金额以千美元计。",
        f"Budget 每个 project 缺一笔预算，标记为{flags}。各表用项目编号和财年表头对应。",
        "Controls 每个项目有一条核对记录。six_year_sum 表示六年总预算，"
        "yoy_percent 表示缺项财年相对前一财年的同比变动百分数（如 -10 表示减少 10%）。记录均为精确值。",
        "Assignments 记录各项目每年的领域归属。Growth Analysis 的 B2 至 B7 是 A 列对应财年的领域预算总额。",
        MOVE,
        metric + "所有计算均保留完整精度，只在最终填入 B8 时四舍五入，恰好一半时远离零。",
        "请返回仅含 budget 和 growth 的对象。budget 是对象，每个缺项的键为 project 与财年用 / 连接的字符串"
        "（如 PX/FY2022），值为应补的整数金额。growth 是对象，键为 B2 至 B8 的单元格地址，值为对应整数。",
    ])


def _ledger(kind, variant, changed):
    v = "ABC".index(variant)
    count = (240, 340, 460)[v] if kind == "M06" else (8, 11, 14)[v]
    marker = ("缺报", "待补", "N/A")[v] if kind == "M01" and changed else "???"
    order = list(range(6))
    if kind == "M03" and changed:
        order = ([5, 0, 1, 2, 3, 4], [1, 4, 0, 3, 2, 5], [5, 4, 3, 2, 1, 0])[v]
    data, checks, links = [], [], []
    fills = {}
    annual = [0] * 6
    for i in range(count):
        digest = sha256(f"space/{kind}/{variant}/{i}".encode("ascii")).digest()
        project = f"P{digest[:2].hex().upper()}-{i+1:03}"
        # 项目按各自的资金周期波动，便于区分不同增长率口径。
        amounts = [10 * (70 + digest[t] + 19 * t + (90 if t in (1, 4) else 0)) for t in range(6)]
        if i % 2 == 0:
            gap = (i // 2 + v) % 6
            checks.append([project, "six_year_sum", sum(amounts)])
        else:
            gap = 1 + (i // 2 + v) % 5
            rate = (-10, 0, 20, -20, 30)[(i // 2 + v) % 5]
            amounts[gap] = amounts[gap - 1] * (100 + rate) // 100
            checks.append([project, "yoy_percent", rate])
        codes = []
        for t, amount in enumerate(amounts):
            science = i % 3 != 2
            if kind == "M05" and changed and i in (0, 2) and t >= 1 + (i + v) % 5:
                science = not science
            codes.append("Science" if science else "Exploration")
            if science:
                annual[t] += amount
        links.append([project] + codes)
        fills[f"{project}/{YEARS[gap]}"] = amounts[gap]
        mark = "???" if v and i % 3 == 2 else marker
        data.append([project] + [mark if t == gap else amounts[t] for t in order])
    book = {
        "Budget": [["project"] + [YEARS[t] for t in order]] + data,
        "Controls": [["project", "check", "value"]] + checks[::-1],
        "Assignments": [["project"] + YEARS] + links[1:] + links[:1],
        "Growth Analysis": [["metric", "Science"]] + [[y, "???"] for y in YEARS]
        + [["Annual growth (bp)" if kind == "M04" else "Avg Budget (0.1 kUSD)", "???"]],
    }
    return book, fills, annual, marker


def _analysis(annual, kind, changed):
    cells = {f"B{row}": amount for row, amount in enumerate(annual, 2)}
    with localcontext() as context:
        context.prec = 60
        if kind == "M04":
            if changed:
                ratio = Decimal(annual[-1]) / annual[0]
                value = (ratio ** Decimal("0.2") - 1) * 10000
            else:
                growth = [Decimal(b - a) / a for a, b in zip(annual, annual[1:])]
                value = sum(growth) / len(growth) * 10000
        else:
            data = annual[:-1] if kind == "M02" and not changed else annual
            value = Decimal(sum(data) * 10) / len(data)
        cells["B8"] = int(value.to_integral_value(rounding=ROUND_HALF_UP))
    return cells


def make(kind, variant, changed):
    book, fills, annual, marker = _ledger(kind, variant, changed)
    expected = {"budget": fills, "growth": _analysis(annual, kind, changed)}
    negative = deepcopy(expected)
    if kind in ("M02", "M04"):
        negative["growth"] = _analysis(annual, kind, not changed)
        trap = "年均预算选错截止财年" if kind == "M02" else "混用年均同比与复合增长率"
    elif kind == "M05":
        other = _ledger(kind, variant, not changed)[2]
        negative["growth"] = _analysis(other, kind, changed)
        trap = "漏掉领域调动" if changed else "错误地重分配了项目归属"
    elif kind == "M03":
        first = next(iter(fills))
        project, year = first.split("/")
        wrong_year = YEARS[(YEARS.index(year) + 1) % 6]
        negative["budget"][f"{project}/{wrong_year}"] = negative["budget"].pop(first)
        trap = "把第一笔补录归入了相邻财年"
    elif kind == "M06":
        negative["budget"] = dict(list(fills.items())[:100])
        trap = "只回填了首批 100 项"
    else:
        negative["budget"].pop(next(iter(fills)))
        trap = f"漏掉了标记为 {marker} 的一笔预算缺项"
    return dict(prompt=_brief(kind, changed), files={FILE: write_book(book)},
                expected=expected, negative=negative, trap=trap)


def _half_up(number):
    """对正负有理数，精确比较分数部分与半个单位。"""
    whole, rest = divmod(abs(number.numerator), number.denominator)
    answer = whole + int(2 * rest >= number.denominator)
    return -answer if number < 0 else answer


def _compound_bp(first, last):
    """用整数五次幂与半基点阈值比较，不依赖浮点开方。"""
    lo, hi = -10000, 10000
    target = last * 20000 ** 5
    while first * (20000 + 2 * hi + 1) ** 5 <= target:
        hi *= 2
    while lo < hi:
        midpoint = (lo + hi) // 2
        threshold = first * (20000 + 2 * midpoint + 1) ** 5
        if target < threshold or (target == threshold and midpoint < 0):
            hi = midpoint
        else:
            lo = midpoint + 1
    return lo


def reference(files, kind, variant, changed):
    """独立读入工作簿复核。逐项目反求缺项，再按财年从归属表汇总。"""
    book = read_book(files[FILE])
    labels = [label for label, _ in book["Growth Analysis"][1:7]]
    if labels != [f"FY{year}" for year in range(2019, 2025)]:
        raise ValueError("财年标签有误")
    budgets = {}
    missing = {}
    for project, *entries in book["Budget"][1:]:
        values = dict(zip(book["Budget"][0][1:], entries))
        if set(values) != set(labels) or project in budgets:
            raise ValueError("项目编号或财年表头错误")
        (year,) = [key for key in values if type(values[key]) is str]
        if values[year] not in {"???", "缺报", "待补", "N/A"}:
            raise ValueError("未知缺项标记")
        budgets[project] = values
        missing[project] = year

    filled = {}
    for project, mode, value in book["Controls"][1:]:
        row = budgets[project]
        year = missing.pop(project)
        if mode == "six_year_sum":
            amount = value - sum(val for k, val in row.items() if k != year)
        elif mode == "yoy_percent" and year != labels[0]:
            previous = row[labels[labels.index(year) - 1]]
            amount = previous + Fraction(previous * value, 100)
        else:
            raise ValueError("缺项不可解")
        if amount != int(amount) or amount <= 0:
            raise ValueError("预算不是正整数")
        row[year] = filled[f"{project}/{year}"] = int(amount)
    if missing:
        raise ValueError("核对记录不足")

    assignments = book["Assignments"]
    ids = [r[0] for r in assignments[1:]]
    if sorted(ids) != sorted(budgets):
        raise ValueError("归属记录与项目不对应")
    totals = []
    for year in labels:
        pos = assignments[0].index(year)
        totals.append(sum(budgets[r[0]][year] for r in assignments[1:] if r[pos] == "Science"))
    if kind == "M04" and changed:
        metric = _compound_bp(totals[0], totals[-1])
    elif kind == "M04":
        factors = [Fraction(totals[i], totals[i-1]) for i in range(1, len(totals))]
        metric = _half_up(10000 * (sum(factors) / len(factors) - 1))
    else:
        cutoff = "FY2023" if kind == "M02" and not changed else "FY2024"
        selected = [val for year, val in zip(labels, totals) if year <= cutoff]
        metric = _half_up(Fraction(sum(selected) * 10, len(selected)))
    analysis = dict(zip(("B2", "B3", "B4", "B5", "B6", "B7", "B8"), totals + [metric]))
    return {"budget": filled, "growth": analysis}
