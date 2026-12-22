"""两组短答式任务，生成依据为合成业务事实，复核依据为提交给答题者的 CSV。"""
import csv
import sqlite3
from fractions import Fraction
from io import StringIO


def _csv(header, rows):
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header.split())
    writer.writerows(rows)
    return stream.getvalue().encode("utf8")


def _brief(parts, focus, move):
    parts.insert(len(parts) if move else 1, focus)
    return "\n\n".join(parts)


def _prepaid(kind, batch, changed):
    change = kind if changed else ""
    delta = {
        "M01": "预付金额从元改列为分。",
        "M02": "费用汇总从全部合同类型收窄到维护合同。",
        "M03": "把只计生效合同的要求移至末段。",
        "M04": "按受益月数均摊改为按当月实际使用份额摊销。",
        "M05": "合同的费用承担部门改派，仍只生成北部的分录。",
        "M06": "同一批月末分录收紧交付时限。",
    }[kind]
    by_use = change == "M04"
    policy = "按用量摊销，每份合同用总额乘当月用量占比 share_pct（百分数）。" if by_use else (
        "按月均摊，每份合同用总额除以受益月数 months。")
    scope = "只纳入维护类（type=care）。" if change == "M02" else "各合同类型均纳入。"
    prompt = _brief([
        "请编制北部本月预付服务费摊销分录。inputs/contracts.csv 每行一份合同，本月均处于受益期间。",
        "按 id 查 inputs/cost.csv 的承担部门，只汇总 dept=North 的合同。" + scope,
        "金额 amount 的单位见 unit，yuan 为元，fen 为分。" + policy
        + "精确算到分，本批无余数。",
        "提交 result.json 对象，只含 debit（借记费用）和 credit（贷记预付费用）。"
        "两者均填本月摊销合计，单位整数分，填正数。",
    ], "只处理 status=active 的合同，排除草稿。", change == "M03")
    count = (1000, 1400, 1900)[batch] if kind == "M06" else 1
    rows, links = [], []
    debit = omitted = 0
    kind_number = int(kind[-1])
    for i in range(count):
        # 金额以元生成。首条有效且用量不等于月均比例，第二条保证类型变更可见。
        contracts = [
            ("care", 120 * (batch + kind_number + i % 5), 12, 25, "active", "North"),
            ("cloud", 40 * (kind_number + 1 + i % 2), 4, 50, "active", "North"),
            ("cloud", 600, 6, 10, "draft", "North"),
        ]
        if batch:
            contracts += [("care", 300, 3, 40, "active", "South"),
                          ("care", 160, 4, 25, "active", "North")]
        if batch == 2:
            contracts += [("care", 30, 1, 100, "active", "North"),
                          ("care", 60, 3, 0, "active", "North")]
        for j, (code, amount, months, share, state, dept) in enumerate(contracts):
            cid = f"K{kind[-1]}{batch}{i}-{j}"
            if change == "M05" and j in {1, 3}:
                dept = "South" if j == 1 else "North"
            fen = change == "M01" and (batch == 0 or j % 2 == 0)
            rows.append((cid, code, amount * 100 if fen else amount, "fen" if fen else "yuan",
                         months, share, state))
            links.append((cid, dept))
            if dept != "North":
                continue
            charge = amount * share if by_use else amount * 100 // months
            if state == "active" and (change != "M02" or code == "care"):
                debit += charge
            elif state == "active" or change != "M02":
                omitted += charge
    files = {"contracts.csv": _csv("id type amount unit months share_pct status", rows),
             "cost.csv": _csv("id dept", reversed(links))}
    return dict(prompt=prompt, files=files, expected=dict(debit=debit, credit=debit),
                negative=dict(debit=debit+omitted, credit=debit+omitted),
                trap="把云服务也计入维护费。" if change == "M02" else "把草稿合同误算为已生效。",
                delta=delta, basis="journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、"
                "月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。")


def _filing(kind, batch, changed):
    change = kind if changed else ""
    threshold = (2, 3, 5)[batch]
    delta = {
        "M01": "办结状态从文本编码切换至数字编码。",
        "M02": f"从全部办结记录改为统计 {threshold} 天内办结的记录，含当天数。",
        "M03": "将排除演练办件的条件移到题面末尾。",
        "M04": "办结统计改按申请号去重，重复上报只算一次。",
        "M05": "部分窗口改归其他服务片区，按最新归属表复核。",
        "M06": "同一批办件质量核查缩短交付时限。",
    }[kind]
    scope = f"仅纳入耗时 days 不超过 {threshold} 天的办结记录。" if change=="M02" else "不限制耗时。"
    method = "按申请号 case 去重后计数，同号只算一次。" if change=="M04" else "按上报行数计数，同号也逐行计。"
    posted = (1, 3, 5)[batch] + int(kind[-1]) % 3
    size = (900, 1400, 2100)[batch] if kind == "M06" else 1
    posted *= size
    prompt = _brief([
        f"政务服务中心发布前复核东片区的企业办结统计。待核报表写了 {posted} 件。",
        "inputs/log.csv 每行一次上报。只统计办结状态（status 为 done 或 1）。"
        "按窗口 desk 查 inputs/area.csv 的归属，只计 area=East。",
        scope + method,
        "提交 result.json 对象，只含两个整数 count（核实件数）和 adjustment（核实件数减报表件数）。",
    ], "排除演练办件，仅计 mode=real。", change=="M03")
    rows, links, counted = [], [], []
    for i in range(size):
        entries = [
            (1, "p", "real", "done", threshold),
            (2, "q", "real", "done", threshold+1),
            (3, "p", "test", "done", 1),
        ]
        if kind == "M04":
            entries.append(entries[0])
        if kind == "M01" and not batch:
            entries.append((4, "p", "real", "open", 0))
        if batch:
            entries += [(4, "r", "real", "done", 1), (5, "p", "real", "open", 0),
                        (6, "p", "real", "done", threshold-1)]
        if batch == 2:
            entries += [(7, "p", "real", "done", 0), (8, "p", "real", "done", threshold)]
            if kind == "M04":
                entries += [entries[-1], entries[-1]]
        prefix = f"{kind[-1]}{batch}{i}"
        for desk in "pqr":
            links.append((desk+prefix, "West" if desk == "r" or (change=="M05" and desk=="q") else "East"))
        for num, desk, mode, status, days in entries:
            case = f"F{prefix}-{num}"
            value = int(status=="done") if change=="M01" and (not batch or num%2) else status
            rows.append((case, desk+prefix, mode, value, days))
            if mode != "real" or status != "done" or desk == "r":
                continue
            if (change == "M02" and days > threshold) or (change == "M05" and desk == "q"):
                continue
            counted.append(case)
    files = {"log.csv": _csv("case desk mode status days", rows), "area.csv": _csv("desk area", links[::-1])}
    total = len(set(counted)) if change == "M04" else len(counted)
    bad = total + size
    return dict(prompt=prompt, files=files, expected=dict(count=total, adjustment=total-posted),
                negative=dict(count=bad, adjustment=bad-posted), trap="漏掉演练排除条件。",
                delta=delta, basis="validate-data 的 Review Methodology and Assumptions 和 Verify Calculations "
                "and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。")


def make(fam, kind, variant, changed):
    return {"prepaid": _prepaid, "filing": _filing}[fam](kind, "ABC".index(variant), changed)


def reference(fam, files, kind, variant, changed):
    """用在交付 CSV 上重建的 SQLite 表核对映射，再以有理数复算费用或集合查询复算办件数。"""
    db = sqlite3.connect(":memory:")
    try:
        for name, content in files.items():
            source = csv.reader(StringIO(content.decode("utf8")))
            cols = next(source)
            table = name.removesuffix(".csv")
            db.execute(f'CREATE TABLE "{table}" (' + ",".join(f'"{col}"' for col in cols) + ")")
            db.executemany(f'INSERT INTO "{table}" VALUES(' + ",".join("?" for _ in cols) + ")", source)
        if fam == "prepaid":
            charges = []
            for amt, unit, n, w in db.execute("""
                  SELECT amount, unit, months, share_pct FROM contracts JOIN cost USING(id)
                  WHERE status='active' AND dept='North' AND (?=0 OR type='care')
            """, (int(kind=="M02" and changed),)):
                rate = Fraction(int(w),100) if kind=="M04" and changed else Fraction(1,int(n))
                value = rate * int(amt) * {"yuan": 100, "fen": 1}[unit]
                assert value.denominator == 1
                charges.append(int(value))
            return {"debit": sum(charges), "credit": sum(charges)}
        cap = {"A":2, "B":3, "C":5}[variant] if kind=="M02" and changed else None
        rows, unique = db.execute("""
              SELECT count(*), count(DISTINCT "case") FROM log JOIN area USING(desk)
              WHERE mode='real' AND area='East' AND status IN ('done','1')
                AND (? IS NULL OR CAST(days AS INTEGER)<=?)
        """, (cap, cap)).fetchone()
        result = unique if changed and kind=="M04" else rows
        posted = {"A":1, "B":3, "C":5}[variant] + (1,2,0,1,2,0)[int(kind[1:])-1]
        if kind=="M06":
            posted *= {"A":900, "B":1400, "C":2100}[variant]
        return dict(count=result, adjustment=result-posted)
    finally:
        db.close()
