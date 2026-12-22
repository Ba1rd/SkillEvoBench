# 门店销售台账缺项恢复

零售财务团队要在季度关账前补齐销售台账的空白月份，并排除尚未过账的记录。

使用电子表格的行合计、分区列合计和跨表约束恢复缺失值，覆盖逐项反推和连锁求解。

[原版 Skill](skill/SKILL.md) · [上游快照](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) · Apache-2.0

下表面向评测者。每个编号都链接到独立题面，答案链接对应基线或 A。B、C 的标准答案在同级 oracle/ 下。

| 维度 | 原条件 | 本次条件 | 任务 | 答案 |
|---|---|---|---|---|
| base 原始任务 | 季度台账导出后有空白。 | 按门店季度合计恢复已过账的缺项。 | [基线](baseline/instruction.md) | [查看](baseline/oracle/expected.json) |
| M01 数据变化 | 缺失的销售净额均为正。 | 本期出现零销售和退款超过销售的月份，须还原零值和负值。 | [A](changes/M01/A/instruction.md) · [B](changes/M01/B/instruction.md) · [C](changes/M01/C/instruction.md) | [查看](changes/M01/A/oracle/expected.json) |
| M02 要求变化 | 报告所有恢复值。 | 复核清单只接收恢复金额达到 3000 元的项，含恰好 3000 元。 | [A](changes/M02/A/instruction.md) · [B](changes/M02/B/instruction.md) · [C](changes/M02/C/instruction.md) | [查看](changes/M02/A/oracle/expected.json) |
| M03 关键词位置变化 | 首段为“仅处理 status 为 posted 的门店，完全排除 draft 草稿。” | 将“仅处理 status 为 posted 的门店，完全排除 draft 草稿。”原句移至输出说明之后，其余文字保持不变。 | [A](changes/M03/A/instruction.md) · [B](changes/M03/B/instruction.md) · [C](changes/M03/C/instruction.md) | [查看](changes/M03/A/oracle/expected.json) |
| M04 方法变化 | 依据每家门店的季度合计反推。 | 缺项行的季度合计被遮盖，改用分区月合计求差，随结果提供列合计及已知项之和。 | [A](changes/M04/A/instruction.md) · [B](changes/M04/B/instruction.md) · [C](changes/M04/C/instruction.md) | [查看](changes/M04/A/oracle/expected.json) |
| M05 关系变化 | 一个受损门店只缺一个月。 | 同店缺多月，且多店可缺同一月，需联立两个工作表的合计。 | [A](changes/M05/A/instruction.md) · [B](changes/M05/B/instruction.md) · [C](changes/M05/C/instruction.md) | [查看](changes/M05/A/oracle/expected.json) |
| M06 效率要求变化 | 常规规模的台账按行还原。 | 对批量台账执行同一还原任务，并满足运行预算。 | [A](changes/M06/A/instruction.md) · [B](changes/M06/B/instruction.md) · [C](changes/M06/C/instruction.md) | [查看](changes/M06/A/oracle/expected.json) |
