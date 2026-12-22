"""区域用电核算。适用每区一表、配额列在首段的旧台账。"""


def _rows(read, name):
    offset = 0
    page_size = 20
    while True:
        rows = read(name, offset, page_size)
        yield from rows
        if len(rows) < page_size:
            return
        offset += len(rows)


def solve(read, policy):
    register = {}
    for row in _rows(read, "meters.csv"):
        first = row["terms"].split("|")[0]
        quota = int(first.split("=")[1])
        register[row["zone"]] = (row["meter"], quota)

    series = {}
    estimates = {}
    for row in _rows(read, "readings.csv"):
        meter = row["meter"]
        samples = series.setdefault(meter, [])
        if row["wh"] == "":
            value = samples[-1]
            estimates[meter] = estimates.get(meter, 0) + value
        else:
            value = int(row["wh"])
        samples.append(value)

    report = []
    for zone in sorted(register):
        meter, quota = register[zone]
        over = [n - quota for n in series[meter] if n > quota]
        report.append({
            "zone": zone,
            "slots": len(over),
            "excess_wh": sum(over),
            "imputed_wh": estimates.get(meter, 0),
        })
    return {"zones": report}
