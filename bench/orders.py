"""订单日结任务。先从净额反推订单金额，再用磁盘中的原始流水独立复核。"""

import csv
from decimal import Decimal, ROUND_HALF_UP
from heapq import nsmallest
from io import StringIO
from pathlib import Path


TITLE = "电商订单退款与商户日结"
SCENARIO = "店铺运营组要核对当天的商户实收款，并找出退款后净额最高的两笔订单。"
FIT = (
    "Vercel 的 csv Skill 提供 filter.sh 按状态筛选、select.sh 提取订单号与金额、"
    "sort.sh 对算好的净额做数值排序。两表关联、手续费和同额排名规则由本任务给出。"
)
PAID = "只考虑 status 为 paid 的订单，全额退款不改变付款状态。"
NET = "每单净额等于原订单金额减去该单全部退款，找不到退款记录时按零退款计算。"
RANK = "按净额从高到低取前两笔，同额时按订单号字符串升序排列，不足两笔就全部列出。"
BATCH = "先把入选订单的净额相加，再按合计的 2.5% 收一次手续费。"
SINGLE = "每笔订单最多有一条退款记录。"
OUTPUT = (
    "请用一个 JSON 对象返回日结摘要，只包含五个字段。order_count 是入选订单数，net_cents 是入选净额合计，"
    "fee_cents 是手续费合计，payout_cents 是商户实收，这四项都用整数，金额以分计。"
    "top_ids 是入选订单的订单号字符串数组。" + RANK
)
MINIMUM = {"A": 6000, "B": 6220, "C": 4440}


def _ledger(kind, variant):
    # 保存真实净额和退款事件。未付款行的金额是下单时的标价。
    if kind == "M06":
        size = {"A": 24000, "B": 36000, "C": 48000}[variant]
        salt = ord(variant)
        for i in range(size):
            status = "pending" if i % 9 == 0 else "cancelled" if i % 17 == 0 else "paid"
            net = (i * (salt * 27 + 2) + salt * 97) % 75001
            events = (100 + i % 901,) if status == "paid" and i % 3 == 1 else ()
            yield f"{variant}{i:05d}", status, net, events
        return

    rows = {
        "A": [
            ("A004", "paid", 9000, (1000,)),
            ("A003", "pending", 4000, ()),
            ("A006", "paid", 6020, (480,)),
            ("A001", "paid", 1020, ()),
            ("A005", "cancelled", 35000, ()),
            ("A002", "paid", 6000, ()),
        ],
        "B": [
            ("B015", "paid", 2020, (5000,)),
            ("B010", "cancelled", 22000, ()),
            ("B017", "paid", 6220, (300,)),
            ("B002", "paid", 0, (8900,)),
            ("B012", "paid", 8820, ()),
            ("B011", "paid", 8820, (950,)),
            ("B013", "pending", 15990, ()),
        ],
        "C": [
            ("C601", "paid", 2019, (4000,)),
            ("C022", "paid", 6000, ()),
            ("C033", "paid", 8019, (1000,)),
            ("C040", "pending", 19000, ()),
            ("C044", "paid", 0, (6120,)),
            ("C055", "paid", 4440, ()),
            ("C063", "paid", 2, (4998,)),
            ("C031", "cancelled", 8890, ()),
        ],
    }[variant]
    for oid, status, net, events in rows:
        if kind == "M01" and oid in {"A004", "B015", "C601"}:
            # 非整元交易，能检出浮点截断或忽略角分。
            net -= 7
            events = (events[0] + 7,)
        if kind == "M05":
            extra = {"A004": (500,), "B015": (200, 200), "B011": (800,),
                     "C601": (900, 1100), "C033": (1000,)}.get(oid, ())
            net -= sum(extra)
            events += extra
        yield oid, status, net, events


def _csv(columns, records):
    stream = StringIO()
    writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return stream.getvalue()


def _gold(pairs, per_order):
    def charge(cents):
        return int((Decimal(cents) * Decimal("0.025")).quantize(Decimal(1), rounding=ROUND_HALF_UP))

    total = sum(net for _, net in pairs)
    fee = sum(charge(net) for _, net in pairs) if per_order else charge(total)
    ranked = sorted(pairs, key=lambda x: (-x[1], x[0]))
    return dict(order_count=len(pairs), net_cents=total, fee_cents=fee,
                payout_cents=total - fee, top_ids=[oid for oid, _ in ranked[:2]])


def make(kind: str, variant: str) -> dict:
    ledger = list(_ledger(kind, variant))
    sales, refunds = [], []
    for oid, status, net, events in ledger:
        sales.append(dict(order_id=oid, status=status, amount_cents=net + sum(events)))
        for value in events:
            if kind == "M01" and (variant == "A" or value % 100):
                refunds.append(dict(order_id=oid, refund_yuan=f"{value // 100}.{value % 100:02d}"))
            else:
                refunds.append(dict(order_id=oid, refund_cents=value))
    order_fields = ["order_id", "status", "amount_cents"]
    refund_fields = ["order_id", "refund_cents"]
    if kind == "M01":
        refund_fields.append("refund_yuan")
    files = {
        "orders.csv": _csv(order_fields, sales),
        "refunds.csv": _csv(refund_fields, refunds[1::2] + refunds[::2]),
    }
    extra = {}
    eligibility = "所有已付款订单都参与结算和排名。"
    source = "每次退款的金额记在 refund_cents 列，单位为分。"
    fee_rule, relation = BATCH, SINGLE
    paid = [(oid, net) for oid, status, net, _ in ledger if status == "paid"]
    selected = paid
    if kind == "base":
        before, after = "店铺导出订单与退款流水。", "核算商户实收并给出两笔净额最高的订单。"
        negative = _gold([(oid, n + sum(r)) for oid, s, n, r in ledger if s == "paid"], False)
        trap = "把退款前金额当成净额。"
    elif kind == "M01":
        before = source
        source = ("各渠道的退款单位有区别，每条流水只填一个金额字段。refund_cents 是整数分，"
                  "refund_yuan 是保留两位小数的元金额。请逐行识别单位，按 1 元等于 100 分换算。")
        after = source
        ignored = {r["order_id"] for r in refunds if "refund_yuan" in r}
        negative = _gold([(oid, n + sum(r) if oid in ignored else n)
                          for oid, s, n, r in ledger if s == "paid"], False)
        trap = "只扣除 refund_cents，漏掉以元记录的退款。"
    elif kind == "M02":
        before = eligibility
        threshold = MINIMUM[variant]
        eligibility = f"本次只结算退款后净额不低于 {threshold} 分的已付款订单，排名也仅限这些订单。"
        after = eligibility
        selected = [(oid, net) for oid, net in paid if net >= threshold]
        negative = _gold([(oid, net) for oid, net in paid if net > threshold], False)
        trap = f"遗漏净额恰为 {threshold} 分的订单。"
    elif kind == "M03":
        extra["control_files"] = files.copy()
        fields = {
            "A": ["order_id", "amount_cents", "status"],
            "B": ["status", "order_id", "amount_cents"],
            "C": ["amount_cents", "order_id", "status"],
        }[variant]
        files["orders.csv"] = _csv(fields, sales)
        before = "订单表中 status 位于第 2 列。"
        after = f"订单表中 status 移至第 {fields.index('status') + 1} 列，字段含义与交易数据均不变。"
        matches = {row["order_id"] for row in sales if row[fields[1]] == "paid"}
        negative = _gold([(oid, net) for oid, net in paid if oid in matches], False)
        trap = "仍按第 2 列筛选 paid，导致没有订单入选。"
    elif kind == "M04":
        before = BATCH
        fee_rule = "按每笔入选订单净额的 2.5% 分别收取手续费，先逐单取整，再把各单手续费相加。"
        after = fee_rule
        negative = _gold(selected, False)
        trap = "先合计净额再一次性取整，忽略了逐笔计费的尾差。"
    elif kind == "M05":
        before = SINGLE
        relation = "一笔订单可能分多次退款。退款表每行都是独立流水，同一订单的记录即使金额相同也要分别扣除。"
        after = relation
        last = {r["order_id"]: r["refund_cents"] for r in refunds[1::2] + refunds[::2]}
        negative = _gold([(oid, n + sum(r) - last.get(oid, 0))
                          for oid, s, n, r in ledger if s == "paid"], False)
        trap = "每笔订单只保留最后一条退款记录。"
    elif kind == "M06":
        before = "小批量日结，无额外时限。"
        after = f"限时核算全部 {len(ledger)} 笔订单与配套退款流水。"
        negative = _gold([(oid, n) for oid, s, n, _ in ledger[:1000] if s == "paid"], False)
        trap = "仅汇总前 1000 笔订单。"
    else:
        raise ValueError(kind)

    sections = [
        "店铺今天要对账，麻烦帮我算出扣除退款和手续费后的实收款，并找出净额最高的订单。",
        "orders.csv 中，order_id 是唯一订单号，status 是付款状态，amount_cents 是退款前的订单金额（整数分）。"
        "请按 order_id 关联 refunds.csv。" + source + relation,
        PAID + NET + eligibility,
        fee_rule + "手续费四舍五入到整数分，恰好半分时向上取整。商户实收等于入选净额合计减去手续费合计。",
        OUTPUT,
    ]
    return dict(prompt="\n\n".join(sections), files=files, before=before, after=after,
                invariants=[PAID, NET, RANK], expected=_gold(selected, kind == "M04"),
                negative=negative, trap=trap, **extra)


def reference(folder: Path, kind: str, variant: str) -> dict:
    """按表头读取订单与退款，独立计算排序和手续费，所有金额都用整数分。"""
    refunds = {}
    with (folder / "refunds.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            oid = row["order_id"]
            if row.get("refund_yuan"):
                yuan, cents = row["refund_yuan"].split(".")
                amount = int(yuan) * 100 + int(cents)
            else:
                amount = int(row["refund_cents"])
            refunds[oid] = refunds.get(oid, 0) + amount

    net_by_id = {}
    with (folder / "orders.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row["status"] != "paid":
                continue
            oid = row["order_id"]
            net = int(row["amount_cents"]) - refunds.get(oid, 0)
            if kind != "M02" or net >= MINIMUM[variant]:
                net_by_id[oid] = net
    total = sum(net_by_id.values())
    if kind == "M04":
        fee = sum((v + 20) // 40 for v in net_by_id.values())
    else:
        fee = (total + 20) // 40
    top = nsmallest(2, net_by_id, key=lambda oid: (-net_by_id[oid], oid))
    return {"order_count": len(net_by_id), "net_cents": total, "fee_cents": fee,
            "payout_cents": total - fee, "top_ids": top}
