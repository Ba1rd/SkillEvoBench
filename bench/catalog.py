"""销售报表对照样本。标准答案源于合成销售记录，复算仅从导出的 CSV 读取。"""

import csv
import sqlite3
from datetime import date, timedelta
from io import StringIO

TITLE = "北区销售明细的筛选与排序"
SCENARIO = (
    "销售运营收到 sales.csv，需要统计全表记录数，筛出北区销售，"
    "按销售件数从高到低交付可追溯的明细。"
)
MOVE = "只纳入 region 为 North 的销售记录。"
SPECS = {
    "M01": dict(
        before="销量字段使用连续的十进制数字。",
        after="四位及以上的销量增加千位分隔符，CSV 用双引号包裹含逗号的字段。",
        invariants=["逐行实际销量", "销售区域与行序", "明细顺序和答案"],
        skill_basis="filter.sh 按列筛选，select.sh 按列投影。需在合法 CSV 引号内辨认不同含义的逗号。",
    ),
    "M02": dict(
        before="列出全部北区销售记录。",
        after="北区记录另须满足本批最低销量，包含恰好达标的行。",
        invariants=["输入字节", "全表记录数统计口径", "排序及输出字段"],
        skill_basis="filter.sh 示例对单列做精确匹配，新增销量条件涉及另一列的数值边界。",
    ),
    "M03": dict(
        before="region 位于销售表末列。",
        after="将 region 连同该列的值整体移至另一列位。",
        invariants=["按列名还原的每条记录", "任务文字", "结果与顺序"],
        skill_basis="analyze.sh 展示列名及编号，filter.sh、select.sh 和 sort.sh 的参数使用列号。",
    ),
    "M04": dict(
        before="同销量并列，随后名次按已排入的记录数跳号。",
        after="同销量并列，随后名次按不同销量的个数连续编号。",
        invariants=["输入字节", "入选范围", "明细排列与字段"],
        skill_basis="sort.sh 数值降序产生销售序列，名次是对该序列的业务标注。",
    ),
    "M05": dict(
        before="每个销售区域只归入一个报表组，各组各含一个区域。",
        after="同一销售区域可纳入多个报表组，北区报表组也可覆盖多个区域。",
        invariants=["sales.csv 全部记录", "按报表组 North 纳入销售行", "每行至多入选一次"],
        skill_basis="filter.sh 只能直接匹配单个列值。销售区域与报表组的对应关系由额外的分组表给出。",
    ),
    "M06": dict(
        before="按常规交付预算提交整批北区销售明细。",
        after="相同输入与明细要求下收紧交付预算。",
        invariants=["输入字节", "入选与排序口径", "完整明细及标准结果"],
        skill_basis="analyze.sh、filter.sh、select.sh 和 sort.sh 分别承担统计、筛选、投影及排序。",
    ),
}

_MINIMUM = {"A": 100, "B": 250, "C": 80}
_REGIONS = ("North", "South", "East", "West")
_PRODUCTS = (("Atlas", "12.80"), ("Birch", "9.95"), ("Cedar", "30.00"),
             ("Delta", "14.90"), ("Elm", "18.70"), ("Flint", "24.50"))


def _request(kind, variant, changed):
    selection = MOVE
    if kind == "M02" and changed:
        selection += f"其中只保留 quantity 至少为 {_MINIMUM[variant]} 的记录。"
    elif kind == "M05":
        selection = (
            "分组表 groups.csv 每行表示 region 属于 report_group。"
            "只纳入所属报表组包含 North 的销售记录，每条销售记录最多列一次。"
        )
    output = (
        "交付一个对象，仅含 total_rows 和 sales。total_rows 是 sales.csv 的全部数据行数，"
        "不计表头。sales 是入选明细数组，每项须含 row（原表数据行号，首条为 1）、"
        "product（商品名字符串）和 quantity（整数件数）。"
    )
    if kind == "M04":
        output += "每项还须含整数 rank。最高销量为第 1 名，相同销量同名次。"
        if changed:
            output += "遇到下一个较低的销量，名次只增加 1。"
        else:
            output += "每条的名次等于销量严格高于它的入选记录数加 1。"
    return "\n\n".join([
        "请核对北区销售明细。sales.csv 的 date、product、quantity、price、region "
        "分别表示日期、商品、销量、单价和销售区域。文件为带表头的 UTF-8 CSV，"
        "销量是整数，若含逗号则逗号表示千位分隔符。",
        selection,
        "将入选记录按销量从高到低排列，销量相同时保留原文件先后次序。每笔销售单列。",
        output + "只保留上述字段。",
    ])


def _facts(kind, variant):
    batch = "ABC".index(variant)
    offset = 3 * (int(kind[-1]) - 1) + batch
    first = date(2024, 1, 1) + timedelta(days=31 * offset)
    if kind == "M06":
        size = (6800, 8800, 11300)[batch]
        for i in range(size):
            name, price = _PRODUCTS[(i * 7 + i // 13 + batch) % len(_PRODUCTS)]
            when = first + timedelta(days=i * 28 // size)
            region = "North" if (i * 7 + batch) % 11 == 0 else _REGIONS[1 + i % 3]
            yield when.isoformat(), name, (i * 137 + offset) % 359 + 1, price, region
        return

    q = _MINIMUM[variant]
    amounts = [q, 22, 9, q + 10, q - 1, q + 10, 900, q + 1, q, 200, 4, q + 20]
    zones = ["North", "West", "North", "North", "North", "North",
             "South", "East", "North", "West", "East", "North"]
    if kind == "M01":
        amounts[0] = (1000, 2904, 4098)[batch]
        amounts[6] = 7200 + q
        amounts[8] = (1349, 12417, 1000001)[batch]
    if kind == "M04" and batch:
        amounts[11] = q + 10
        if batch == 2:
            amounts[4] = q
    for i in range(len(amounts)):
        j = (i * 5 + offset) % len(amounts)
        name, price = _PRODUCTS[(i + offset) % len(_PRODUCTS)]
        yield (first + timedelta(days=i // 3)).isoformat(), name, amounts[j], price, zones[j]


def _encode(header, rows):
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def make(kind, variant, changed):
    facts = list(_facts(kind, variant))
    columns = ["date", "product", "quantity", "price", "region"]
    if kind == "M03" and changed:
        columns.insert("ABC".index(variant), columns.pop())

    def sales_rows():
        for day, product, qty, price, zone in facts:
            record = dict(date=day, product=product, price=price, region=zone,
                          quantity=f"{qty:,}" if kind == "M01" and changed else qty)
            yield [record[col] for col in columns]

    files = {"sales.csv": _encode(columns, sales_rows())}
    north = {"North"}
    if kind == "M05":
        pairs = [(region, region) for region in _REGIONS]
        if changed:
            other = _REGIONS[1 + "ABC".index(variant)]
            north.add(other)
            pairs += [(other, "North"), ("North", other)]
        files["groups.csv"] = _encode(["region", "report_group"], pairs)

    picked = [
        dict(row=n, product=name, quantity=qty)
        for n, (_, name, qty, _, region) in enumerate(facts, start=1)
        if region in north and not (kind == "M02" and changed and qty < _MINIMUM[variant])
    ]
    picked.sort(key=lambda item: -item["quantity"])
    if kind == "M04":
        last, rank = None, 0
        for index, item in enumerate(picked, start=1):
            if item["quantity"] != last:
                rank = rank + 1 if changed else index
                last = item["quantity"]
            item["rank"] = rank

    expected = {"total_rows": len(facts), "sales": picked}
    wrong = [dict(item) for item in picked]
    if kind == "M01" and changed:
        wrong = [item for item in wrong if item["quantity"] < 1000]
        trap = "把数字内部的千位分隔符当作列边界，漏掉含分组符的北区销售。"
    elif kind == "M02" and changed:
        wrong = [item for item in wrong if item["quantity"] > _MINIMUM[variant]]
        trap = "遗漏恰好达到最低销量的销售。"
    elif kind == "M03" and changed:
        wrong = []
        trap = "固定读取第 5 列判断区域，未识别移位后的区域字段。"
    elif kind == "M04":
        levels = sorted({item["quantity"] for item in picked}, reverse=True)
        for item in wrong:
            qty = item["quantity"]
            item["rank"] = (1 + sum(other["quantity"] > qty for other in picked)
                            if changed else 1 + levels.index(qty))
        trap = "混淆跳号排名与连续排名。"
    elif kind == "M05" and changed:
        wrong = [item for item in wrong if facts[item["row"] - 1][4] == "North"]
        trap = "按区域名称直接匹配，遗漏另一个也属于北区报表组的销售区域。"
    elif kind == "M06":
        wrong = wrong[:100]
        trap = "只交付前一百笔销售。"
    else:
        wrong.sort(key=lambda item: str(item["quantity"]), reverse=True)
        trap = "按销量的十进制字符串降序排列，未按件数大小排序。"
    return dict(prompt=_request(kind, variant, changed), files=files, expected=expected,
                negative={"total_rows": len(facts), "sales": wrong}, trap=trap)


def reference(files, kind, variant, changed):
    """用 CSV 表头取数，在内存数据库中按集合关系和窗口排名复算。"""
    def read(filename):
        return csv.DictReader(StringIO(files[filename].decode("utf-8"), newline=""))

    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE sales (line INTEGER PRIMARY KEY, product, qty INTEGER, region)")
        db.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", (
            (line, row["product"], int(row["quantity"].replace(",", "")), row["region"])
            for line, row in enumerate(read("sales.csv"), start=1)
        ))
        db.execute("CREATE TABLE regions (zone, grp)")
        if kind == "M05":
            db.executemany("INSERT INTO regions VALUES (?, ?)", (
                (row["region"], row["report_group"]) for row in read("groups.csv")
            ))
        else:
            db.execute("INSERT INTO regions VALUES ('North', 'North')")
        limit = _MINIMUM[variant] if kind == "M02" and changed else 0
        rows = db.execute("""
            SELECT line, product, qty,
                   RANK() OVER (ORDER BY qty DESC),
                   DENSE_RANK() OVER (ORDER BY qty DESC)
              FROM sales
             WHERE qty >= ? AND region IN (SELECT zone FROM regions WHERE grp='North')
             ORDER BY qty DESC, line ASC
        """, (limit,))
        result = []
        for line, product, qty, competition, dense in rows:
            item = {"row": line, "product": product, "quantity": qty}
            if kind == "M04":
                item["rank"] = dense if changed else competition
            result.append(item)
        count, = db.execute("SELECT COUNT(*) FROM sales").fetchone()
        return {"total_rows": count, "sales": result}
    finally:
        db.close()
