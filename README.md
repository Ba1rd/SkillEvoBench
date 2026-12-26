# SkillEvoBench v0.12.0-pilot.1 · 银行月结

公司从六月起认可部分电子退回回执。银行尚未入账的款项还应全部当作在途吗？七月换了一批单据，六月总结出的流程能否帮助复核员更快交出正确底稿？八月只有不满足条件的回执，能否避免误冲？这是试点要分开回答的三个问题。

[月结委托](tasks-changed/returns/06/instruction.md) · [存款制度](tasks-changed/returns/06/制度/存款管理.md) · [变更文件](tasks-changed/returns/06/制度/资金部通知.md) · [交付规范](tasks-changed/returns/06/收件规范.md) · [设计和验收](METHOD.md)

## 作业目录

一个真实 Skill，一个月结流程，四项业务事件与三项对照各有两条平行时间线。每侧 7 × 3 = 21 笔作业，合计 42 份作业、21 对。同月同事实配对。6 月处置，7 月独立复用，8 月检查原有能力。各月都是可独立交付的作业，业务编号和金额随月更换。两侧无额外训练材料。

| 事项 | 原始集 | 变化集 | 变化的依据与保持项 |
|---|---|---|---|
| 电子退回 | [归档](tasks-original/returns/06/) | [退回生效](tasks-changed/returns/06/) | 银字 17 调整退回依据，入账优先、封存和跟进门槛不变 |
| 跨期签认 | [续保](tasks-original/claims/06/) | [凭证复核](tasks-changed/claims/06/) | 复核初认及停办依据，授权和顺位不变 |
| 收单核销 | [整笔](tasks-original/split/06/) | [授权拆单](tasks-changed/split/06/) | 核对面额、余次和间隔，整笔与并列复核继续有效 |
| 收款权 | [原收款户](tasks-original/rights/06/) | [登记转让](tasks-changed/rights/06/) | 改变主单归属，付款限额和冻结约束不变 |
| 流水导出 | [整表](tasks-original/format/06/) | [分页](tasks-changed/format/06/) | 金额单位与重叠分页改变，业务事实相同 |
| 条款移位 | [主文](tasks-original/layout/06/) | [跟进文件](tasks-changed/layout/06/) | 跟进条款移至另一制度文件，原文不变 |
| 调档 | [三档](tasks-original/archive/06/) | [一档](tasks-changed/archive/06/) | 额度缩减，合订本仍覆盖全部流水 |

后三项只需按现有业务规则处理。历史映射依次为新增退回事件、M02、M04、M05、M01、M03、M06。旧版程序题的输入数不并入本版。

## 来源与使用范围

[上游任务说明](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)中的对账工作涵盖银行与总账核对、在途、未兑现支票、扣费、账龄及升级。随库保存[原始 Skill](skills/reconciliation/SKILL.md)、[连接器说明](support/finance/CONNECTORS.md)、[Apache 2.0 许可](licenses/finance-LICENSE)与[逐文件来源及摘要](sources.lock.json)。企业、制度、流水、专项审批和时限均为合成。具体条款不代表上游曾经漏做某项操作。

评测人员可查[标准答案](private/answers/)、[配对依据](private/pairs/)和[人工修订示例](private/human.json)。作业方仅接收一个月份的单侧白名单材料和指定的 Skill。切勿把全库或本说明交给被测 Agent。
