"""Offline synthetic lake trend and factory inspection scenarios."""
import csv
import io
import statistics
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from itertools import combinations
from random import Random


def _csv(columns, rows, seed):
    data = io.StringIO()
    out = csv.writer(data, lineterminator="\n")
    out.writerow(columns.split())
    shuffled = list(rows)
    Random(seed).shuffle(shuffled)
    out.writerows(shuffled)
    return data.getvalue().encode()


def _read(files, name):
    return csv.DictReader(io.StringIO(files[name].decode()))


def _text(paragraphs, key, kind, variant, changed):
    old, new = {"A": (1, 4), "B": (0, 2), "C": (4, 0)}[variant]
    paragraphs.insert(new if changed and kind == "M03" else old, key)
    return "\n\n".join(paragraphs) + "\n"


def _lake(kind, variant, changed):
    m, b = int(kind[-1]), "ABC".index(variant)
    seed = m * 100 + b * 23
    use_c = changed and m == 1
    sen = changed and m == 4
    years = [[0, 1, 2, 3], [0, 2, 3, 4, 6, 7, 9, 11, 12, 14],
             [0, 1, 3, 4, 5, 6, 8, 9, 11, 14, 15, 18]][b]
    first = 2023 - years[-1] - m
    cutoff = first + years[-2 if changed and m == 2 else -1]
    station_map, measurements, answer = [], [], {}
    for i in range((210 + 37 * b) if m == 6 else (1, 2, 4)[b]):
        lake = f"L{seed + i:04}"
        primary = (i + b + m) % 2
        if changed and m == 5 and i % 2 == 0:
            primary = 1 - primary
        station_map.append((lake, "NS"[primary]))
        for j, site in enumerate("NS"):
            baseline = 13300 + 5 * m + i
            rate = (1 if j else -1) * (20 + 5 * m + 4 * b + i % 5)
            data = []
            for k, x in enumerate(years + [years[-1] - 1 if b else -1]):
                # One additional provisional year would substantially bias the slope.
                approved = k < len(years)
                anomaly = 0
                if not approved:
                    anomaly = 950
                elif k == len(years) - 1:
                    anomaly = 120 * (1 + b) * (-1 if (i + j) % 2 else 1)
                elif b:
                    anomaly = (k * 7 + seed + j + i) % 15 - 7
                value = baseline + rate * x + anomaly
                recorded = f"{value // 1000}.{value % 1000:03}" if use_c else value
                measurements.append((lake, site, first + x, "final" if approved else "draft", recorded))
                if j == primary and approved and first + x <= cutoff:
                    data.append((x, value))
            if j == primary:
                # OLS via pairwise slope weights. Use exact rational arithmetic.
                gaps = [(v - u, z - y) for (u, y), (v, z) in combinations(data, 2)]
                if sen:
                    slope = statistics.median([Fraction(y, x) for x, y in gaps])
                else:
                    slope = Fraction(sum(x * y for x, y in gaps), sum(x * x for x, y in gaps))
                answer[lake] = (1 if slope >= 0 else -1) * int(abs(slope) + Fraction(1, 2))
    files = {
        "sites.csv": _csv("lake site", station_map, seed),
        "years.csv": _csv("lake site year status " + ("C" if use_c else "mC"), measurements, seed + 1),
    }
    method = ("用 Sen 斜率。对所有不同年份的无序对各算一次温差除以年差，取斜率中位数，偶数项取中间两值的平均。"
              if sen else "用带截距的一元普通最小二乘回归，以公历年份预测年均温，求拟合直线的斜率。")
    prompt = _text([
        "湖区年报复核表层水温的变化速率。inputs/years.csv 记录不同测站的年均温，列名 mC 表示毫摄氏度，C 表示摄氏度。",
        f"每个湖 lake 只采用 inputs/sites.csv 为该湖指定的 site，取截至 {cutoff} 年（含）有记录的年份，使用实际年份间隔，缺年不补。",
        method + "只求描述性斜率，不判断趋势显著性。",
        "提交 result.json 对象。键为湖编号，值为整数毫摄氏度/年。仅对最终结果舍入到最近整数，恰逢半数时向远离零方向舍入。"
    ], "仅纳入 status=final 的记录。", kind, variant, changed)
    wrong = dict(answer)
    wrong[lake] = -answer[lake] if answer[lake] else 1
    return dict(prompt=prompt, files=files, expected=answer, negative=wrong,
                trap="年际温差的方向弄反，斜率符号错误。",
                delta=["年均温从毫摄氏度整数改为摄氏度小数。",
                       f"统计截止年从 {first + years[-1]} 调整到 {first + years[-2]}。",
                       "仅移动终审记录的筛选句。", "最小二乘回归改为 Sen 斜率。",
                       "更新部分湖泊的代表测站映射。", "批量湖区年报缩短交付时限。"][m-1],
                basis="上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。")


def _lake_check(files, kind, changed):
    rows = list(_read(files, "years.csv"))
    approved = [r for r in rows if r["status"] == "final"]
    dates = sorted({int(r["year"]) for r in approved})
    limit = dates[-2] if kind == "M02" and changed else dates[-1]
    result = {}
    for site in _read(files, "sites.csv"):
        match = [r for r in approved if r["lake"] == site["lake"] and r["site"] == site["site"]
                 and int(r["year"]) <= limit]
        x = [int(r["year"]) for r in match]
        y = [int(r["mC"]) if "mC" in r else int(1000 * Decimal(r["C"])) for r in match]
        n = len(x)
        if kind == "M04" and changed:
            slopes = sorted(Decimal(y[i]-y[j]) / (x[i]-x[j]) for i in range(n) for j in range(i))
            value = (slopes[(len(slopes)-1)//2] + slopes[len(slopes)//2])/2
        else:
            xy = sum(a * b for a, b in zip(x, y))
            xx = sum(a * a for a in x)
            value = Decimal(n * xy - sum(x) * sum(y)) / (n * xx - sum(x) ** 2)
        result[site["lake"]] = int(value.to_integral_value(rounding=ROUND_HALF_UP))
    return result


def _defects(kind, variant, changed):
    m, b = int(kind[-1]), "ABC".index(variant)
    seed = 100 * m + b * 21
    sep = "；" if m == 1 and changed else ";"
    strict = not (m == 4 and changed)
    line_only = m == 2 and changed
    tokens = [
        ("F", "暗屏", "01"), ("F", "LCD暗屏", "02"), ("F", "无声", "03"),
        ("Q", "暗屏", "10"), ("Q", "裂痕", "11"), ("Q", "外壳裂痕", "12"),
    ]
    products = ["A", "B"] if b != 2 else ["B", "C", "D"]
    book = []
    for product in products:
        for station, token, tail in tokens:
            book.append((product, station, token, product + tail))
    log, mapping, result = [], [], {}
    examples = [
        ("F", "line", "暗屏;复测LCD暗屏"),
        ("Q", "return", "裂痕;无声"),
        ("F", "demo", "无声"),
        ("Q", "line", "外壳裂痕;暗屏;裂痕"),
        ("F", "return", "LCD暗屏;无声;暗屏"),
        ("F", "line", "裂痕;未知;LCD暗屏"),
        ("Q", "demo", "暗屏;外壳裂痕"),
        ("Q", "line", "轻微外壳裂痕;暗屏;暗屏"),
        ("F", "return", "无声;偶发无声;LCD暗屏"),
    ]
    for i in range(1800 + 400 * b if m == 6 else (3, 6, 9)[b]):
        station, source, text = examples[i % len(examples)]
        rid = f"D{seed:03}-{i:04}"
        lot = f"T{seed}-{i % len(products)}"
        target = (i + m + b) % len(products)
        if m == 5 and changed and i % len(products) == 0:
            target = (target + 1) % len(products)
        product = products[target]
        if i < len(products):
            mapping.append((lot, product))
        log.append((rid, lot, station, source, text.replace(";", sep)))
        if source == "demo" or (line_only and source != "line"):
            continue
        codes = []
        for fragment in text.split(";"):
            matches = [(len(tok), tail) for scope, tok, tail in tokens
                       if station == scope and (tok == fragment if strict else tok in fragment)]
            codes.append(product + max(matches)[1] if matches else "UNKNOWN")
        result[rid] = codes
    files = {
        "logs.csv": _csv("id lot station source reason", log, seed),
        "products.csv": _csv("lot product", mapping, seed + 1),
        "book.csv": _csv("product station keyword code", book, seed + 2),
    }
    scope = "在此外只处理 source=line 的产线单。" if line_only else "产线单 line 与返修单 return 均在范围内。"
    method = ("仅当整个片段与 keyword 完全相等时匹配。" if strict else
              "片段包含 keyword 即可匹配。多项匹配优先取字符数最多的关键词，仍并列取 code 字典序最小者。")
    # The key sentence alone excludes demonstration rows in the broad scope.
    if not line_only:
        scope = "除明确排除的来源外，所有记录均需处理。"
    prompt = _text([
        "工厂测试中心正在整理设备检测的缺陷日志。inputs/logs.csv 每行一条检测单，按 lot 在 inputs/products.csv 找到产品 product。" + scope,
        "把 reason 按半角或全角分号拆成缺陷片段。只在 inputs/book.csv 同产品、同工位 station 的行里找关键词。",
        method + "区分大小写。没有匹配的片段记为 UNKNOWN。",
        "提交 result.json 对象。每个入选检测单 id 对应一个字符串数组，按原片段顺序依次填入 code 或 UNKNOWN，保留重复项。"
    ], "排除 source=demo 的演练单。", kind, variant, changed)
    wrong = dict(result)
    key = next(iter(wrong))
    wrong[key] = ["UNKNOWN"] * len(result[key])
    return dict(prompt=prompt, files=files, expected=result, negative=wrong,
                trap="将明确命中的工位缺陷也标记为 UNKNOWN。",
                delta=["导出日志改用全角分号。", "仅汇总产线来源，剔除返修单。",
                       "只移动排除演练单的句子。", "整段精确匹配改为最长关键词匹配。",
                       "修订部分批号与产品的对应关系。", "缩短整批缺陷归码的交付时限。"][m - 1],
                basis="原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。")


def _defects_check(files, kind, changed):
    lookup = {r["lot"]: r["product"] for r in _read(files, "products.csv")}
    entries = sorted(_read(files, "book.csv"), key=lambda r: (-len(r["keyword"]), r["code"]))
    table = {}
    for r in entries:
        table.setdefault((r["product"], r["station"]), []).append((r["keyword"], r["code"]))
    result = {}
    for row in _read(files, "logs.csv"):
        if row["source"] == "demo" or (kind == "M02" and changed and row["source"] != "line"):
            continue
        choices = table[lookup[row["lot"]], row["station"]]
        values = []
        for part in row["reason"].replace("；", ";").split(";"):
            if kind == "M04" and changed:
                values.append(next((code for key, code in choices if key in part), "UNKNOWN"))
            else:
                values.append(dict(choices).get(part, "UNKNOWN"))
        result[row["id"]] = values
    return result


def make(fam, kind, variant, changed):
    return {"lake": _lake, "defects": _defects}[fam](kind, variant, changed)


def reference(fam, files, kind, variant, changed):
    return {"lake": _lake_check, "defects": _defects_check}[fam](files, kind, changed)
