"""Construct the local source lock once, using checked out files plus the pinned Git trees."""
from pathlib import Path
import hashlib, json, subprocess, shutil
ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / 'SkillEvoBench-v0.4'
SB = 'benchflow-ai/skillsbench'
AN = 'anthropics/knowledge-work-plugins'
LOCK = {SB:'c4fd665ad7221c9071263668fd77adf6ad3703d7',AN:'cda82fc853026cda5cfac488ea6d931cf5c89859'}
SOURCES = {
 'desk':('政企服务','企业窗口排队记录统计','sql-queries','data'),
 'lake':('科学计算','湖泊温度的长期趋势','trend-analysis','lake-warming-attribution'),
 'defects':('工厂机器操控','设备工位故障原因编码','manufacturing-failure-reason-codebook-normalization','manufacturing-codebook-normalization'),
 'income':('金融','月度损益表与营业成本核对','financial-statements','finance'),
 'filing':('政企服务','企业办件数据复核','validate-data','data'),
 'station':('科学计算','观测站重复脉冲测时','statistical-analysis','data'),
 'servo':('工厂机器操控','伺服位移台离线阶跃回放','simulation-metrics','adaptive-cruise-control'),
 'prepaid':('金融','预付费用分摊与月末入账','journal-entry-prep','finance'),
 'budget':('政企服务','航天项目办公室年度预算复核','data-reconciliation','xlsx-recover-data'),
 'ticket':('政企服务','企业办事平台工单去重与派单','ticket-triage','customer-support'),
 'acc':('科学计算','巡航仿真时序日志分析','csv-processing','adaptive-cruise-control'),
 'flood':('科学计算','水文站历史观测聚合','flood-detection','flood-risk-analysis'),
 'reflow':('工厂机器操控','回流焊工艺曲线离线复核','reflow-profile-compliance-toolkit','manufacturing-equipment-maintenance'),
 'hvac':('工厂机器操控','暖通设备阶跃响应仿真辨识','first-order-model-fitting','hvac-control'),
 'recon':('金融','总账与银行流水对账','reconciliation','finance'),
 'variance':('金融','收入差异的价格与销量分解','variance-analysis','finance'),
}
def snapshot():
    records={}
    old=json.loads((OLD/'sources.lock.json').read_text('utf8'))
    def take(repo, path, local, legacy=False):
        if local in records:
            return
        if legacy:
            row=next(r for r in old if r['local']==local)
            raw=(OLD/local).read_bytes()
        else:
            tree=ROOT.parent/'upstream'/repo.split('/')[1]
            blob=subprocess.check_output(['git','-C',str(tree),'rev-parse',LOCK[repo]+':'+path],text=True).strip()
            raw=(tree/path).read_bytes()
            row=dict(local=local,repo=repo,commit=LOCK[repo],path=path,blob=blob,
                     spdx='MIT' if b'license: MIT' in raw[:700] else 'Apache-2.0',sha256=hashlib.sha256(raw).hexdigest())
        if hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()!=row['blob']:
            raise ValueError(local+' does not match locked Git tree')
        dest=ROOT/local
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(raw)
        records[local]=row
    for fam,(_,_,skill,task) in SOURCES.items():
        plugin=task in ('customer-support','finance','data')
        repo=AN if plugin else SB
        path=f'{task}/skills/{skill}' if plugin else f'tasks/{task}/environment/skills/{skill}'
        take(repo,path+'/SKILL.md',f'skills/{skill}/SKILL.md',fam in ('acc','budget'))
        if plugin:
            take(repo,task+'/LICENSE','licenses/'+task+'-LICENSE')
        if fam=='ticket':
            take(repo,task+'/CONNECTORS.md','CONNECTORS.md')
        if fam=='filing':
            take(repo,task+'/CONNECTORS.md','support/data/CONNECTORS.md')
        if fam=='income':
            take(repo,task+'/CONNECTORS.md','support/finance/CONNECTORS.md')
    take(SB,'LICENSE','licenses/SkillsBench-LICENSE')
    (ROOT/'sources.lock.json').write_text(json.dumps(list(records.values()),ensure_ascii=False,indent=2)+'\n','utf8')
if __name__=='__main__':
    snapshot()
