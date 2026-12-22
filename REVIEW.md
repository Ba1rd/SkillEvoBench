# 三个上游 Skill 与十八组变更

点任务名查看 A 的完整题面。B、C 为另外两批数据。最后一列给出 A 的标准答案。

## 电商订单退款与商户日结

店铺运营组要核对当天的商户实收款，并找出退款后净额最高的两笔订单。

[csv](skills/csv/SKILL.md) · [上游文件](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/skills/csv/SKILL.md) · MIT

Vercel 的 csv Skill 提供 filter.sh 按状态筛选、select.sh 提取订单号与金额、sort.sh 对算好的净额做数值排序。两表关联、手续费和同额排名规则由本任务给出。

| 任务 | 场景原条件 | 当前需求 | 留出题 | 答案 |
|---|---|---|---|---|
| [原任务](tasks/orders-base/instruction.md) | 店铺导出订单与退款流水。 | 核算商户实收并给出两笔净额最高的订单。 | [B](tasks/orders-base-B/instruction.md) · [C](tasks/orders-base-C/instruction.md) | [查看](tasks/orders-base/oracle/expected.json) |
| [数据变化](tasks/orders-M01-A/instruction.md) | 每次退款的金额记在 refund_cents 列，单位为分。 | 各渠道的退款单位有区别，每条流水只填一个金额字段。refund_cents 是整数分，refund_yuan 是保留两位小数的元金额。请逐行识别单位，按 1 元等于 100 分换算。 | [B](tasks/orders-M01-B/instruction.md) · [C](tasks/orders-M01-C/instruction.md) | [查看](tasks/orders-M01-A/oracle/expected.json) |
| [要求变化](tasks/orders-M02-A/instruction.md) | 所有已付款订单都参与结算和排名。 | 本次只结算退款后净额不低于 6000 分的已付款订单，排名也仅限这些订单。 | [B](tasks/orders-M02-B/instruction.md) · [C](tasks/orders-M02-C/instruction.md) | [查看](tasks/orders-M02-A/oracle/expected.json) |
| [关键词位置变化](tasks/orders-M03-A/instruction.md) | 订单表中 status 位于第 2 列。 | 订单表中 status 移至第 3 列，字段含义与交易数据均不变。 | [B](tasks/orders-M03-B/instruction.md) · [C](tasks/orders-M03-C/instruction.md) | [查看](tasks/orders-M03-A/oracle/expected.json) |
| [方法变化](tasks/orders-M04-A/instruction.md) | 先把入选订单的净额相加，再按合计的 2.5% 收一次手续费。 | 按每笔入选订单净额的 2.5% 分别收取手续费，先逐单取整，再把各单手续费相加。 | [B](tasks/orders-M04-B/instruction.md) · [C](tasks/orders-M04-C/instruction.md) | [查看](tasks/orders-M04-A/oracle/expected.json) |
| [关系变化](tasks/orders-M05-A/instruction.md) | 每笔订单最多有一条退款记录。 | 一笔订单可能分多次退款。退款表每行都是独立流水，同一订单的记录即使金额相同也要分别扣除。 | [B](tasks/orders-M05-B/instruction.md) · [C](tasks/orders-M05-C/instruction.md) | [查看](tasks/orders-M05-A/oracle/expected.json) |
| [效率要求变化](tasks/orders-M06-A/instruction.md) | 小批量日结，无额外时限。 | 限时核算全部 24000 笔订单与配套退款流水。本批需在 120 秒内交付。从收到任务和数据开始计时，至提交结果为止。 | [B](tasks/orders-M06-B/instruction.md) · [C](tasks/orders-M06-C/instruction.md) | [查看](tasks/orders-M06-A/oracle/expected.json) |

## 仓库分区用电复盘

仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。

[csv-processing](skills/csv-processing/SKILL.md) · [上游文件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) · Apache-2.0

csv-processing 涵盖传感器 CSV、缺失值处理、时序筛选和统计。这里以仓库电表为对象，增加本地的配额核算规则。

| 任务 | 场景原条件 | 当前需求 | 留出题 | 答案 |
|---|---|---|---|---|
| [原任务](tasks/sensor-base/instruction.md) | 原始抄表规程 | 按区域统计超额时段、超出量和补入电量。 | [B](tasks/sensor-base-B/instruction.md) · [C](tasks/sensor-base-C/instruction.md) | [查看](tasks/sensor-base/oracle/expected.json) |
| [数据变化](tasks/sensor-M01-A/instruction.md) | 仅空字符串表示缺读。 | 除了空字段，读数为 -999 时也视为缺读。 | [B](tasks/sensor-M01-B/instruction.md) · [C](tasks/sensor-M01-C/instruction.md) | [查看](tasks/sensor-M01-A/oracle/expected.json) |
| [要求变化](tasks/sensor-M02-A/instruction.md) | 统计全部超额时段。 | 只统计连续超额至少 2 个时段的整段记录，包括该段首尾。一旦未超额，该段即结束。 | [B](tasks/sensor-M02-B/instruction.md) · [C](tasks/sensor-M02-C/instruction.md) | [查看](tasks/sensor-M02-A/oracle/expected.json) |
| [关键词位置变化](tasks/sensor-M03-A/instruction.md) | 本期配额在 terms 的第一项。 | 条款顺序可以逐行变化。按完整名称提取本期配额，忽略其他条款。 | [B](tasks/sensor-M03-B/instruction.md) · [C](tasks/sensor-M03-C/instruction.md) | [查看](tasks/sensor-M03-A/oracle/expected.json) |
| [方法变化](tasks/sensor-M04-A/instruction.md) | 每个缺读用同一电表最近一次较早的实测值填补。 | 对每个缺读，取同一电表前后最近的两个实测值，按 slot 做线性插值。连续缺读也用两端实测值等距插值。所有插值结果都是整数 Wh。 | [B](tasks/sensor-M04-B/instruction.md) · [C](tasks/sensor-M04-C/instruction.md) | [查看](tasks/sensor-M04-A/oracle/expected.json) |
| [关系变化](tasks/sensor-M05-A/instruction.md) | 每个区域只有一块电表。 | 区域可以有多块电表。逐表补值后将同一区域、同一时段所有电表的电量相加，重复列出的区域配额只采用一次。 | [B](tasks/sensor-M05-B/instruction.md) · [C](tasks/sensor-M05-C/instruction.md) | [查看](tasks/sensor-M05-A/oracle/expected.json) |
| [效率要求变化](tasks/sensor-M06-A/instruction.md) | 短时段核算 | 这次要一次核完 90 天的全部记录，统计口径不变。本批需在 120 秒内交付。从收到任务和数据开始计时，至提交结果为止。 | [B](tasks/sensor-M06-B/instruction.md) · [C](tasks/sensor-M06-C/instruction.md) | [查看](tasks/sensor-M06-A/oracle/expected.json) |

## 门店季度台账的缺项恢复与归属

零售财务团队在季度关账前补齐已过账门店的月销售净额，并按归属区域汇总补录金额。

[data-reconciliation](skills/data-reconciliation/SKILL.md) · [上游文件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) · Apache-2.0

门店月净额与季度合计构成行约束，区域归属和分摊规则引入跨表核对及比例分配。

| 任务 | 场景原条件 | 当前需求 | 留出题 | 答案 |
|---|---|---|---|---|
| [原任务](tasks/reconcile-base/instruction.md) | 门店月度净额存在缺项。 | 按季度合计恢复已过账的缺项，并按所在区域汇总。 | [B](tasks/reconcile-base-B/instruction.md) · [C](tasks/reconcile-base-C/instruction.md) | [查看](tasks/reconcile-base/oracle/expected.json) |
| [数据变化](tasks/reconcile-M01-A/instruction.md) | 负金额带前置减号。 | 引入会计括号记负数，保留原有负号写法和负季度合计。 | [B](tasks/reconcile-M01-B/instruction.md) · [C](tasks/reconcile-M01-C/instruction.md) | [查看](tasks/reconcile-M01-A/oracle/expected.json) |
| [要求变化](tasks/reconcile-M02-A/instruction.md) | 报告全部过账补录。 | 只上报单项补录金额达到 3000 元的项，汇总同步过滤。 | [B](tasks/reconcile-M02-B/instruction.md) · [C](tasks/reconcile-M02-C/instruction.md) | [查看](tasks/reconcile-M02-A/oracle/expected.json) |
| [关键词位置变化](tasks/reconcile-M03-A/instruction.md) | status 位于 tags 首段。 | 将相同的 status 标签移至中间或末尾，其余标签的相对顺序不变。 | [B](tasks/reconcile-M03-B/instruction.md) · [C](tasks/reconcile-M03-C/instruction.md) | [查看](tasks/reconcile-M03-A/oracle/expected.json) |
| [方法变化](tasks/reconcile-M04-A/instruction.md) | 一行最多缺一个月。 | 门店可能缺两个月，按缺月营业天数用最大余数法分摊未归属金额。 | [B](tasks/reconcile-M04-B/instruction.md) · [C](tasks/reconcile-M04-C/instruction.md) | [查看](tasks/reconcile-M04-A/oracle/expected.json) |
| [关系变化](tasks/reconcile-M05-A/instruction.md) | 每家门店整季归属固定区域。 | 门店可在季度中转区，必须按月查询门店归属的生效区间。 | [B](tasks/reconcile-M05-B/instruction.md) · [C](tasks/reconcile-M05-C/instruction.md) | [查看](tasks/reconcile-M05-A/oracle/expected.json) |
| [效率要求变化](tasks/reconcile-M06-A/instruction.md) | 常规规模的台账按行还原。 | 在交付时限内核对全量 24000 家门店的台账。本批需在 120 秒内交付。从收到任务和数据开始计时，至提交结果为止。 | [B](tasks/reconcile-M06-B/instruction.md) · [C](tasks/reconcile-M06-C/instruction.md) | [查看](tasks/reconcile-M06-A/oracle/expected.json) |
