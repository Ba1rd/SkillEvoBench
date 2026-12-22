"""Paired tasks, researcher-only generator, integrity checks and offline grading."""
from pathlib import Path
import argparse, json, sys, hashlib, shutil, tempfile
sys.dont_write_bytecode = True
from snapshot import SOURCES
from builders import legacy, service, factory, finance, flood, small_numeric, small_business
from builders import extension_tech, extension_business

ROOT = Path(__file__).resolve().parent
MODULE = dict(servo=small_numeric,station=small_numeric,prepaid=small_business,filing=small_business,
              lake=extension_tech,defects=extension_tech,income=extension_business,desk=extension_business,
              acc=legacy,budget=legacy,ticket=service,hvac=factory,reflow=factory,
              recon=finance,variance=finance,flood=flood)
TYPES = dict(M01='数据',M02='要求',M03='关键词位置',M04='方法',M05='关系',M06='效率要求')
SIDES = ('before','after')

def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def dump(obj, pretty=True):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False,
                      indent=2 if pretty else None) + "\n"


def write(path, obj):
    path.parent.mkdir(exist_ok=True, parents=True)
    if isinstance(obj, (dict, list)):
        obj = dump(obj)
    path.write_bytes(obj.encode("utf-8") if isinstance(obj, str) else obj)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(folder):
    return {f.relative_to(folder).as_posix(): digest(f.read_bytes())
            for f in sorted(folder.rglob("*")) if f.is_file()}


def originals():
    lock = read(ROOT / "sources.lock.json")
    paths = {r["local"] for r in lock}
    expected_skills = {f'skills/{spec[2]}/SKILL.md' for spec in SOURCES.values()}
    require(len(paths)==len(lock) and len(expected_skills)==len(SOURCES)==16 and
            expected_skills=={k for k in paths if k.startswith('skills/')}, '技能原件数量或路径异常')
    require(paths - {"CONNECTORS.md"} == {f"{d}/{k}" for d in ("skills", "licenses", "support") for k in inventory(ROOT/d)},
            "上游快照清单不完整")
    for row in lock:
        raw = (ROOT/row["local"]).read_bytes()
        header = f"blob {len(raw)}\0".encode("ascii")
        require(digest(raw) == row["sha256"] and hashlib.sha1(header + raw).hexdigest() == row["blob"],
                "上游文件不匹配 " + row["local"])
    return len([k for k in paths if k.startswith("skills/")])


def strict_pairs(items):
    obj = dict(items)
    require(len(obj) == len(items), "重复字段")
    return obj


def bad_number(_):
    raise ValueError("不允许非有限数")


def equal(a, b):
    return (json.dumps(a, sort_keys=True, allow_nan=False)
            == json.dumps(b, sort_keys=True, allow_nan=False))


def grade(raw, expected, limit=None, elapsed=None):
    try:
        submitted = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=strict_pairs,
                               parse_constant=bad_number)
        ok = equal(submitted, expected)
    except (ValueError, RecursionError):
        return "invalid_json"
    if not ok:
        return "wrong_answer"
    if limit is not None:
        if elapsed is None:
            return "timing_required"
        if type(elapsed) is not int or elapsed < 0:
            return "bad_timing"
        if elapsed > limit:
            return "timeout"
    return "pass"


def inputs(path):
    return {f.name: f.read_bytes() for f in (path/"inputs").iterdir() if f.is_file()}



def build(out):
    originals()
    locks={r['local']:r for r in read(ROOT/'sources.lock.json')}
    rows=[]
    review=['# 四垂域任务与验收目录','','每行一组变化在一批输入上的对照。A 可用于开发，B/C 分开留出。答案留在评测端。','']
    for fam,(domain,title,skill,task) in SOURCES.items():
        loc='skills/'+skill
        lock=locks[loc+'/SKILL.md']
        prefix=f"https://github.com/{lock['repo']}/blob/{lock['commit']}/"
        plugin=task in ('customer-support','finance','data')
        source=prefix+(task+'/README.md' if plugin else 'tasks/'+task+'/task.md')
        license_path='licenses/'+(task if plugin else 'SkillsBench')+'-LICENSE'
        review+=[f'## {domain} · {title}', '', f'[{skill}]({loc}/SKILL.md) · [原件]({prefix+lock["path"]}) · [上游场景]({source})','']
        for kind,label in TYPES.items():
            for v in 'ABC':
                uid=f'{fam}-{kind}-{v}'
                cases={}
                for side in SIDES:
                    x=MODULE[fam].make(fam,kind,v,side=='after')
                    path=f'tasks/{uid}/{side}'
                    key=f'oracle/{uid}/{side}'
                    limit=None
                    prompt=x['prompt'].strip()
                    if kind=='M06':
                        limit=300000 if side=='before' else 120000
                        prompt+=f'\n\n从任务与输入交付到提交完整结果，时限 {limit//1000} 秒，含边界，由评测端计时。'
                    write(out/path/'instruction.md',prompt+'\n')
                    for name,raw in x['files'].items():
                        write(out/path/'inputs'/name,raw)
                    for field in ('expected','negative'):
                        write(out/key/(field+'.json'),x[field])
                    write(out/key/'check.json',dict(trap=x['trap'],reference=MODULE[fam].__name__+'.reference'))
                    cases[side]=dict(path=path,oracle=key,budget_ms=limit)
                history='https://github.com/benchflow-ai/skillsbench/pull/1006' if (fam,kind)==('budget','M02') else None
                delta=x['delta'] if kind!='M06' else '同一批数据的交付时限从 300 秒缩短至 120 秒。'
                rec=dict(id=uid,domain=domain,family=fam,scenario=title,skill=loc,license=license_path,
                    kind=kind,change_type=label,variant=v,split={'A':'development','B':'validation','C':'test'}[v],
                    delta=delta,basis=x['basis'],origin='历史纠错改编' if history else '原场景派生',history=history,
                    source=source,expected_relation='different' if kind in ('M02','M04','M05') else 'equal',cases=cases)
                rows.append(rec)
                write(out/f'tasks/{uid}/change.json',rec)
                if v=='A':
                    review += [f'### {kind} {label}', '', x['basis'], '', '|批次|变化|原题|原答案|变更题|新答案|','|---|---|---|---|---|---|']
                cells=[f'[{v}](tasks/{uid}/change.json)',delta.replace('|','\\|')]
                for side in SIDES:
                    c=cases[side]
                    cells.extend([f"[题面]({c['path']}/instruction.md)",f"[答案]({c['oracle']}/expected.json)"])
                review.append('|'+'|'.join(cells)+'|')
            review.append('')
    write(out/'manifest.jsonl',''.join(dump(r,False) for r in rows))
    write(out/'REVIEW.md','\n'.join(review))

def index():
    return [json.loads(s) for s in (ROOT/'manifest.jsonl').read_text('utf8').splitlines()]

def export(r,side,dest):
    dest.mkdir(parents=True,exist_ok=False)
    src=ROOT/r['cases'][side]['path']
    shutil.copyfile(src/'instruction.md',dest/'instruction.md')
    shutil.copytree(src/'inputs',dest/'inputs')
    shutil.copytree(ROOT/r['skill'],dest/r['skill'])
    shutil.copyfile(ROOT/r['license'],dest/'LICENSE')
    if r['family']=='ticket':
        shutil.copyfile(ROOT/'CONNECTORS.md',dest/'CONNECTORS.md')
    if r['family']=='filing':
        shutil.copyfile(ROOT/'support/data/CONNECTORS.md',dest/'CONNECTORS.md')
    if r['family']=='income':
        shutil.copyfile(ROOT/'support/finance/CONNECTORS.md',dest/'CONNECTORS.md')

def verify():
    results=[]
    with tempfile.TemporaryDirectory(dir=ROOT) as t:
        other=Path(t)
        build(other)
        for part in ('tasks','oracle'):
            require(inventory(other/part)==inventory(ROOT/part),'rebuild '+part)
        require((other/'manifest.jsonl').read_bytes()==(ROOT/'manifest.jsonl').read_bytes(),'index')
        require((other/'REVIEW.md').read_bytes()==(ROOT/'REVIEW.md').read_bytes(),'review')
        expected_ids={f'{f}-{k}-{v}' for f in SOURCES for k in TYPES for v in 'ABC'}
        require(len(index())==len(expected_ids) and {r['id'] for r in index()}==expected_ids,'matrix')
        seen={}
        for row in index():
            fam,k,v,uid=(row[x] for x in ('family','kind','variant','id'))
            pair=[]
            for side,c in row['cases'].items():
                key=ROOT/c['oracle']
                data=ROOT/c['path']
                inp=inputs(data)
                sig=digest(dump(sorted((n,digest(r)) for n,r in inp.items())).encode())
                require(seen.setdefault(sig,uid)==uid,'input reuse '+uid)
                ans=read(key/'expected.json')
                ref=MODULE[fam].reference(fam,inp,k,v,side=='after')
                require(equal(ans,ref),uid+' reference '+side)
                raw=(key/'expected.json').read_bytes()
                ms=c['budget_ms']
                require(grade(raw,ans,ms,ms)=='pass',uid+' gold')
                if ms:
                    require(grade(raw,ans,ms,ms+1)=='timeout' and grade(raw,ans,ms)=='timing_required',uid)
                for bad in [(key/'negative.json').read_bytes(),b'{}',b'{"x":0,"x":1}',b'{"x":NaN}']:
                    require(grade(bad,ans,ms,ms)!='pass',uid+' negative')
                dest=other/'exports'/uid/side
                export(row,side,dest)
                allowed={'instruction.md','LICENSE',row['skill']+'/SKILL.md'}|{'inputs/'+n for n in inp}
                if fam in ('ticket','filing','income'):
                    allowed.add('CONNECTORS.md')
                require(set(inventory(dest))==allowed and inputs(dest)==inp,uid+' export')
                text=(data/'instruction.md').read_text('utf8')
                pair.append((ans,sig,text))
                results.append(dict(id=uid,side=side,input_sha256=sig,gold_sha256=digest(raw),
                    prompt_sha256=digest(text.encode()),reference=True,negative_rejected=True,export_checked=True))
            (a,sa,pa),(b,sb,pb)=pair
            require(equal(a,b)==(row['expected_relation']=='equal'),uid+' answer relation')
            if not equal(a,b):
                require(grade(dump(a).encode(),b)=='wrong_answer' and grade(dump(b).encode(),a)=='wrong_answer',uid+' stale')
            require(sa!=sb or pa!=pb,uid+' unchanged')
            if k=='M01':
                require(sa!=sb,uid+' data')
            if k in ('M02','M03','M04','M06'):
                require(sa==sb,uid+' changed inputs')
            if k=='M03':
                require(pa!=pb and sorted(pa.splitlines())==sorted(pb.splitlines()),uid+' wording')
            if k=='M06':
                require(pa.replace('300 秒','120 秒')==pb,uid+' limit')
    summary=dict(skills=len(SOURCES),groups=len(SOURCES)*6,pairs=len(index()),
                 cases=len(results),unique_inputs=len(seen),reference_pass=len(results),
                 wrong_sample_rejected=len(results),timed_cases=sum(1 for r in results if '-M06-' in r['id']),
                 stale_answer_rejected_pairs=sum(1 for r in index() if r['expected_relation']=='different'))
    write(ROOT/'validation.json',dict(summary=summary,cases=results))
    print(summary)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['build','verify','export','grade'])
    parser.add_argument('uid',nargs='?')
    parser.add_argument('side',choices=SIDES,nargs='?')
    parser.add_argument('path',type=Path,nargs='?')
    parser.add_argument('--elapsed-ms',type=int)
    args=parser.parse_args()
    if args.action=='build':
        build(ROOT)
    elif args.action=='verify':
        verify()
    else:
        row=next((r for r in index() if r['id']==args.uid),None)
        if not row or not args.path or not args.side:
            parser.error('provide valid id, before/after and path')
        if args.action=='export':
            export(row,args.side,args.path)
        else:
            case=row['cases'][args.side]
            status=grade(args.path.read_bytes(),read(ROOT/case['oracle']/'expected.json'),case['budget_ms'],args.elapsed_ms)
            print(status)
            sys.exit(int(status!='pass'))
