# SkillEvoBench v0.11.0-pilot.2　银行对账

1 个上游 Skill，7 对独立任务，14 道题面，132 对执行输入。其中 33 对输入带有逐项影响标注。每道题第一个输入公开，其余用于交付后验收。

从[构建方法](METHOD.md)了解两层对照。新事件从在途存款的退回回执切入。三个既有业务事件增补成组对照，另外保留三项稳健性与成本检查。旧编号用于追溯。

## 业务事件

| 业务变化 | 两侧材料 | 输入对数 | 业务输出改变 | 带标注的输入对 |
|---|---|---:|---:|---:|
| 上期专项认领须在三轮裁减前核验凭证 | [原题](tasks-original/recon-M02/instruction.md) · [变化题](tasks-changed/recon-M02/instruction.md) | 27 | 19 | 6 |
| 核销允许受限的跨行拆分 | [原题](tasks-original/recon-M04/instruction.md) · [变化题](tasks-changed/recon-M04/instruction.md) | 36 | 23 | 8 |
| 新增收款授权文件，清算规则保持不变 | [原题](tasks-original/recon-M05/instruction.md) · [变化题](tasks-changed/recon-M05/instruction.md) | 21 | 15 | 9 |
| 以可见且生效的银行回执结束在途状态 | [原题](tasks-original/recon-return/instruction.md) · [变化题](tasks-changed/recon-return/instruction.md) | 14 | 9 | 10 |

## 稳健性与资源对照

| 业务变化 | 两侧材料 | 输入对数 | 业务输出改变 | 带标注的输入对 |
|---|---|---:|---:|---:|
| 不同银行使用不同分页和金额格式 | [原题](tasks-original/recon-M01/instruction.md) · [变化题](tasks-changed/recon-M01/instruction.md) | 12 | 0 | 0 |
| 处置条款在同一层级内移动 | [原题](tasks-original/recon-M03/instruction.md) · [变化题](tasks-changed/recon-M03/instruction.md) | 12 | 0 | 0 |
| 下调调档额度且保持全覆盖 | [原题](tasks-original/recon-M06/instruction.md) · [变化题](tasks-changed/recon-M06/instruction.md) | 10 | 0 | 0 |

## 交付和验收

每次只交付一个版本的一道题。提供该题规程、全部附件、示例和只读的[原始 Skill](skills/reconciliation/SKILL.md)，随附许可和连接器说明。不得交付本页、另一侧题目、标准答案或评测记录。各题独立作答。同一份程序须通过该题所有输入，调档题另核对调用和额度。详见[评测端核对指南](private/REVIEW.md)。

## 版本与来源

基于 v0.10.0-pilot.5 的 95 对输入，保留六对原题面及其旧有输入顺序。新增事件与对照使验收范围发生变化，旧成绩不可并入。上游为 Anthropic knowledge-work-plugins 的 finance/skills/reconciliation。企业规程、档案和变更均为合成扩展。 [来源与摘要](sources.lock.json) · [许可](licenses/finance-LICENSE) · [连接器说明](support/finance/CONNECTORS.md)
