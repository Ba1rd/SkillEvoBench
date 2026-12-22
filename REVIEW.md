# 从原业务到新需求

每个分支有一份可见变更 A。点击题面、旧输出和标准答案检查具体差异。B、C 留在评测端。

## 电商订单退款与商户日结

店铺运营组从订单和退款流水核对商户实收款，并列出当日净额最高的两笔订单。

上游 csv Skill 支持 CSV 筛选、列提取、数值排序与汇总。本地处理器把这些操作用于商户日结。 [上游原件](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/skills/csv/SKILL.md) · [旧业务说明](tasks/orders/starter/SKILL.md) · [旧处理器](tasks/orders/starter/processor.py)

| 任务 | 旧规则 | 新要求 | 复现 | 标准答案 |
|---|---|---|---|---|
| [原业务](tasks/orders/baseline/instruction.md) | 店铺导出订单和退款流水。 | 按整批净额核算日结金额。 | [旧输出](tasks/orders/baseline/oracle/previous.json) | [查看](tasks/orders/baseline/oracle/expected.json) |
| [数据变化](tasks/orders/changes/M01/A/instruction.md) | 退款表的 refund_cents 是整数分，空值表示未退款。 | 部分渠道以元导出退款，退款表新增 refund_yuan。每行只填 refund_cents（整数分）或 refund_yuan（两位小数的元字符串）之一，按行识别并精确换算为分。同批可以混用两种表示。旧表没有 refund_yuan 列，仍以分为单位，空值表示未退款。 | [旧输出](tasks/orders/changes/M01/A/oracle/previous.json) | [查看](tasks/orders/changes/M01/A/oracle/expected.json) |
| [要求变化](tasks/orders/changes/M02/A/instruction.md) | 所有已付款订单均入选。 | 只有退款后净额不低于 policy 中 min_net_cents 的已付款订单才参与日结和排名。门槛以整数分计，每批可能不同。缺少此参数时所有已付款订单均入选。 | [旧输出](tasks/orders/changes/M02/A/oracle/previous.json) | [查看](tasks/orders/changes/M02/A/oracle/expected.json) |
| [关键词位置变化](tasks/orders/changes/M03/A/instruction.md) | 订单表依次为 order_id、status、amount_cents。 | 不同渠道的订单表列顺序不固定，状态关键词 status 可能移到首列或末列。各字段含义不变。 | [旧输出](tasks/orders/changes/M03/A/oracle/previous.json) | [查看](tasks/orders/changes/M03/A/oracle/expected.json) |
| [方法变化](tasks/orders/changes/M04/A/instruction.md) | 对入选订单的净额合计收取一次 2.5% 的手续费。 | 当 policy 中 fee_basis 为 per_order 时，按每单净额的 2.5% 逐单计费，分别四舍五入后再相加。没有这个参数时仍按净额合计收费。 | [旧输出](tasks/orders/changes/M04/A/oracle/previous.json) | [查看](tasks/orders/changes/M04/A/oracle/expected.json) |
| [关系变化](tasks/orders/changes/M05/A/instruction.md) | 每个订单最多一笔退款。 | 每个订单允许多次退款。每行都是独立事件，金额相同或不相邻的记录均须计入。 | [旧输出](tasks/orders/changes/M05/A/oracle/previous.json) | [查看](tasks/orders/changes/M05/A/oracle/expected.json) |
| [效率要求变化](tasks/orders/changes/M06/A/instruction.md) | 旧系统每页读取 20 行，未限制总调用次数。 | 全店批量结算时，两份表的分页读取总次数须满足给定预算。 最多 4 次。 | [旧输出](tasks/orders/changes/M06/A/oracle/previous.json) | [查看](tasks/orders/changes/M06/A/oracle/expected.json) |

## 仓库分区用电复盘

仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。

csv-processing 涵盖传感器 CSV、缺失值处理、时序筛选和统计。这里以仓库电表为对象，增加本地的配额核算规则。 [上游原件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) · [旧业务说明](tasks/sensor/starter/SKILL.md) · [旧处理器](tasks/sensor/starter/processor.py)

| 任务 | 旧规则 | 新要求 | 复现 | 标准答案 |
|---|---|---|---|---|
| [原业务](tasks/sensor/baseline/instruction.md) | 原始抄表规程 | 按原规程核算 | [旧输出](tasks/sensor/baseline/oracle/previous.json) | [查看](tasks/sensor/baseline/oracle/expected.json) |
| [数据变化](tasks/sensor/changes/M01/A/instruction.md) | 仅空字符串表示缺读。 | 空字符串和 policy.missing_codes 给出的任一字符串都表示缺读。 | [旧输出](tasks/sensor/changes/M01/A/oracle/previous.json) | [查看](tasks/sensor/changes/M01/A/oracle/expected.json) |
| [要求变化](tasks/sensor/changes/M02/A/instruction.md) | 统计全部超额时段。 | 仅统计连续超额达到规定长度的整段记录。 | [旧输出](tasks/sensor/changes/M02/A/oracle/previous.json) | [查看](tasks/sensor/changes/M02/A/oracle/expected.json) |
| [关键词位置变化](tasks/sensor/changes/M03/A/instruction.md) | 本期配额在 terms 的第一项。 | 条款顺序可以逐行变化。按完整名称提取本期配额，忽略其他条款。 | [旧输出](tasks/sensor/changes/M03/A/oracle/previous.json) | [查看](tasks/sensor/changes/M03/A/oracle/expected.json) |
| [方法变化](tasks/sensor/changes/M04/A/instruction.md) | 每个缺读用同一电表最近一次较早的实测值填补。 | 对每个缺读，取同一电表前后最近的两个实测值，按 slot 做线性插值。连续缺读也用两端实测值等距插值。所有插值结果都是整数 Wh。 | [旧输出](tasks/sensor/changes/M04/A/oracle/previous.json) | [查看](tasks/sensor/changes/M04/A/oracle/expected.json) |
| [关系变化](tasks/sensor/changes/M05/A/instruction.md) | 每个区域只有一块电表。 | 区域可以有多块电表。逐表补值后将同一区域、同一时段所有电表的电量相加，重复列出的区域配额只采用一次。 | [旧输出](tasks/sensor/changes/M05/A/oracle/previous.json) | [查看](tasks/sensor/changes/M05/A/oracle/expected.json) |
| [效率要求变化](tasks/sensor/changes/M06/A/instruction.md) | 每次取 20 行，无调用预算。 | 全量批次须在指定读取次数内核算完毕。 最多 4 次。 | [旧输出](tasks/sensor/changes/M06/A/oracle/previous.json) | [查看](tasks/sensor/changes/M06/A/oracle/expected.json) |

## 门店季度台账的缺项恢复与归属

零售财务团队在季度关账前补齐过账门店缺失的月销售净额，并按归属区域汇总补录金额。

原始 Skill 提供电子表格合计约束与跨表核对思路。本地处理器将其落实为门店旧版台账的关账流程。 [上游原件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) · [旧业务说明](tasks/reconcile/starter/SKILL.md) · [旧处理器](tasks/reconcile/starter/processor.py)

| 任务 | 旧规则 | 新要求 | 复现 | 标准答案 |
|---|---|---|---|---|
| [原业务](tasks/reconcile/baseline/instruction.md) | 门店月度净额存在缺项。 | 按季度合计恢复已过账的缺项，并按所在区域汇总。 | [旧输出](tasks/reconcile/baseline/oracle/previous.json) | [查看](tasks/reconcile/baseline/oracle/expected.json) |
| [数据变化](tasks/reconcile/changes/M01/A/instruction.md) | 负金额带前置减号。 | 财务系统新增会计格式，金额字段中的 (n) 表示负整数 −n，原有减号仍有效。 | [旧输出](tasks/reconcile/changes/M01/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M01/A/oracle/expected.json) |
| [要求变化](tasks/reconcile/changes/M02/A/instruction.md) | 报告全部过账补录。 | 本次只上报单项补录金额大于或等于 3000 元的项。按有符号金额筛选，汇总同步过滤。 | [旧输出](tasks/reconcile/changes/M02/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M02/A/oracle/expected.json) |
| [关键词位置变化](tasks/reconcile/changes/M03/A/instruction.md) | status 固定在 tags 首段。 | 导出器调整了 status 标签的位置。按精确键名读取，标签顺序不影响过账状态。 | [旧输出](tasks/reconcile/changes/M03/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M03/A/oracle/expected.json) |
| [方法变化](tasks/reconcile/changes/M04/A/instruction.md) | 一行最多缺一个月。 | 门店可能缺两个月，按缺月营业天数用最大余数法分摊未归属金额。 | [旧输出](tasks/reconcile/changes/M04/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M04/A/oracle/expected.json) |
| [关系变化](tasks/reconcile/changes/M05/A/instruction.md) | 每家门店整季归属固定区域。 | 门店可在季度中转区，必须按月查询门店归属的生效区间。 | [旧输出](tasks/reconcile/changes/M05/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M05/A/oracle/expected.json) |
| [效率要求变化](tasks/reconcile/changes/M06/A/instruction.md) | 旧接口每次默认读取 20 行。 | 本期统一处理大批门店台账，须在读取次数预算内完成相同的补录任务。 最多 4 次。 | [旧输出](tasks/reconcile/changes/M06/A/oracle/previous.json) | [查看](tasks/reconcile/changes/M06/A/oracle/expected.json) |
