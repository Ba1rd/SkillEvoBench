"""日结任务族。构造时从已知净额倒推订单流水，验算时从流水正向计算。"""

import csv
from decimal import Decimal, ROUND_HALF_UP
from heapq import nsmallest
from io import StringIO


TITLE = "电商订单退款与商户日结"
SCENARIO = "店铺运营组从订单和退款流水核对商户实收款，并列出当日净额最高的两笔订单。"
FIT = "上游 csv Skill 支持 CSV 筛选、列提取、数值排序与汇总。本地处理器把这些操作用于商户日结。"
PAID = "只处理 status 为 paid 的订单。全额退款仍保留已付款状态。"
NET = "每单净额为订单金额减去该单全部退款，未发生退款按零退款计算。"
RANK = "按净额降序、同额按订单号字符串升序取前两笔，不足两笔全部列出。"
BATCH = "对入选订单的净额合计收取一次 2.5% 的手续费。"
SINGLE = "每个订单最多一笔退款。"
ROUNDING = "手续费四舍五入到整数分，恰好半分时向上取整。商户实收为入选订单净额合计减手续费合计。"
OUTPUT = (
    "返回一个对象，只含 order_count（入选订单数）、net_cents（净额合计）、fee_cents（手续费合计）、"
    "payout_cents（商户实收）、top_ids（入选订单的前两名订单号）。前四项为整数，所有输出金额均以分计。"
    "top_ids 是字符串数组。" + RANK
)
OLD_RULES = (
    "orders.csv 依次为唯一订单号 order_id、状态 status、退款前金额 amount_cents（整数分）。"
    "refunds.csv 用 order_id 关联订单，refund_cents 为整数分，空值表示未退款。" + SINGLE + PAID + NET +
    "所有已付款订单均入选。" + BATCH + ROUNDING + OUTPUT + "原业务使用空 policy，每页读取 20 行。"
)


def _ledger(kind, variant):
    # 保存真实净额和退款事件。未付款行的金额是下单时的标价。
    if kind == "M06":
        size = {"A": 512, "B": 1025, "C": 3081}[variant]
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
    policy = {}
    extra = {}
    eligibility = "所有已付款订单均入选。"
    source = "退款表的 refund_cents 是整数分，空值表示未退款。"
    fee_rule, relation = BATCH, SINGLE
    position = "订单表依次为 order_id、status、amount_cents。"
    budget = ""
    if kind == "base":
        before, after = "店铺导出订单和退款流水。", "按整批净额核算日结金额。"
    elif kind == "M01":
        before = source
        source = ("部分渠道以元导出退款，退款表新增 refund_yuan。每行只填 refund_cents（整数分）或 "
                  "refund_yuan（两位小数的元字符串）之一，按行识别并精确换算为分。同批可以混用两种表示。"
                  "旧表没有 refund_yuan 列，仍以分为单位，空值表示未退款。")
        after = source
    elif kind == "M02":
        before = eligibility
        policy["min_net_cents"] = {"A": 6000, "B": 6220, "C": 4440}[variant]
        eligibility = ("只有退款后净额不低于 policy 中 min_net_cents 的已付款订单才参与日结和排名。"
                       "门槛以整数分计，每批可能不同。缺少此参数时所有已付款订单均入选。")
        after = eligibility
    elif kind == "M03":
        extra["control_files"] = files.copy()
        fields = {
            "A": ["order_id", "amount_cents", "status"],
            "B": ["status", "order_id", "amount_cents"],
            "C": ["amount_cents", "order_id", "status"],
        }[variant]
        files["orders.csv"] = _csv(fields, sales)
        before = position
        position = "不同渠道的订单表列顺序不固定，状态关键词 status 可能移到首列或末列。各字段含义不变。"
        after = position
    elif kind == "M04":
        policy["fee_basis"] = "per_order"
        before = BATCH
        fee_rule = ("当 policy 中 fee_basis 为 per_order 时，按每单净额的 2.5% 逐单计费，"
                    "分别四舍五入后再相加。没有这个参数时仍按净额合计收费。")
        after = fee_rule
    elif kind == "M05":
        before = SINGLE
        relation = "每个订单允许多次退款。每行都是独立事件，金额相同或不相邻的记录均须计入。"
        after = relation
    elif kind == "M06":
        before = "旧系统每页读取 20 行，未限制总调用次数。"
        budget = "全店批量结算时，两份表的分页读取总次数须满足给定预算。"
        after = budget
    else:
        raise ValueError(kind)

    pairs = [(oid, net) for oid, status, net, _ in ledger if status == "paid"]
    if kind == "M02":
        pairs = [(oid, net) for oid, net in pairs if net >= policy["min_net_cents"]]
    sections = [
        "请维护日结处理器，使其支持本批交易并兼容旧导出和旧口径。" + budget,
        "orders.csv 的 order_id 是唯一订单号，status 是付款状态，amount_cents 是退款前订单金额（整数分）。"
        + position,
        "refunds.csv 通过 order_id 关联订单。" + source + relation,
        PAID + NET + eligibility,
        fee_rule + ROUNDING,
        OUTPUT,
    ]
    return dict(prompt="\n\n".join(sections), files=files, policy=policy, before=before, after=after,
                invariants=[PAID, NET, RANK], expected=_gold(pairs, kind == "M04"), **extra)


def reference(read, policy) -> dict:
    """从分页接口读表，用整数分完成核算。"""
    def pages(filename):
        offset = 0
        while True:
            chunk = read(filename, offset, 256)
            yield from chunk
            if len(chunk) < 256:
                return
            offset += len(chunk)

    refunds = {}
    for row in pages("refunds.csv"):
        oid = row["order_id"]
        if row.get("refund_yuan"):
            yuan, cents = row["refund_yuan"].split(".")
            amount = int(yuan) * 100 + int(cents)
        else:
            amount = int(row["refund_cents"] or 0)
        refunds[oid] = refunds.get(oid, 0) + amount

    net_by_id = {}
    for row in pages("orders.csv"):
        if row["status"] != "paid":
            continue
        oid = row["order_id"]
        net = int(row["amount_cents"]) - refunds.get(oid, 0)
        if "min_net_cents" not in policy or net >= policy["min_net_cents"]:
            net_by_id[oid] = net
    total = sum(net_by_id.values())
    if policy.get("fee_basis") == "per_order":
        fee = sum((v + 20) // 40 for v in net_by_id.values())
    else:
        fee = (total + 20) // 40
    top = nsmallest(2, net_by_id, key=lambda oid: (-net_by_id[oid], oid))
    return {"order_count": len(net_by_id), "net_cents": total, "fee_cents": fee,
            "payout_cents": total - fee, "top_ids": top}
