"""Window wait and earnings checks. Generation operates on source events, replay uses SQL on exports."""
from .small_business import _brief, _csv
import csv, sqlite3
from io import StringIO

def _desk(k, b, ch):
    threshold = (3, 5, 7)[b]
    scope = f'只计等候至少 {threshold} 分钟的记录，含边界。' if ch=='M02' else '不限等候时长。'
    measure = '最长一次等候' if ch=='M04' else '全部入选记录的等候时长之和'
    prompt = _brief([
        '企业服务大厅复核东区窗口的等候情况。inputs/visits.csv 每行一张独立排队票。',
        '按 desk 连接 inputs/zones.csv，只统计 zone=East 的窗口。wait 的单位 unit 为 min（分钟）或 sec（秒）。'+scope,
        f'提交 result.json，只含整数 count（入选记录数）和 seconds（{measure}，以秒计）。'],
        '只计已接待的票，即 state=served。', ch=='M03')
    n = (850,1350,2000)[b] if k=='M06' else 1
    tickets, zones, waits, wrong = [],[],[],[]
    for i in range(n):
        prefix = f'Q{k[-1]}{b}{i}-'
        # Includes a ticket exactly at the threshold and a cancelled long wait.
        main_wait = threshold + (0, 0, 2, 3, 5, 1)[int(k[-1])-1] + (i*7 % 13)
        extra_wait = threshold - 1 + (0, -1, 1, 2, 3, 0)[int(k[-1])-1] + (i*3 % 5)
        rows = [('p',main_wait,'served'),('q',extra_wait,'served'),('p',24,'cancelled'),
                ('r',13,'served')]
        if b:
            rows += [('q',threshold+int(k[-1])+i%3,'served'),('p',0,'served')]
        if b==2:
            rows += [('r',8,'cancelled'),('p',threshold+2,'served')]
        east = {'p'} if ch=='M05' else {'p','q'}
        for d in 'qpr':
            zones.append((prefix+d,'East' if d in east else 'West'))
        for j,(d,m,s) in enumerate(rows):
            seconds = ch=='M01' and (not b or j%2==0)
            tickets.append((prefix+str(j),prefix+d,m*60 if seconds else m,'sec' if seconds else 'min',s))
            if d in east and (ch!='M02' or m>=threshold):
                if s=='served':
                    waits.append(m*60)
                wrong.append(m*60)
    def agg(x):
        return dict(count=len(x),seconds=(max if ch=='M04' else sum)(x))
    return dict(prompt=prompt,files={'visits.csv':_csv('ticket desk wait unit state',tickets),
                'zones.csv':_csv('desk zone',zones)},expected=agg(waits),negative=agg(wrong),
                trap='错误计入已取消的排队票。',basis='sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。',
                delta=dict(M01='等候时长由分钟改用秒或两种单位混合记录。',M02=scope,
                           M03='把仅计已接待记录的条件移到末段。',M04='等候时间从求总和改为取最大值。',
                           M05='将 q 窗口从东区划归西区。',M06='缩短时限。')[k])

def _income(k,b,ch):
    scope = '合并 1 月和 2 月。' if ch=='M02' else '仅统计 2 月。'
    method = '按净额法，收入要减去 refund 类的销售退回。' if ch=='M04' else '按退回前口径，收入不扣减 refund 类的销售退回。'
    prompt = _brief([
        '按企业内部管理口径核对产品损益。inputs/book.csv 是同一年 1、2 月明细。'+scope,
        '按 account 从 inputs/classes.csv 查类别。amount 为非负数，unit 为 yuan（元）或 fen（分）。'
        '以 sale 合计为起点。'+method+'毛利为上述收入减去 cost 类营业成本，忽略 admin 类管理费用。',
        '提交 result.json，只含 revenue（上述收入）和 gross_profit（毛利），均为整数分，亏损填负数。'],
        '只汇总 status=posted 的已过账明细。',ch=='M03')
    classes = {'A':'sale','B':'cost','D':'refund','E':'cost' if ch=='M05' else 'admin'}
    rows = []
    sales = costs = returns = drafts = 0
    for i in range((750,1200,1700)[b] if k=='M06' else 1):
        events = [(2,'A',100+10*(int(k[-1])+b+i%3)),(2,'B',(40,80,220)[b]),(2,'D',10),
                  (2,'E',20),(1,'A',60),(1,'B',30)]
        if b:
            events.append((1,'D',5))
        if b==2:
            events.extend([(2,'A',0),(2,'B',5)])
        for j,(month,a,amount) in enumerate(events+[(2,'A',90)]):
            draft = j==len(events)
            fen = ch=='M01' and (not b or j%2==0)
            rows.append((f'L{k[-1]}{b}{i}-{j}',month,a,amount*(100 if fen else 1),
                         'fen' if fen else 'yuan','draft' if draft else 'posted'))
            if draft:
                drafts+=amount
            elif month==2 or ch=='M02':
                if a=='A':
                    sales+=amount
                elif a=='B' or (a=='E' and ch=='M05'):
                    costs+=amount
                elif a=='D':
                    returns+=amount
    def amounts(extra):
        revenue = sales+extra-(returns if ch=='M04' else 0)
        return dict(revenue=revenue*100,gross_profit=(revenue-costs)*100)
    return dict(prompt=prompt,files={'book.csv':_csv('id month account amount unit status',rows),
                'classes.csv':_csv('account category',sorted(classes.items(),reverse=True))},
                expected=amounts(0),negative=amounts(drafts),trap='把未过账销售额加入收入。',
                basis='financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。',
                delta=dict(M01='明细由元改为分或元分混合。',M02='由单月扩展至两月累计。',
                           M03='将过账条件移至末段。',M04='按退回前收入计算改为扣除销售退回后计算。',
                           M05='将 E 科目的归属从管理费用改为营业成本。',M06='缩短时限。')[k])

def make(fam,kind,variant,changed):
    return {'desk':_desk,'income':_income}[fam](kind,'ABC'.index(variant),kind if changed else '')

def reference(fam, files, kind, variant, changed):
    db=sqlite3.connect(':memory:')
    try:
        for fname,content in files.items():
            rows=csv.reader(StringIO(content.decode('utf8')))
            cols=next(rows)
            table=fname[:-4]
            db.execute(f'CREATE TABLE {table} ('+','.join(cols)+')')
            db.executemany(f'INSERT INTO {table} VALUES ('+','.join('?' for _ in cols)+')',rows)
        if fam=='desk':
            floor={'A':180,'B':300,'C':420}[variant] if changed and kind=='M02' else 0
            n,total,longest=db.execute("""
                WITH valid AS (
                  SELECT CAST(wait AS INTEGER)*CASE unit WHEN 'min' THEN 60 WHEN 'sec' THEN 1 END AS t
                  FROM visits INNER JOIN zones USING(desk) WHERE zone='East' AND state='served'
                ) SELECT count(*),sum(t),max(t) FROM valid WHERE t>=?""",(floor,)).fetchone()
            return dict(count=n,seconds=longest if changed and kind=='M04' else total)
        totals=dict(db.execute("""
            SELECT category, SUM(CAST(amount AS INTEGER)*CASE unit WHEN 'fen' THEN 1 WHEN 'yuan' THEN 100 END)
            FROM book JOIN classes USING(account) WHERE status='posted' AND CAST(month AS INTEGER)>=?
            GROUP BY category""",(1 if changed and kind=='M02' else 2,)))
        net=totals['sale']
        if changed and kind=='M04':
            net-=totals['refund']
        return dict(revenue=net,gross_profit=net-totals['cost'])
    finally:
        db.close()
