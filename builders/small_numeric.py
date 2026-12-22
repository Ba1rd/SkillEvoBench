"""Two bounded offline tasks. Ledger and independent file-first verifier use different arithmetic."""
import json, random
from decimal import Decimal
from fractions import Fraction
from statistics import median

def make(fam,kind,variant,changed):
    b='ABC'.index(variant)
    seed=100*int(kind[2])+10*b+1
    rng=random.Random(seed)
    n=(1,3,6)[b] if kind!='M06' else 400+200*b
    cmd=kind if changed else ''
    metric=fam=='servo'
    if (metric and kind=='M02') or kind=='M03':
        n=max(n,2)
    assert metric or fam=='station'
    labels={
        'M01':'毫米 → 微米' if metric else '整数毫秒 → 十进制秒',
        'M02':'报告所有试验 → 仅报告超调百分数达到下界的试验' if metric else '前 3 次测量 → 全部 5 次测量',
        'M03':'移位指定测点的关键要求，数据及其余文字不变。',
        'M04':'峰值超调 → 末样本绝对偏差' if metric else '算术均值 → 中位数',
        'M05':'变更记录与测点的对应表，依照当前映射计算。',
        'M06':'收紧成批交付的时限。'}
    # Two sensors, one active. Adjacent target bands include equality and a zero case.
    test, answer=[],{}
    for i in range(n):
        trial=f'P{seed+i:04}' if n<10 else f'R{b}{i:04}'
        a='X' if (i+b)%2==0 else 'Y'
        pick=('Y' if a=='X' else 'X') if cmd=='M05' and i%2==0 else a
        x=10*(1+i%4)+b+int(kind[2])
        if metric:
            excess=(5,10,0)[i%3]
            target=(100,200,300)[i%3]
            error=2+i%2
            if kind!='M02':
                excess+=int(kind[2])+b
            left=[0,80,target+excess*target//100,target-error*target//100]
            right=[0,60,target+20*target//100,target-3*target//100]
            unit='um' if cmd=='M01' else 'mm'
            def encode(seq):
                return [z*1000 if unit=='um' else z for z in seq]
            value=(excess if pick==a else 20) if cmd!='M04' else (error if pick==a else 3)
            if cmd!='M02' or value>=10:
                answer[trial]=value
            row=dict(id=trial,selected=pick,target_mm=target,unit=unit,
                     curves={a:encode(left),('Y' if a=='X' else 'X'):encode(right)})
        else:
            left=[x-1,x,x+4,x+6,x+6]
            right=[x+9,x+9,x+9,x+12,x+16]
            unit='s' if cmd=='M01' else 'ms'
            def encode(seq):
                return [f'{z/1000:.3f}' if unit=='s' else z for z in seq]
            # Sum of first three offsets=3. All five sum to 15. Median offset=0.
            answer[trial]=x+(9 if pick!=a else {'M02':3,'M04':0}.get(cmd,1))
            row=dict(id=trial,selected=pick,unit=unit,
                     series={a:encode(left),('Y' if a=='X' else 'X'):encode(right)})
        field='curves' if metric else 'series'
        row[field]=dict(sorted(row[field].items(),reverse=kind!='M03' and (i+int(kind[-1]))%2==0))
        test.append(row)
    if b:
        rng.shuffle(test)
    if metric:
        aim='按末样本与目标之差的绝对值除以目标，换算为百分数。' if cmd=='M04' else '按峰值超出目标的量除以目标，换算为百分数。峰值未超出时返回零。'
        requirement='只报告百分数大于或等于 10 的试验。' if cmd=='M02' else '报告全部试验。'
        text=['车间伺服位移台做离线阶跃仿真。inputs/log.json 每项是一场试验。目标 target_mm 单位毫米，曲线按采样时间排列，mm 是毫米，um 是微米。',
              aim+requirement,'提交 result.json 对象，键是入选试验 id，值是整数百分数，5% 写 5。没有入选试验提交空对象 {}。']
        basis='上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。'
        field='curves'
    else:
        window=5 if cmd=='M02' else 3
        stat='中位数' if cmd=='M04' else '算术平均值'
        text=['观测站对重复脉冲测时。inputs/log.json 每项给出一组试验，两台仪器均按测量顺序记录。unit 是时长单位，ms 为毫秒，s 为秒。',
              f'求每组前 {window} 次测量的{stat}，以毫秒为单位。','提交 result.json 对象，以试验 id 为键，值为整数毫秒，数据保证结果整除。']
        basis='上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。'
        field='series'
    text.insert(3 if cmd=='M03' else 1,f'只统计 {field} 内由本组 selected 指定的测点。')
    wrong=dict(answer)
    wrong[test[0]['id']]=answer.get(test[0]['id'],0)+1
    return dict(prompt='\n\n'.join(text),files={'log.json':json.dumps(test,ensure_ascii=False).encode()},
                expected=answer,negative=wrong,trap='将首条结果错报一个单位或纳入不应报告的对象。',delta=labels[kind],basis=basis)

def reference(fam,files,kind,variant,changed):
    result={}
    for row in json.loads(files['log.json']):
        if fam=='servo':
            ratio=Fraction(100,row['target_mm']*(1000 if row['unit']=='um' else 1))
            levels=[ratio*x-100 for x in row['curves'][row['selected']]]
            exact=abs(levels[-1]) if kind=='M04' and changed else max([0,*levels])
            if kind=='M02' and changed and exact<10:
                continue
        else:
            values=[Decimal(v)*(1000 if row['unit']=='s' else 1) for v in row['series'][row['selected']]]
            if not (kind=='M02' and changed):
                values=values[:3]
            exact=median(values) if kind=='M04' and changed else sum(values)/len(values)
        if exact!=int(exact):
            raise ValueError(row['id'])
        result[row['id']]=int(exact)
    return result
