# 航天预算工作簿的缺项恢复与增长分析

请提交 UTF-8 编码的 result.json，仅含下述结果对象。整数用 JSON 整数表示，数组按题意排列，对象字段顺序不限。

请为航天项目办公室整理 space_budget_incomplete.xlsx 的回填清单，补齐 FY2019 至 FY2024 的预算和分析表。金额以千美元计。

Budget 每个 project 缺一笔预算，标记为“???”。各表用项目编号和财年表头对应。

Controls 每个项目有一条核对记录。six_year_sum 表示六年总预算，yoy_percent 表示缺项财年相对前一财年的同比变动百分数（如 -10 表示减少 10%）。记录均为精确值。

Assignments 记录各项目每年的领域归属。Growth Analysis 的 B2 至 B7 是 A 列对应财年的领域预算总额。

Growth Analysis 各财年的汇总只计入该财年归属 Science 的项目。

B8 需要填入 Science 在 FY2019 至 FY2024（含首尾）的年均预算，取算术平均。以千美元的十分之一为单位报告整数，例 12.3 千美元记为 123。所有计算均保留完整精度，只在最终填入 B8 时四舍五入，恰好一半时远离零。

请返回仅含 budget 和 growth 的对象。budget 是对象，每个缺项的键为 project 与财年用 / 连接的字符串（如 PX/FY2022），值为应补的整数金额。growth 是对象，键为 B2 至 B8 的单元格地址，值为对应整数。
