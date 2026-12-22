"""季度关账。根据每家门店的季度合计还原缺少的月份。"""


def solve(read, policy):
    months = ("jan", "feb", "mar")
    page_size = 20
    offset = 0
    repairs = []
    by_region = {}
    while True:
        batch = read("ledger.csv", offset, page_size)
        for row in batch:
            if row["tags"].split("|", 1)[0] != "status=posted":
                continue
            gaps = [month for month in months if row[month] == ""]
            if not gaps:
                continue
            month, = gaps
            known = sum(int(row[key]) for key in months if key != month)
            amount = int(row["quarter"]) - known
            region = row["region"]
            repairs.append({"store": row["store"], "month": month, "region": region, "amount": amount})
            by_region[region] = by_region.get(region, 0) + amount
        if len(batch) < page_size:
            break
        offset += len(batch)
    repairs.sort(key=lambda item: (item["store"], months.index(item["month"])))
    return {"repairs": repairs, "by_region": by_region}
