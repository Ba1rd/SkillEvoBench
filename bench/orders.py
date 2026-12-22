"""商户 CSV 日结。先生成真实净额，再逆推交易流水，独立于读表参考解。"""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


TITLE = "电商订单退款与商户日结"
SCENARIO = "运营人员从店铺导出订单和退款流水，核对日结款并列出净额最高的两笔订单。"
FIT = "csv Skill 提供按列筛选、字段提取、数值排序和汇总能力。此处还需按订单号匹配两份 CSV。"
PAID = "所有计算和排名只计入 status 为 paid 的订单。"
BATCH = "对入选订单的净额合计收取一次 2.5% 的手续费，四舍五入到整数分（恰好半分时向上取整）。"
SINGLE = "每个订单最多有一笔退款。"


def _ledger(kind, variant):
    # 每行保存订单编号、状态、已知净额和真实退款事件。非 paid 的金额仅为订单标价。
    if kind == "M06":
        size = {"A": 24000, "B": 36000, "C": 48000}[variant]
        salt = ord(variant)
        for i in range(size):
            status = "pending" if i % 9 == 0 else "cancelled" if i % 17 == 0 else "paid"
            net = (i * (salt * 27 + 2) + salt * 97) % 75001
            refunds = (100 + i % 901,) if status == "paid" and i % 3 == 1 else ()
            yield f"{variant}{i:05d}", status, net, refunds
        return

    # B 检查并列和全额退款，C 检查极小金额与零净额。不同变更使用不同金额。
    d = 0 if variant == "A" else int(kind[-1]) * 80
    if variant == "A":
        rows = [
            ("A004", "paid", 9000, (1000,)),
            ("A003", "pending", 4000, ()),
            ("A006", "paid", 6020, (480,)),
            ("A001", "paid", 1020, ()),
            ("A005", "cancelled", 35000, ()),
            ("A002", "paid", 6000, ()),
        ]
    elif variant == "B":
        rows = [
            ("B015", "paid", 2020 + d, (5000,)),
            ("B010", "cancelled", 22000, ()),
            ("B017", "paid", 6000, (300,)),
            ("B002", "paid", 0, (8900,)),
            ("B012", "paid", 8820 + d, ()),
            ("B011", "paid", 8820 + d, (950,)),
            ("B013", "pending", 15990, ()),
        ]
    else:
        rows = [
            ("C601", "paid", 2020 + d, (4000,)),
            ("C022", "paid", 6000, ()),
            ("C033", "paid", 8020 + d, (1000,)),
            ("C040", "pending", 19000, ()),
            ("C044", "paid", 0, (6120,)),
            ("C055", "paid", 4440, ()),
            ("C063", "paid", 2, (4998,)),
            ("C031", "cancelled", 8890, ()),
        ]
    for oid, status, net, refunds in rows:
        if kind == "M01" and oid in {"A001", "B017", "C055"}:
            net += 8000
        if kind == "M05":
            extra = {"A004": (500,), "B015": (200, 200), "B011": (800,),
                     "C601": (900, 1200), "C033": (1000,)}.get(oid, ())
            net -= sum(extra)
            refunds += extra
        yield oid, status, net, refunds


def _answer(pairs, per_order=False):
    """按构造前已知的订单净额制表。使用十进制定点舍入。"""
    def charge(cents):
        return int((Decimal(cents) * Decimal("0.025")).quantize(Decimal(1), rounding=ROUND_HALF_UP))

    total = sum(cents for _, cents in pairs)
    ranked = sorted(pairs, key=lambda x: (-x[1], x[0]))
    fee = sum(charge(cents) for _, cents in pairs) if per_order else charge(total)
    result = dict(order_count=len(pairs), net_cents=total, fee_cents=fee,
                  payout_cents=total - fee, top_ids=[oid for oid, _ in ranked[:2]])
    if per_order:
        result["fees"] = [dict(order_id=oid, fee_cents=charge(net)) for oid, net in sorted(pairs)]
    return result


def make(kind: str, variant: str) -> dict:
    ledger = list(_ledger(kind, variant))
    sales = ["order_id,status,amount_cents\n"]
    refunds = []
    for oid, status, net, events in ledger:
        sales.append(f"{oid},{status},{net + sum(events)}\n")
        refunds.extend(f"{oid},{value}\n" for value in events)
    # 退款按轮次交错导出，不能假定有关联的记录必然相邻。
    files = {
        "orders.csv": "".join(sales),
        "refunds.csv": "order_id,refund_cents\n" + "".join(refunds[1::2] + refunds[::2]),
    }
    paid = [(oid, net) for oid, status, net, _ in ledger if status == "paid"]
    selected = [(oid, net) for oid, net in paid if kind != "M02" or net >= 6000]
    expected = _answer(selected, kind == "M04")
    restrictions = [PAID]
    fee_rule = BATCH
    relation = SINGLE
    detail = ""
    invariants = [PAID, "净额等于订单金额减去其全部退款。", "按净额降序、订单号升序取前两名。"]
    if kind == "base":
        before, after = "店铺导出订单和退款两份 CSV。", "按整批净额收取手续费并计算日结款。"
        wrong = _answer([(oid, net + sum(r)) for oid, s, net, r in ledger if s == "paid"])
        trap = "未扣除退款。"
    elif kind == "M01":
        oid = {"A": "A001", "B": "B017", "C": "C055"}[variant]
        gross = next(n + sum(r) for key, _, n, r in ledger if key == oid)
        before, after = f"{oid} 订单金额为 {gross - 8000} 分。", f"{oid} 订单金额更正为 {gross} 分。"
        wrong = _answer([(key, n - 8000 if key == oid else n) for key, n in paid])
        trap = "仍沿用更正前金额。"
    elif kind == "M02":
        before = "已付款订单全部入选。"
        after = "已付款订单还须满足退款后净额不低于 6000 分，才纳入日结和排名。"
        restrictions.append(after)
        wrong = _answer([(key, n) for key, n in paid if n > 6000])
        trap = "把不低于误解成严格大于，漏掉恰好 6000 分的订单。"
    elif kind == "M03":
        before, after = f"置于开头：{PAID}", f"移到末尾：{PAID}"
        wrong = _answer([(oid, net) for oid, _, net, _ in ledger])
        trap = "忽略末尾的状态筛选条件。"
    elif kind == "M04":
        fee_rule = "逐单按各自净额的 2.5% 收取手续费，每单四舍五入到整数分（恰好半分时向上取整），再汇总手续费。"
        detail = ("另加 fees 数组，按 order_id 字符串升序列出每笔入选订单，"
                  "每项仅含 order_id 字符串和该单的 fee_cents 整数。")
        before, after = BATCH, fee_rule
        wrong = {**expected, **_answer(selected)}
        trap = "提供了明细，但手续费合计仍按整批净额取整。"
    elif kind == "M05":
        relation = "一个订单可以分批退款，每行都是一次独立退款，金额相同的流水也要分别扣除。"
        before, after = SINGLE, relation
        wrong = _answer([(oid, net + sum(r[:-1])) for oid, s, net, r in ledger if s == "paid"])
        trap = "每单只扣一笔退款，遗漏其他批次。"
    elif kind == "M06":
        before, after = "小批量日结，未指定资源预算。", f"在给定预算内结算 {len(ledger)} 笔订单。"
        wrong = _answer([(oid, net) for oid, s, net, _ in ledger[:1000] if s == "paid"])
        trap = "只处理首批 1000 条订单。"
    else:
        raise ValueError(kind)
    if kind != "M04":
        invariants.append(BATCH)
    sections = [
        "请为店铺生成一份日结摘要。输入金额以整数分计。",
        "`orders.csv` 的 order_id 是唯一订单号，status 是状态，amount_cents 是退款前的订单金额。"
        "`refunds.csv` 的 order_id 指向原订单，refund_cents 是该次退款金额。" + relation +
        "每单净额为订单金额减去该单全部退款，没有退款记录时按零退款处理。"
        "全额退款不会改变订单状态，仍按相同的入选规则处理。",
        fee_rule + "商户实收等于入选订单净额合计减去手续费合计。",
        "输出一个 JSON 对象，仅含以下字段。order_count 为入选订单数，net_cents 为净额合计，"
        "fee_cents 为手续费合计，payout_cents 为商户实收，均为整数。top_ids 为订单号字符串数组，"
        "按入选订单净额从高到低取前两笔，不足两笔全部列出，同额按订单号字符串升序。" + detail,
    ]
    sections.insert(len(sections) if kind == "M03" else 0, "".join(restrictions))
    return dict(prompt="\n\n".join(sections), files=files, before=before, after=after,
                invariants=invariants, expected=expected, wrong=wrong, trap=trap)


def solve(folder: Path, kind: str) -> dict:
    """从 CSV 正向计算，按净额 / 40 用整数运算完成四舍五入。"""
    refund = {}
    with (folder / "refunds.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            oid = row["order_id"]
            refund[oid] = refund.get(oid, 0) + int(row["refund_cents"])
    top = []
    details = []
    count = total = fee = 0
    with (folder / "orders.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row["status"] != "paid":
                continue
            oid = row["order_id"]
            amount = int(row["amount_cents"]) - refund.get(oid, 0)
            if kind == "M02" and amount < 6000:
                continue
            count += 1
            total += amount
            top.append((-amount, oid))
            top.sort()
            del top[2:]
            if kind == "M04":
                charge = (amount + 20) // 40
                fee += charge
                details.append({"order_id": oid, "fee_cents": charge})
    if kind != "M04":
        fee = (total + 20) // 40
    result = {"order_count": count, "net_cents": total, "fee_cents": fee,
              "payout_cents": total - fee, "top_ids": [key for _, key in top]}
    if kind == "M04":
        result["fees"] = sorted(details, key=lambda row: row["order_id"])
    return result
