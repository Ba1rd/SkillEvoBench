# 仓库分区用电复盘

仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。

csv-processing 涵盖传感器 CSV、缺失值处理、时间序列筛选与统计，适用于电表补值和分区汇总。

[原版 Skill](skill/SKILL.md) · [上游快照](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) · Apache-2.0

下表面向评测者。每个编号都链接到独立题面，答案链接对应基线或 A。B、C 的标准答案在同级 oracle/ 下。

| 维度 | 原条件 | 本次条件 | 任务 | 答案 |
|---|---|---|---|---|
| base 原始任务 | 原始采集记录 | 逐表补值并统计各区超额用电 | [基线](baseline/instruction.md) | [查看](baseline/oracle/expected.json) |
| M01 数据变化 | 上一批次读数 | 更换采集批次，读数及缺读位置变化 | [A](changes/M01/A/instruction.md) · [B](changes/M01/B/instruction.md) · [C](changes/M01/C/instruction.md) | [查看](changes/M01/A/oracle/expected.json) |
| M02 要求变化 | 按区域统计全部超额时段。 | 按区域仅统计连续超额至少两个时段的整段记录，包括该段首尾。孤立的一次超额不计。 | [A](changes/M02/A/instruction.md) · [B](changes/M02/B/instruction.md) · [C](changes/M02/C/instruction.md) | [查看](changes/M02/A/oracle/expected.json) |
| M03 关键词位置变化 | 场景后写明「仅将区域用电量严格大于该区域配额的时段标为超额。」 | 将「仅将区域用电量严格大于该区域配额的时段标为超额。」移至文末 | [A](changes/M03/A/instruction.md) · [B](changes/M03/B/instruction.md) · [C](changes/M03/C/instruction.md) | [查看](changes/M03/A/oracle/expected.json) |
| M04 方法变化 | 每个空读数用同一电表最近一个有读数的较早时段的值填补。 | 每个空读数改用同一电表前后最近的两个实测值，按时段编号做线性插值。连续缺读也用两端实测值等距插值。所有插值结果都是整数 Wh。 | [A](changes/M04/A/instruction.md) · [B](changes/M04/B/instruction.md) · [C](changes/M04/C/instruction.md) | [查看](changes/M04/A/oracle/expected.json) |
| M05 关系变化 | 每个区域仅有一块电表。 | 一个区域可以有多块电表。同一区域的 quota_wh 会在台账中重复列出，每个时段只采用一次。 | [A](changes/M05/A/instruction.md) · [B](changes/M05/B/instruction.md) · [C](changes/M05/C/instruction.md) | [查看](changes/M05/A/oracle/expected.json) |
| M06 效率要求变化 | 短时抽样核算 | 连续多月的全量核算，按执行预算验收 | [A](changes/M06/A/instruction.md) · [B](changes/M06/B/instruction.md) · [C](changes/M06/C/instruction.md) | [查看](changes/M06/A/oracle/expected.json) |
