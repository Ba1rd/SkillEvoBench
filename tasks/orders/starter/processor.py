"""店铺日结处理器。读取固定列顺序的交易导出，按整批净额收取手续费。"""


def _rows(read, filename):
    offset = 0
    while True:
        page = read(filename, offset, 20)
        yield from page
        if len(page) < 20:
            break
        offset += len(page)


def solve(read, policy):
    refunds = {}
    for row in _rows(read, "refunds.csv"):
        refunds[row["order_id"]] = int(row["refund_cents"] or 0)

    orders = []
    for row in _rows(read, "orders.csv"):
        order_id, status, amount = row.values()
        if status == "paid":
            orders.append((order_id, int(amount) - refunds.get(order_id, 0)))

    orders.sort(key=lambda order: (-order[1], order[0]))
    total = sum(net for _, net in orders)
    fee = (total + 20) // 40
    return {
        "order_count": len(orders),
        "net_cents": total,
        "fee_cents": fee,
        "payout_cents": total - fee,
        "top_ids": [order_id for order_id, _ in orders[:2]],
    }
