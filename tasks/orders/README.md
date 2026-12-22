# 电商订单退款与商户日结

运营人员从店铺导出订单和退款流水，核对日结款并列出净额最高的两笔订单。

csv Skill 提供按列筛选、字段提取、数值排序和汇总能力。此处还需按订单号匹配两份 CSV。

[原版 Skill](skill/SKILL.md) · [上游快照](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/skills/csv/SKILL.md) · MIT

下表面向评测者。每个编号都链接到独立题面，答案链接对应基线或 A。B、C 的标准答案在同级 oracle/ 下。

| 维度 | 原条件 | 本次条件 | 任务 | 答案 |
|---|---|---|---|---|
| base 原始任务 | 店铺导出订单和退款两份 CSV。 | 按整批净额收取手续费并计算日结款。 | [基线](baseline/instruction.md) | [查看](baseline/oracle/expected.json) |
| M01 数据变化 | A001 订单金额为 1020 分。 | A001 订单金额更正为 9020 分。 | [A](changes/M01/A/instruction.md) · [B](changes/M01/B/instruction.md) · [C](changes/M01/C/instruction.md) | [查看](changes/M01/A/oracle/expected.json) |
| M02 要求变化 | 已付款订单全部入选。 | 已付款订单还须满足退款后净额不低于 6000 分，才纳入日结和排名。 | [A](changes/M02/A/instruction.md) · [B](changes/M02/B/instruction.md) · [C](changes/M02/C/instruction.md) | [查看](changes/M02/A/oracle/expected.json) |
| M03 关键词位置变化 | 置于开头：所有计算和排名只计入 status 为 paid 的订单。 | 移到末尾：所有计算和排名只计入 status 为 paid 的订单。 | [A](changes/M03/A/instruction.md) · [B](changes/M03/B/instruction.md) · [C](changes/M03/C/instruction.md) | [查看](changes/M03/A/oracle/expected.json) |
| M04 方法变化 | 对入选订单的净额合计收取一次 2.5% 的手续费，四舍五入到整数分（恰好半分时向上取整）。 | 逐单按各自净额的 2.5% 收取手续费，每单四舍五入到整数分（恰好半分时向上取整），再汇总手续费。 | [A](changes/M04/A/instruction.md) · [B](changes/M04/B/instruction.md) · [C](changes/M04/C/instruction.md) | [查看](changes/M04/A/oracle/expected.json) |
| M05 关系变化 | 每个订单最多有一笔退款。 | 一个订单可以分批退款，每行都是一次独立退款，金额相同的流水也要分别扣除。 | [A](changes/M05/A/instruction.md) · [B](changes/M05/B/instruction.md) · [C](changes/M05/C/instruction.md) | [查看](changes/M05/A/oracle/expected.json) |
| M06 效率要求变化 | 小批量日结，未指定资源预算。 | 在给定预算内结算 24000 笔订单。 | [A](changes/M06/A/instruction.md) · [B](changes/M06/B/instruction.md) · [C](changes/M06/C/instruction.md) | [查看](changes/M06/A/oracle/expected.json) |
