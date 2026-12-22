"""财务交付物。生成时按业务事实算，复核时只读输入并用 SQL 和独立恒等式计算。"""

import csv
import sqlite3
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from io import StringIO


def _csv(head, rows):
    fp = StringIO(newline="")
    w = csv.writer(fp, lineterminator="\n")
    w.writerow(head.split())
    w.writerows(rows)
    return fp.getvalue().encode("utf-8")


def _read(blob):
    return csv.DictReader(StringIO(blob.decode("utf-8"), newline=""))


def _prompt(parts, focus, move, batch):
    parts.insert((len(parts), 2, 3)[batch] if move else 1, focus)
    return "\n\n".join(parts)


def _recon(kind, batch, changed):
    idx = int(kind[-1]) * 3 + batch
    close = date(2025 + idx // 12, idx % 12 + 1, 28)
    days = (31, 61, 90)[batch]
    cutoff = days if kind == "M02" and changed else 0
    gross = kind == "M04" and changed
    merged = kind == "M05" and changed
    fmt = kind == "M01" and changed
    delta = {
        "M01": "流水的带符号整数分改为元，负数用括号表示。",
        "M02": f"全部未平项改为只跟进账龄至少 {days} 天的未平项。",
        "M03": "仅移动排除待入账记录的说明。",
        "M04": "敞口从净差额的绝对值改为逐组绝对差额之和。",
        "M05": "更新结算映射，将原来分列的收款流水合并到一个结算组。",
        "M06": "整批账务核对的交付时限缩短。",
    }[kind]
    exposure = "各入选组差额的绝对值之和" if gross else "全部入选组差额之和的绝对值"
    prompt = _prompt([
        f"请生成截至 {close} 的银行对账跟进表，核对企业总账 GL 与银行流水 BANK 两侧的未平项。",
        "inputs/entries.csv 的 id 是唯一流水号，side 表示来源，day 是记账日，amount 为有符号金额，"
        "入账为正、支出为负。unit=fen 表示整数分，unit=yuan 表示元，逗号是千位符，括号表示负数。",
        "按 inputs/settlement.csv 的 id→group 匹配结算组。分组后计算每组 GL 合计减 BANK 合计，"
        "一侧无记录时该侧按零算。差额非零才是未平项。账龄是截止日与组内最早有效记账日之差，按自然日计算。",
        f"只统计账龄至少 {cutoff} 天的未平项。敞口定义为{exposure}。",
        "提交 result.json 对象，仅包含 groups（入选组数）、net（入选组有符号差额之和）、"
        "exposure（敞口）和 oldest（入选组最大账龄，无入选组填 0）。全部字段均为整数，金额单位为分。",
    ], "仅使用 state=posted 的流水，排除 pending 记录。", kind == "M03" and changed, batch)

    rows, links = [], []
    sums, age = defaultdict(int), defaultdict(int)
    size = (800, 1100, 1400)[batch] if kind == "M06" else batch + 1
    for n in range(size):
        x = 100009 + idx * 137 + n * 23
        y = 301 + (idx * 19 + n) % 97
        # 两笔合并收款、未达支票、手续费、跨日结算及一笔待入账冲账。
        entries = [
            ("GL", 0, x, days + 7), ("BANK", 0, x - y, days + 3),
            ("BANK", 0 if merged else 1, y, days + 2),
            ("GL", 2, -x, days), ("BANK", 3, -y, days - 1),
            ("GL", 4, x + y, days + 9), ("BANK", 4, x, 1),
            ("BANK", 2, -x, days + 12), ("BANK", 5, x, 0), ("GL", 5, x, 1),
        ]
        if batch == 2:
            entries.extend([("GL", 6, -15, days + 17), ("GL", 6, -15, 1), ("BANK", 6, -31, 0)])
        for i, (side, g, cents, elapsed) in enumerate(entries):
            ref = f"E{idx}-{n:04d}-{i:02d}"
            group = f"R{idx}-{n:04d}-{g}"
            state = "pending" if i == 7 else "posted"
            amount, unit = cents, "fen"
            if fmt and not (batch and i % (batch + 2) == 0):
                unit = "yuan"
                major, minor = divmod(abs(cents), 100)
                amount = f"{major:,}.{minor:02d}"
                if cents < 0:
                    amount = f"({amount})"
            rows.append((ref, side, close - timedelta(days=elapsed), amount, unit, state))
            links.append((ref, group))
            if state == "posted":
                sums[group] += cents if side == "GL" else -cents
                age[group] = max(elapsed, age[group])
    files = {"entries.csv": _csv("id side day amount unit state", rows),
             "settlement.csv": _csv("id group", reversed(links))}

    def stats(min_days, use_gross):
        selected = [k for k, x in sums.items() if x and age[k] >= min_days]
        net = sum(sums[k] for k in selected)
        return dict(groups=len(selected), net=net,
                    exposure=sum(abs(sums[k]) for k in selected) if use_gross else abs(net),
                    oldest=max((age[k] for k in selected), default=0))

    gold = stats(cutoff, gross)
    if cutoff:
        bad = stats(cutoff + 1, gross)
        trap = "账龄边界错误，排除了恰好达标的组。"
    else:
        bad = stats(cutoff, not gross)
        trap = "混淆净差绝对值和各组绝对差之和。"
    return dict(prompt=prompt, files=files, expected=gold, negative=bad, trap=trap, delta=delta,
                basis="reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items "
                      "涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。")


def _check_recon(db, files, kind, batch, changed):
    def rows():
        for row in _read(files["entries.csv"]):
            value = row["amount"].replace(",", "").replace("(", "-").replace(")", "")
            cents = Decimal(value) * {"yuan": 100, "fen": 1}[row["unit"]]
            assert cents == int(cents)
            yield row["id"], row["side"], row["day"], int(cents), row["state"]

    db.execute("CREATE TABLE flow(id TEXT PRIMARY KEY, side, day, cents INTEGER, state)")
    db.execute("CREATE TABLE mapping(id TEXT PRIMARY KEY, group_id)")
    db.executemany("INSERT INTO flow VALUES(?,?,?,?,?)", rows())
    db.executemany("INSERT INTO mapping VALUES(?,?)",
                   ((r["id"], r["group"]) for r in _read(files["settlement.csv"])))
    assert not db.execute("SELECT id FROM flow EXCEPT SELECT id FROM mapping").fetchone()
    # 独立按日历推算每批的截止日。
    month = 3 * int(kind[1:]) + batch
    close = f"{2025 + month // 12}-{1 + month % 12:02d}-28"
    horizon = [31, 61, 90][batch] if changed and kind == "M02" else 0
    count, net, total, oldest = db.execute("""
        WITH totals AS (
            SELECT group_id,
                   SUM(IIF(side='GL',cents,0))-SUM(IIF(side='BANK',cents,0)) AS diff,
                   CAST(julianday(?) - julianday(MIN(day)) AS INTEGER) AS age
            FROM flow JOIN mapping USING(id) WHERE state='posted'
            GROUP BY group_id
        )
        SELECT COUNT(*), SUM(diff), SUM(ABS(diff)), MAX(age)
        FROM totals WHERE diff<>0 AND age>=?
        """, (close, horizon)).fetchone()
    return dict(groups=count, net=net or 0, oldest=oldest or 0,
                exposure=(total or 0) if changed and kind == "M04" else abs(net or 0))


def _variance(kind, batch, changed):
    idx = int(kind[-1]) * 3 + batch
    limit = (1000, 2400, 650)[batch]
    bottom = limit if changed and kind == "M02" else 0
    price_first = changed and kind == "M04"
    remap = changed and kind == "M05"
    delta = {
        "M01": "部分或全部销量整数增加千位分隔符。",
        "M02": f"从全部外销明细改为只计单行收入差异绝对值至少 {limit} 分的外销明细。",
        "M03": "只改变外销范围这句要求的位置。",
        "M04": "收入差异分解从先量后价改为先价后量。",
        "M05": "部分产品第二个月改归另一事业部，按对应月份汇总。",
        "M06": "全部事业部差异表的交付时限收紧。",
    }[kind]
    method = ("先价后量，价格贡献以预算销量为权重，数量贡献以实际单价为权重。" if price_first else
              "先量后价，数量贡献以预算单价为权重，价格贡献以实际销量为权重。")
    prompt = _prompt([
        "为财务部汇总各事业部的收入预算执行差异。",
        "inputs/budget.csv 每行含产品 sku、月份 month、交易性质 channel 和预算单价 p0、销量 q0、实际单价 p1、销量 q1。"
        "单价为整数分，销量是件数，数字中的逗号为千位分隔符。按行计算实际收入减预算收入，即 p1×q1−p0×q0。",
        f"仅保留单行收入差异绝对值不低于 {bottom} 分的记录。用实际减预算的单价变化和销量变化分别乘相应权重，"
        f"逐行拆成价格贡献与数量贡献。采用{method}",
        "从 inputs/owners.csv 按 sku 和 month 一起匹配唯一的事业部 unit。按事业部跨月合计入选明细。",
        "提交 result.json，仅含 units 数组，按 unit 字符串升序，每个有入选行的事业部一项。"
        "每项仅含 unit（字符串）、rows（入选行数）、price（价格贡献）、volume（数量贡献）、"
        "delta（收入差异）。行数及金额均为整数，金额为有符号的分。",
    ], "仅统计 channel=external 的对外销售，排除内部交易。", kind == "M03" and changed, batch)
    rows, links, facts = [], [], []
    size = (750, 950, 1200)[batch] if kind == "M06" else batch + 1
    for n in range(size):
        for t in (0, 1):
            month = f"{2024 + idx // 6}-{2 * (idx % 6) + t + 1:02d}"
            q = 1020 + 2 * idx + n + t
            p = 115 + 7 * idx + n + t
            pairs = [(p, q, p + 2, q + 2), (p, q, p - 3, q - 7),
                     (limit, 5, limit, 4), (limit - 1, 2, limit - 1, 3),
                     (p, 4, p + 80, 10)]
            if batch:
                pairs.append((p, 19, p + 1, 0))
            if batch == 2:
                pairs.append((p, 0, p + 1, 15))
            for i, (p0, q0, p1, q1) in enumerate(pairs):
                sku = f"S{idx}-{n:04d}-{i}"
                channel = "internal" if i == 4 else "external"
                owner = "B" if i % 2 or (remap and t and i == 0) else "A"
                links.append((sku, month, owner))
                facts.append((channel, owner, p0, q0, p1, q1))
                if changed and kind == "M01" and (not batch or i + t != batch):
                    q0, q1 = f"{q0:,}", f"{q1:,}"
                rows.append((sku, month, channel, p0, q0, p1, q1))

    def bridge(swap, floor):
        groups = {}
        for channel, owner, p0, q0, p1, q1 in facts:
            diff = p1 * q1 - p0 * q0
            if channel == "internal" or abs(diff) < floor:
                continue
            row = groups.setdefault(owner, dict(unit=owner, rows=0, price=0, volume=0, delta=0))
            row["rows"] += 1
            row["price"] += (p1 - p0) * (q0 if swap else q1)
            row["volume"] += (q1 - q0) * (p1 if swap else p0)
            row["delta"] += diff
            assert row["price"] + row["volume"] == row["delta"]
        return dict(units=[groups[k] for k in sorted(groups)])

    files = {"budget.csv": _csv("sku month channel p0 q0 p1 q1", rows),
             "owners.csv": _csv("sku month unit", reversed(links))}
    if bottom:
        bad, trap = bridge(price_first, bottom + 1), "漏算绝对值恰等于门槛的负差异。"
    else:
        bad, trap = bridge(not price_first, bottom), "用错分解顺序，总差额相同但两项贡献不符。"
    return dict(prompt=prompt, files=files, expected=bridge(price_first, bottom),
                negative=bad, trap=trap, delta=delta,
                basis="variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，"
                      "Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。")


def _check_variance(db, files, kind, batch, changed):
    db.execute("CREATE TABLE amounts(sku, month, channel, p0, q0, p1, q1)")
    db.execute("CREATE TABLE owners(sku, month, unit, PRIMARY KEY(sku, month))")
    db.executemany("INSERT INTO amounts VALUES(?,?,?,?,?,?,?)", (
        (r["sku"], r["month"], r["channel"], *(int(r[k].replace(",", "")) for k in ("p0","q0","p1","q1")))
        for r in _read(files["budget.csv"])))
    db.executemany("INSERT INTO owners VALUES(?,?,?)",
                   ((r["sku"], r["month"], r["unit"]) for r in _read(files["owners.csv"])))
    assert not db.execute("SELECT sku, month FROM amounts EXCEPT SELECT sku, month FROM owners").fetchone()
    limit = [1000, 2400, 650][batch] if changed and kind == "M02" else 0
    units = []
    # 独立求各事业部的实际收入、预算收入和两套交叉假设收入，再取差额。
    for unit, count, actual, budget, qa, pa in db.execute("""
        SELECT unit, COUNT(*), SUM(q1*p1), SUM(q0*p0), SUM(q1*p0), SUM(q0*p1)
        FROM amounts JOIN owners USING (sku, month)
        WHERE channel='external' AND ABS(q0*p0-q1*p1)>=?
        GROUP BY unit ORDER BY unit
        """, (limit,)):
        if kind == "M04" and changed:
            price, volume = pa - budget, actual - pa
        else:
            price, volume = actual - qa, qa - budget
        units.append(dict(unit=unit, rows=count, delta=actual-budget, price=price, volume=volume))
    return dict(units=units)


def make(fam, kind, variant, changed):
    return {"recon": _recon, "variance": _variance}[fam](kind, "ABC".index(variant), changed)


def reference(fam, files, kind, variant, changed):
    db = sqlite3.connect(":memory:")
    try:
        checker = {"recon": _check_recon, "variance": _check_variance}[fam]
        return checker(db, files, kind, "ABC".index(variant), changed)
    finally:
        db.close()
