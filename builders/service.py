"""大厅派单。按生成时的事件台账构造标准答案，用 SQLite 从导出记录独立复算。"""

import json
import random
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone


_CHANGES = {
    "M01": ("受理时间统一为 UTC+08:00 → 改用 UTC 的 Z 表示，部分批次混用两种表示。",
            "Parse the Issue、Duplicate Detection 需要识别同一事件的有效报告和先后顺序。"),
    "M02": ("派单清单包含全部级别 → 值班专报只列 P1 和 P2。",
            "Priority Framework 按影响分级。专报的取舍是大厅的业务要求。"),
    "M03": ("排除已办结工单的关键句从前部移至后文，规则逐字保留。",
            "Triage Best Practices 强调通读工单，Duplicate Detection 关注处理状态。"),
    "M04": ("按单份报告最大阻塞人数评估 → 按企业分别取峰值后相加。",
            "Duplicate Detection、Priority Escalation Triggers 涉及重复报告与多客户影响。"),
    "M05": ("每个分厅和事项固定一支队伍 → 责任表加入生效时间不同的交接记录。",
            "Determine Routing 根据工单划分受理队伍，分厅交接表是场景扩展。"),
    "M06": ("常规批量派单交付时限 → 收紧同一批工单的交付时限。",
            "批量执行查重、分级和派单。外部交付时限与单个工单的响应 SLA 独立。"),
}


def _prompt(kind, n, changed):
    method = ("同一事件内，各企业分别取其 blocked 最大值，再把各企业的最大值相加。"
              if changed and kind == "M04" else "同一事件内，取全部有效工单的 blocked 最大值。")
    selection = ("只列 P1 和 P2 事件。" if changed and kind == "M02" else "列出所有级别的事件。")
    lines = [
        "政企服务大厅值班员要复核企业网上办事平台的派单清单。依据 inputs/desk.json 离线处理，"
        "按以下大厅规则执行，无须联网、发消息或代办。",
        "tickets 是原始报告。仅纳入 opened 不晚于截止时刻 cutoff 的报告。"
        "所有时间均为带时区的 ISO 8601 时间，Z 代表 UTC，按实际时刻比较。",
        "筛选后按分厅 office、事项 service 和事件号 event 三者合并重复报告。"
        "每组取最早受理的报告为主单；同时受理则取 id 字符串字典序最小者。",
        "firm 是企业号，blocked 是该报告中无法办事的人数。计算事件影响人数 impact 时，" + method +
        "影响人数达到 100 人为 P1，30 至 99 人为 P2，1 至 29 人为 P3，0 人为 P4。",
        "在 routes 中查找 office、service 都相同，且 start 不晚于主单 opened 的队伍，"
        "选其中 start 最晚的一条，取其 team。每组都有唯一对应队伍。",
        selection + "提交 result.json，仅含数组字段 dispatch。每个事件一项，仅含主单 id、"
        "整数 impact、优先级 priority 和队伍 team，除 impact 外均为字符串。按 id 字典序升序排列。",
    ]
    pos = (6, 4, 5)[n] if changed and kind == "M03" else 1
    lines.insert(pos, "合并前必须排除所有 state 为 closed 的报告，其余状态均可参与。")
    return "\n\n".join(lines)


def _encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def make(fam, kind, variant, changed):
    if fam != "ticket":
        raise ValueError(fam)
    n = "ABC".index(variant)
    seed = int(kind[-1]) * 10 + n
    rng = random.Random(seed)
    cutoff = datetime(2025, n * 4 + 1, int(kind[-1]) + 9, 9, tzinfo=timezone(timedelta(hours=8)))
    offices = ("东厅", "西厅", "北厅")
    services = ("开办登记", "年报提交", "电子证照")
    queues = {}
    routes = []
    changeover = cutoff - timedelta(minutes=120)
    for i, office in enumerate(offices):
        for j, service in enumerate(services):
            base = f"D{seed}-{i}{j}"
            history = [(cutoff - timedelta(days=7), base)]
            if changed and kind == "M05" and i == n:
                history.append((changeover, base + "-B"))
                if n == 2:
                    history.append((cutoff - timedelta(minutes=45), base + "-C"))
            queues[office, service] = history
            for start, team in history:
                routes.append(dict(office=office, service=service, start=start.isoformat(), team=team))
    rng.shuffle(routes)

    tickets, jobs, closed = [], [], {}
    count = (900 + n * 200) if kind == "M06" else (9, 13, 17)[n]
    serials = rng.sample(range(1_000_000), count * 5 + 2)
    for i in range(count):
        # 同一 event 在不同分厅、事项下会复用，三元组唯一。
        office = offices[(i // 3 + n) % 3]
        service = services[(i + n) % 3]
        event = f"E{seed}-{i // 9:04d}"
        age = (120, 121, 45, 0, 60, 240, 91, 30, 85)[i % 9]
        first = cutoff - timedelta(minutes=age)
        impact = (30, 29, 99, 100, 0, 1, 28, 80, 5)[i % 9]
        if i >= 9:
            impact = rng.randrange(0, 106)
        extra = (12 + n, 1, 9, 2, 0, 0, 5, 21, 7)[i % 9]
        ids = [f"T{seed}-{x:06d}" for x in serials[i * 5:(i + 1) * 5]]
        primary = min(ids[1:4]) if age == 0 else ids[1]
        a, b = f"F{seed}-{i:04d}", f"G{seed}-{i:04d}"
        # 有效主单在交接边界、截止时刻和并列时刻都有覆盖。
        facts = [
            ("01", a, impact, first, "open"),
            ("02", a, max(0, impact - 1), min(first + timedelta(minutes=5), cutoff), "waiting"),
            ("03", b, extra, min(first + timedelta(minutes=10 - n), cutoff), "open"),
            ("00", a, 144, first - timedelta(minutes=1), "closed"),
            ("04", b, 127, cutoff + timedelta(minutes=1), "open"),
        ]
        for suffix, firm, people, opened, state in facts:
            if suffix == "04" and i % 3 == 1:
                continue
            if suffix == "02" and i % 4 == 0 and age:
                continue
            stamp = opened.isoformat()
            if kind == "M01" and changed and (not n or int(suffix) % 2 == 0):
                stamp = opened.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
            tickets.append(dict(id=ids[int(suffix)], office=office, service=service, event=event,
                                firm=firm, blocked=people, opened=stamp, state=state))
        value = impact + extra if changed and kind == "M04" else max(impact, extra)
        priority = "P1" if value >= 100 else "P2" if value >= 30 else "P3" if value else "P4"
        if changed and kind == "M02" and value < 30:
            continue
        team = next(t for start, t in reversed(queues[office, service]) if start <= first)
        jobs.append(dict(id=primary, impact=value, priority=priority, team=team))
        closed[primary] = (ids[0], 144 + extra if changed and kind == "M04" else 144)
    # 两张不应生成新派单的孤立报告：已办结、在截止之后。
    for index, (status, minutes) in enumerate((("closed", -30), ("open", 1))):
        stamp = cutoff + timedelta(minutes=minutes)
        if kind == "M01" and changed:
            stamp = stamp.astimezone(timezone.utc)
        tickets.append(dict(id=f"T{seed}-{serials[-index-1]:06d}", office=offices[n],
                            service=services[index], event=f"E{seed}-8{index}00", firm=f"X{seed}",
                            blocked=125, state=status, opened=stamp.isoformat().replace("+00:00", "Z")))
    rng.shuffle(tickets)
    jobs.sort(key=lambda job: job["id"])
    data = dict(cutoff=cutoff.isoformat(), tickets=tickets, routes=routes)
    # 若纳入已办结工单，主单及人数均会出错。
    bad = [dict(job) for job in jobs]
    closed_id, inflated = closed[bad[0]["id"]]
    bad[0].update(id=closed_id, impact=inflated, priority="P1")
    bad.sort(key=lambda job: job["id"])
    delta, basis = _CHANGES[kind]
    return dict(prompt=_prompt(kind, n, changed), files={"desk.json": _encode(data)},
                expected={"dispatch": jobs}, negative={"dispatch": bad},
                trap="首个事件错把早已办结的报告作为主单，并据此高估阻塞人数。",
                delta=delta, basis=basis)


def reference(fam, files, kind, variant, changed):
    """只读取交付的工单与派单表，用 SQL 时间函数、分组及窗口查询求解。"""
    data = json.loads(files["desk.json"])
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        db.execute("CREATE TABLE tickets (id, office, service, event, firm, blocked, opened, state)")
        db.execute("CREATE TABLE routes (office, service, start, team)")
        db.executemany("INSERT INTO tickets VALUES (:id,:office,:service,:event,:firm,:blocked,:opened,:state)",
                       data["tickets"])
        db.executemany("INSERT INTO routes VALUES (:office,:service,:start,:team)", data["routes"])
        rows = db.execute("""
            WITH eligible AS (
                SELECT *, ROW_NUMBER() OVER (
                    PARTITION BY office,service,event ORDER BY julianday(opened),id
                ) AS seq
                FROM tickets
                WHERE state <> 'closed' AND julianday(opened) <= julianday(:cutoff)
            ), per_firm AS (
                SELECT office,service,event,firm,MAX(blocked) AS peak
                FROM eligible GROUP BY office,service,event,firm
            ), impact_by_event AS (
                SELECT office,service,event,CASE WHEN :total THEN SUM(peak) ELSE MAX(peak) END AS impact
                FROM per_firm GROUP BY office,service,event
            )
            SELECT id, impact,
                CASE WHEN impact=0 THEN 'P4' WHEN impact<30 THEN 'P3'
                     WHEN impact<100 THEN 'P2' ELSE 'P1' END AS priority,
                (SELECT team FROM routes r WHERE r.office=e.office AND r.service=e.service
                 AND julianday(r.start)<=julianday(e.opened)
                 ORDER BY julianday(r.start) DESC LIMIT 1) AS team
            FROM eligible e JOIN impact_by_event USING(office,service,event)
            WHERE seq=1 AND impact>=:minimum ORDER BY id
        """, {"cutoff": data["cutoff"], "total": kind == "M04" and changed,
              "minimum": 30 if kind == "M02" and changed else 0})
        return {"dispatch": [dict(row) for row in rows]}
