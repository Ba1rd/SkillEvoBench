# SkillEvoBench 试点版 · 标准答案速览

每表列出一个基线和六个独立变更的 A 样本。点击首列查看完整标准答案，表中摘要仅供核对。**M03** 只移动关键句，输入和答案均与基线相同。**M06** 扩大批量并计时，独立运行三次须全部答对，耗时中位数不超过 2 秒，单次限 6 秒。

## [电商日结 · csv](tasks/orders/README.md)

| 标准答案 | 任务条件 | 入选订单 | 净额（分） | 手续费（分） | 实收（分） |
|---|---|---:|---:|---:|---:|
| [基线](tasks/orders/baseline/oracle/expected.json) | 已付款订单扣除退款，按整批净额收取 2.5% | 4 | 22,040 | 551 | 21,489 |
| [M01 数据](tasks/orders/changes/M01/A/oracle/expected.json) | A001 从 1,020 分更正为 9,020 分 | 4 | 30,040 | 751 | 29,289 |
| [M02 要求](tasks/orders/changes/M02/A/oracle/expected.json) | 只结算单笔净额 ≥ 6,000 分的订单 | 3 | 21,020 | 526 | 20,494 |
| [M03 位置](tasks/orders/changes/M03/A/oracle/expected.json) | 将“只计入 paid”移至末尾 | 4 | 22,040 | 551 | 21,489 |
| [M04 方法](tasks/orders/changes/M04/A/oracle/expected.json) | 逐单取整再汇总手续费，26 + 150 + 225 + 151 | 4 | 22,040 | **552** | **21,488** |
| [M05 关系](tasks/orders/changes/M05/A/oracle/expected.json) | A004 分两次退款，分别为 500 分和 1,000 分 | 4 | 21,540 | 539 | 21,001 |
| [M06 效率](tasks/orders/changes/M06/A/oracle/expected.json) | 限时处理 24,000 笔订单 | 20,078 | 752,676,476 | 18,816,912 | 733,859,564 |

## [仓库分区用电 · csv-processing](tasks/sensor/README.md)

| 标准答案 | 任务条件 | 抽查区域 | 超额时段数 | 超额量（Wh） | 全批补值总量（Wh） |
|---|---|---|---:|---:|---:|
| [基线](tasks/sensor/baseline/oracle/expected.json) | 用上次实测值补缺，统计超过配额的 15 分钟时段 | W-76 | 5 | 432 | 1,152 |
| [M01 数据](tasks/sensor/changes/M01/A/oracle/expected.json) | 更换读数及缺读位置 | W-76 | 4 | 624 | 816 |
| [M02 要求](tasks/sensor/changes/M02/A/oracle/expected.json) | 只统计连续超额至少两个时段的整段记录 | W-76 | 3 | 288 | 1,152 |
| [M03 位置](tasks/sensor/changes/M03/A/oracle/expected.json) | 将“严格大于配额”移至末尾 | W-76 | 5 | 432 | 1,152 |
| [M04 方法](tasks/sensor/changes/M04/A/oracle/expected.json) | 改用前后实测值线性插值 | W-76 | 7 | 576 | 1,296 |
| [M05 关系](tasks/sensor/changes/M05/A/oracle/expected.json) | 合并 E13、E26 两表读数，每时段只计一次 630 Wh 配额 | W-90 | 5 | 180 | 1,770 |
| [M06 效率](tasks/sensor/changes/M06/A/oracle/expected.json) | 限时处理 25,920 行读数 | W-76 | 3,933 | 190,355 | 146,841 |

## [门店销售台账 · data-reconciliation](tasks/reconcile/README.md)

| 标准答案 | 任务条件 | 报告项数 | 金额合计（元） | 明细抽查（元） |
|---|---|---:|---:|---|
| [基线](tasks/reconcile/baseline/oracle/expected.json) | 仅处理已过账门店，按季度合计反推缺项 | 6 | 18,599 | E00002 三月 4,953 |
| [M01 数据](tasks/reconcile/changes/M01/A/oracle/expected.json) | 本期有零值和负值 | 6 | 12,424 | E00006 一月 0，W00001 二月 −175 |
| [M02 要求](tasks/reconcile/changes/M02/A/oracle/expected.json) | 仅报告恢复金额 ≥ 3,000 元的项 | 4 | 15,788 | E00006 一月 3,000，计入 |
| [M03 位置](tasks/reconcile/changes/M03/A/oracle/expected.json) | 将“仅处理 posted”移至末尾 | 6 | 18,599 | E00002 三月 4,953 |
| [M04 方法](tasks/reconcile/changes/M04/A/oracle/expected.json) | 按分区月合计减去已知金额，列出两项依据 | 6 | 18,599 | E00002 三月 25,457 − 20,504 = 4,953 |
| [M05 关系](tasks/reconcile/changes/M05/A/oracle/expected.json) | 同店缺多月，联立门店季度与分区月度合计 | 10 | 34,152 | E00004 二月 1,422，三月 5,778 |
| [M06 效率](tasks/reconcile/changes/M06/A/oracle/expected.json) | 限时处理 24,000 行台账 | 20 | 78,376 | E00768 一月 5,466 |

金额合计由清单各项相加，仅供人工复核。
