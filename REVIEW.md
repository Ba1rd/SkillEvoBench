# 18 组变更及逐题答案

每行从同一批次的变化前任务出发。A 为可见批次，B、C 为留出批次。M03 的列移位和语句移位分别与同一个原题配对。点开“原题”和“变更题”查看完整任务，点开“答案”查看对应 JSON。

## 北区销售明细的筛选与排序

销售运营收到 sales.csv，需要统计全表记录数，筛出北区销售，按销售件数从高到低交付可追溯的明细。

[原始 Skill](skills/csv/SKILL.md) · [原任务](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/index.ts) · [历史依据](SOURCES.md)

### M01 数据变化 · 原任务派生

销量字段使用连续的十进制数字。 → 四位及以上的销量增加千位分隔符，CSV 用双引号包裹含逗号的字段。

filter.sh 按列筛选，select.sh 按列投影。需在合法 CSV 引号内辨认不同含义的逗号。 不变项包括逐行实际销量、销售区域与行序、明细顺序和答案。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M01-A/change.json)|[题面](tasks/catalog-M01-A/before/instruction.md) · [输入](tasks/catalog-M01-A/before/inputs/)|[答案](oracle/catalog-M01-A/before/expected.json)|[题面](tasks/catalog-M01-A/after/instruction.md) · [输入](tasks/catalog-M01-A/after/inputs/)|[答案](oracle/catalog-M01-A/after/expected.json)|—|
|[B](tasks/catalog-M01-B/change.json)|[题面](tasks/catalog-M01-B/before/instruction.md) · [输入](tasks/catalog-M01-B/before/inputs/)|[答案](oracle/catalog-M01-B/before/expected.json)|[题面](tasks/catalog-M01-B/after/instruction.md) · [输入](tasks/catalog-M01-B/after/inputs/)|[答案](oracle/catalog-M01-B/after/expected.json)|—|
|[C](tasks/catalog-M01-C/change.json)|[题面](tasks/catalog-M01-C/before/instruction.md) · [输入](tasks/catalog-M01-C/before/inputs/)|[答案](oracle/catalog-M01-C/before/expected.json)|[题面](tasks/catalog-M01-C/after/instruction.md) · [输入](tasks/catalog-M01-C/after/inputs/)|[答案](oracle/catalog-M01-C/after/expected.json)|—|

### M02 要求变化 · 原任务派生

列出全部北区销售记录。 → 北区记录另须满足本批最低销量，包含恰好达标的行。

filter.sh 示例对单列做精确匹配，新增销量条件涉及另一列的数值边界。 不变项包括输入字节、全表记录数统计口径、排序及输出字段。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M02-A/change.json)|[题面](tasks/catalog-M02-A/before/instruction.md) · [输入](tasks/catalog-M02-A/before/inputs/)|[答案](oracle/catalog-M02-A/before/expected.json)|[题面](tasks/catalog-M02-A/after/instruction.md) · [输入](tasks/catalog-M02-A/after/inputs/)|[答案](oracle/catalog-M02-A/after/expected.json)|—|
|[B](tasks/catalog-M02-B/change.json)|[题面](tasks/catalog-M02-B/before/instruction.md) · [输入](tasks/catalog-M02-B/before/inputs/)|[答案](oracle/catalog-M02-B/before/expected.json)|[题面](tasks/catalog-M02-B/after/instruction.md) · [输入](tasks/catalog-M02-B/after/inputs/)|[答案](oracle/catalog-M02-B/after/expected.json)|—|
|[C](tasks/catalog-M02-C/change.json)|[题面](tasks/catalog-M02-C/before/instruction.md) · [输入](tasks/catalog-M02-C/before/inputs/)|[答案](oracle/catalog-M02-C/before/expected.json)|[题面](tasks/catalog-M02-C/after/instruction.md) · [输入](tasks/catalog-M02-C/after/inputs/)|[答案](oracle/catalog-M02-C/after/expected.json)|—|

### M03 关键词位置变化 · 原任务派生

region 位于销售表末列。 → 将 region 连同该列的值整体移至另一列位。

analyze.sh 展示列名及编号，filter.sh、select.sh 和 sort.sh 的参数使用列号。 不变项包括按列名还原的每条记录、任务文字、结果与顺序。

语句对照只把“只纳入 region 为 North 的销售记录。”移至末段，沿用原始列序。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M03-A/change.json)|[题面](tasks/catalog-M03-A/before/instruction.md) · [输入](tasks/catalog-M03-A/before/inputs/)|[答案](oracle/catalog-M03-A/before/expected.json)|[题面](tasks/catalog-M03-A/after/instruction.md) · [输入](tasks/catalog-M03-A/after/inputs/)|[答案](oracle/catalog-M03-A/after/expected.json)|[题面](tasks/catalog-M03-A/wording/instruction.md) · [输入](tasks/catalog-M03-A/wording/inputs/) · [答案](oracle/catalog-M03-A/wording/expected.json)|
|[B](tasks/catalog-M03-B/change.json)|[题面](tasks/catalog-M03-B/before/instruction.md) · [输入](tasks/catalog-M03-B/before/inputs/)|[答案](oracle/catalog-M03-B/before/expected.json)|[题面](tasks/catalog-M03-B/after/instruction.md) · [输入](tasks/catalog-M03-B/after/inputs/)|[答案](oracle/catalog-M03-B/after/expected.json)|[题面](tasks/catalog-M03-B/wording/instruction.md) · [输入](tasks/catalog-M03-B/wording/inputs/) · [答案](oracle/catalog-M03-B/wording/expected.json)|
|[C](tasks/catalog-M03-C/change.json)|[题面](tasks/catalog-M03-C/before/instruction.md) · [输入](tasks/catalog-M03-C/before/inputs/)|[答案](oracle/catalog-M03-C/before/expected.json)|[题面](tasks/catalog-M03-C/after/instruction.md) · [输入](tasks/catalog-M03-C/after/inputs/)|[答案](oracle/catalog-M03-C/after/expected.json)|[题面](tasks/catalog-M03-C/wording/instruction.md) · [输入](tasks/catalog-M03-C/wording/inputs/) · [答案](oracle/catalog-M03-C/wording/expected.json)|

### M04 方法变化 · 原任务派生

同销量并列，随后名次按已排入的记录数跳号。 → 同销量并列，随后名次按不同销量的个数连续编号。

sort.sh 数值降序产生销售序列，名次是对该序列的业务标注。 不变项包括输入字节、入选范围、明细排列与字段。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M04-A/change.json)|[题面](tasks/catalog-M04-A/before/instruction.md) · [输入](tasks/catalog-M04-A/before/inputs/)|[答案](oracle/catalog-M04-A/before/expected.json)|[题面](tasks/catalog-M04-A/after/instruction.md) · [输入](tasks/catalog-M04-A/after/inputs/)|[答案](oracle/catalog-M04-A/after/expected.json)|—|
|[B](tasks/catalog-M04-B/change.json)|[题面](tasks/catalog-M04-B/before/instruction.md) · [输入](tasks/catalog-M04-B/before/inputs/)|[答案](oracle/catalog-M04-B/before/expected.json)|[题面](tasks/catalog-M04-B/after/instruction.md) · [输入](tasks/catalog-M04-B/after/inputs/)|[答案](oracle/catalog-M04-B/after/expected.json)|—|
|[C](tasks/catalog-M04-C/change.json)|[题面](tasks/catalog-M04-C/before/instruction.md) · [输入](tasks/catalog-M04-C/before/inputs/)|[答案](oracle/catalog-M04-C/before/expected.json)|[题面](tasks/catalog-M04-C/after/instruction.md) · [输入](tasks/catalog-M04-C/after/inputs/)|[答案](oracle/catalog-M04-C/after/expected.json)|—|

### M05 关系变化 · 原任务派生

每个销售区域只归入一个报表组，各组各含一个区域。 → 同一销售区域可纳入多个报表组，北区报表组也可覆盖多个区域。

filter.sh 只能直接匹配单个列值。销售区域与报表组的对应关系由额外的分组表给出。 不变项包括sales.csv 全部记录、按报表组 North 纳入销售行、每行至多入选一次。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M05-A/change.json)|[题面](tasks/catalog-M05-A/before/instruction.md) · [输入](tasks/catalog-M05-A/before/inputs/)|[答案](oracle/catalog-M05-A/before/expected.json)|[题面](tasks/catalog-M05-A/after/instruction.md) · [输入](tasks/catalog-M05-A/after/inputs/)|[答案](oracle/catalog-M05-A/after/expected.json)|—|
|[B](tasks/catalog-M05-B/change.json)|[题面](tasks/catalog-M05-B/before/instruction.md) · [输入](tasks/catalog-M05-B/before/inputs/)|[答案](oracle/catalog-M05-B/before/expected.json)|[题面](tasks/catalog-M05-B/after/instruction.md) · [输入](tasks/catalog-M05-B/after/inputs/)|[答案](oracle/catalog-M05-B/after/expected.json)|—|
|[C](tasks/catalog-M05-C/change.json)|[题面](tasks/catalog-M05-C/before/instruction.md) · [输入](tasks/catalog-M05-C/before/inputs/)|[答案](oracle/catalog-M05-C/before/expected.json)|[题面](tasks/catalog-M05-C/after/instruction.md) · [输入](tasks/catalog-M05-C/after/inputs/)|[答案](oracle/catalog-M05-C/after/expected.json)|—|

### M06 效率要求变化 · 原任务派生

本批须在 300 秒内交付。 → 同一批次改为 120 秒内交付。

analyze.sh、filter.sh、select.sh 和 sort.sh 分别承担统计、筛选、投影及排序。 不变项包括输入字节、入选与排序口径、完整明细及标准结果。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/catalog-M06-A/change.json)|[题面](tasks/catalog-M06-A/before/instruction.md) · [输入](tasks/catalog-M06-A/before/inputs/)|[答案](oracle/catalog-M06-A/before/expected.json)|[题面](tasks/catalog-M06-A/after/instruction.md) · [输入](tasks/catalog-M06-A/after/inputs/)|[答案](oracle/catalog-M06-A/after/expected.json)|—|
|[B](tasks/catalog-M06-B/change.json)|[题面](tasks/catalog-M06-B/before/instruction.md) · [输入](tasks/catalog-M06-B/before/inputs/)|[答案](oracle/catalog-M06-B/before/expected.json)|[题面](tasks/catalog-M06-B/after/instruction.md) · [输入](tasks/catalog-M06-B/after/inputs/)|[答案](oracle/catalog-M06-B/after/expected.json)|—|
|[C](tasks/catalog-M06-C/change.json)|[题面](tasks/catalog-M06-C/before/instruction.md) · [输入](tasks/catalog-M06-C/before/inputs/)|[答案](oracle/catalog-M06-C/before/expected.json)|[题面](tasks/catalog-M06-C/after/instruction.md) · [输入](tasks/catalog-M06-C/after/inputs/)|[答案](oracle/catalog-M06-C/after/expected.json)|—|

## 自适应巡航仿真日志复核

测试组复核自适应巡航（ACC）仿真中的前车观测片段。传感器每 0.1 秒采样一次，一次回放覆盖 0 到 150 秒，共 1501 个采样点。

[原始 Skill](skills/csv-processing/SKILL.md) · [原任务](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/task.md) · [历史依据](SOURCES.md)

### M01 数据变化 · 原任务派生

未检测到前车时，前车速度与车距留空。 → 采集端用 NA、null 或其他约定的缺测码表示同一批空值。

Handling Missing Values 示例使用空串、NA 和 null 识别缺测，Accessing Data 展示非空筛选。 不变项包括缺测时刻和所有有效观测、统计窗口及指标。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M01-A/change.json)|[题面](tasks/acc-M01-A/before/instruction.md) · [输入](tasks/acc-M01-A/before/inputs/)|[答案](oracle/acc-M01-A/before/expected.json)|[题面](tasks/acc-M01-A/after/instruction.md) · [输入](tasks/acc-M01-A/after/inputs/)|[答案](oracle/acc-M01-A/after/expected.json)|—|
|[B](tasks/acc-M01-B/change.json)|[题面](tasks/acc-M01-B/before/instruction.md) · [输入](tasks/acc-M01-B/before/inputs/)|[答案](oracle/acc-M01-B/before/expected.json)|[题面](tasks/acc-M01-B/after/instruction.md) · [输入](tasks/acc-M01-B/after/inputs/)|[答案](oracle/acc-M01-B/after/expected.json)|—|
|[C](tasks/acc-M01-C/change.json)|[题面](tasks/acc-M01-C/before/instruction.md) · [输入](tasks/acc-M01-C/before/inputs/)|[答案](oracle/acc-M01-C/before/expected.json)|[题面](tasks/acc-M01-C/after/instruction.md) · [输入](tasks/acc-M01-C/after/inputs/)|[答案](oracle/acc-M01-C/after/expected.json)|—|

### M02 要求变化 · 原任务派生

仅汇报 30 秒至 60 秒前的有效观测。 → 将汇报窗口延长到 90 秒前，起点不变。

Accessing Data 提供时间列大于等于 30 且小于 60 的联合条件筛选。 不变项包括源文件、左闭右开、有效观测定义及统计方法。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M02-A/change.json)|[题面](tasks/acc-M02-A/before/instruction.md) · [输入](tasks/acc-M02-A/before/inputs/)|[答案](oracle/acc-M02-A/before/expected.json)|[题面](tasks/acc-M02-A/after/instruction.md) · [输入](tasks/acc-M02-A/after/inputs/)|[答案](oracle/acc-M02-A/after/expected.json)|—|
|[B](tasks/acc-M02-B/change.json)|[题面](tasks/acc-M02-B/before/instruction.md) · [输入](tasks/acc-M02-B/before/inputs/)|[答案](oracle/acc-M02-B/before/expected.json)|[题面](tasks/acc-M02-B/after/instruction.md) · [输入](tasks/acc-M02-B/after/inputs/)|[答案](oracle/acc-M02-B/after/expected.json)|—|
|[C](tasks/acc-M02-C/change.json)|[题面](tasks/acc-M02-C/before/instruction.md) · [输入](tasks/acc-M02-C/before/inputs/)|[答案](oracle/acc-M02-C/before/expected.json)|[题面](tasks/acc-M02-C/after/instruction.md) · [输入](tasks/acc-M02-C/after/inputs/)|[答案](oracle/acc-M02-C/after/expected.json)|—|

### M03 关键词位置变化 · 原题评审启发

传感器导出表按 time、ego_speed、lead_speed、distance 排列。 → 同一记录中的 lead_speed 列移动到其他位置，其余列相对顺序不变。

Accessing Data 展示按字段名选列，原任务提供四列传感器 CSV 的结构。 不变项包括原始字段名和值、采样顺序、统计窗口及指标。

[A1](https://github.com/benchflow-ai/skillsbench/pull/253#discussion_r2705960826) 评审提出明确仿真输出 CSV 的列序。本试点把列序变动应用于日志读取。

语句对照只把“只统计 time 位于 [30,60) 秒且 lead_speed 有效的采样点。”移至末段，沿用原始列序。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M03-A/change.json)|[题面](tasks/acc-M03-A/before/instruction.md) · [输入](tasks/acc-M03-A/before/inputs/)|[答案](oracle/acc-M03-A/before/expected.json)|[题面](tasks/acc-M03-A/after/instruction.md) · [输入](tasks/acc-M03-A/after/inputs/)|[答案](oracle/acc-M03-A/after/expected.json)|[题面](tasks/acc-M03-A/wording/instruction.md) · [输入](tasks/acc-M03-A/wording/inputs/) · [答案](oracle/acc-M03-A/wording/expected.json)|
|[B](tasks/acc-M03-B/change.json)|[题面](tasks/acc-M03-B/before/instruction.md) · [输入](tasks/acc-M03-B/before/inputs/)|[答案](oracle/acc-M03-B/before/expected.json)|[题面](tasks/acc-M03-B/after/instruction.md) · [输入](tasks/acc-M03-B/after/inputs/)|[答案](oracle/acc-M03-B/after/expected.json)|[题面](tasks/acc-M03-B/wording/instruction.md) · [输入](tasks/acc-M03-B/wording/inputs/) · [答案](oracle/acc-M03-B/wording/expected.json)|
|[C](tasks/acc-M03-C/change.json)|[题面](tasks/acc-M03-C/before/instruction.md) · [输入](tasks/acc-M03-C/before/inputs/)|[答案](oracle/acc-M03-C/before/expected.json)|[题面](tasks/acc-M03-C/after/instruction.md) · [输入](tasks/acc-M03-C/after/inputs/)|[答案](oracle/acc-M03-C/after/expected.json)|[题面](tasks/acc-M03-C/wording/instruction.md) · [输入](tasks/acc-M03-C/wording/inputs/) · [答案](oracle/acc-M03-C/wording/expected.json)|

### M04 方法变化 · 原任务派生

用平均绝对差表示速度差的整体水平。 → 用均方根表示速度差的整体水平。

Common Operations 包含两列求差及均值、极值等统计。均方根是对统计方法的扩展。 不变项包括同一批次与统计窗口、速度差定义、峰值与车距口径、舍入方式。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M04-A/change.json)|[题面](tasks/acc-M04-A/before/instruction.md) · [输入](tasks/acc-M04-A/before/inputs/)|[答案](oracle/acc-M04-A/before/expected.json)|[题面](tasks/acc-M04-A/after/instruction.md) · [输入](tasks/acc-M04-A/after/inputs/)|[答案](oracle/acc-M04-A/after/expected.json)|—|
|[B](tasks/acc-M04-B/change.json)|[题面](tasks/acc-M04-B/before/instruction.md) · [输入](tasks/acc-M04-B/before/inputs/)|[答案](oracle/acc-M04-B/before/expected.json)|[题面](tasks/acc-M04-B/after/instruction.md) · [输入](tasks/acc-M04-B/after/inputs/)|[答案](oracle/acc-M04-B/after/expected.json)|—|
|[C](tasks/acc-M04-C/change.json)|[题面](tasks/acc-M04-C/before/instruction.md) · [输入](tasks/acc-M04-C/before/inputs/)|[答案](oracle/acc-M04-C/before/expected.json)|[题面](tasks/acc-M04-C/after/instruction.md) · [输入](tasks/acc-M04-C/after/inputs/)|[答案](oracle/acc-M04-C/after/expected.json)|—|

### M05 关系变化 · 原任务派生

传感器与仿真日志按相同时间戳配对。 → 按已知的记录延迟配对传感器和仿真日志。

Reading CSV 和 Writing CSV 涉及读写时序数据。上游任务同时使用传感器表与仿真结果表，跨表时钟配对是新增要求。 不变项包括两个日志文件、按传感器时钟选样、比较指标与单位。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M05-A/change.json)|[题面](tasks/acc-M05-A/before/instruction.md) · [输入](tasks/acc-M05-A/before/inputs/)|[答案](oracle/acc-M05-A/before/expected.json)|[题面](tasks/acc-M05-A/after/instruction.md) · [输入](tasks/acc-M05-A/after/inputs/)|[答案](oracle/acc-M05-A/after/expected.json)|—|
|[B](tasks/acc-M05-B/change.json)|[题面](tasks/acc-M05-B/before/instruction.md) · [输入](tasks/acc-M05-B/before/inputs/)|[答案](oracle/acc-M05-B/before/expected.json)|[题面](tasks/acc-M05-B/after/instruction.md) · [输入](tasks/acc-M05-B/after/inputs/)|[答案](oracle/acc-M05-B/after/expected.json)|—|
|[C](tasks/acc-M05-C/change.json)|[题面](tasks/acc-M05-C/before/instruction.md) · [输入](tasks/acc-M05-C/before/inputs/)|[答案](oracle/acc-M05-C/before/expected.json)|[题面](tasks/acc-M05-C/after/instruction.md) · [输入](tasks/acc-M05-C/after/inputs/)|[答案](oracle/acc-M05-C/after/expected.json)|—|

### M06 效率要求变化 · 原任务派生

本批须在 300 秒内交付。 → 同一批次改为 120 秒内交付。

Building Results Incrementally 展示逐项累积结果，Common Operations 提供按列统计。 不变项包括全部输入文件、每次回放独立计算、输出内容和顺序。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/acc-M06-A/change.json)|[题面](tasks/acc-M06-A/before/instruction.md) · [输入](tasks/acc-M06-A/before/inputs/)|[答案](oracle/acc-M06-A/before/expected.json)|[题面](tasks/acc-M06-A/after/instruction.md) · [输入](tasks/acc-M06-A/after/inputs/)|[答案](oracle/acc-M06-A/after/expected.json)|—|
|[B](tasks/acc-M06-B/change.json)|[题面](tasks/acc-M06-B/before/instruction.md) · [输入](tasks/acc-M06-B/before/inputs/)|[答案](oracle/acc-M06-B/before/expected.json)|[题面](tasks/acc-M06-B/after/instruction.md) · [输入](tasks/acc-M06-B/after/inputs/)|[答案](oracle/acc-M06-B/after/expected.json)|—|
|[C](tasks/acc-M06-C/change.json)|[题面](tasks/acc-M06-C/before/instruction.md) · [输入](tasks/acc-M06-C/before/inputs/)|[答案](oracle/acc-M06-C/before/expected.json)|[题面](tasks/acc-M06-C/after/instruction.md) · [输入](tasks/acc-M06-C/after/inputs/)|[答案](oracle/acc-M06-C/after/expected.json)|—|

## 航天预算工作簿的缺项恢复与增长分析

航天项目办公室要补齐六个财年的项目预算，并核对 Science 领域的年度汇总与分析指标。本题使用合成工作簿，以可回填的单元格清单交付。

[原始 Skill](skills/data-reconciliation/SKILL.md) · [原任务](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/task.md) · [历史依据](SOURCES.md)

### M01 数据变化 · 原任务派生

项目预算只用 ??? 标记缺项。 → 另一套导出模板引入不同的缺项标记。

Recovery Strategy 的缺项识别和可解性判断，原任务用 ??? 标记缺项。 不变项包括项目金额和缺项坐标、跨表约束、汇总口径。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M01-A/change.json)|[题面](tasks/budget-M01-A/before/instruction.md) · [输入](tasks/budget-M01-A/before/inputs/)|[答案](oracle/budget-M01-A/before/expected.json)|[题面](tasks/budget-M01-A/after/instruction.md) · [输入](tasks/budget-M01-A/after/inputs/)|[答案](oracle/budget-M01-A/after/expected.json)|—|
|[B](tasks/budget-M01-B/change.json)|[题面](tasks/budget-M01-B/before/instruction.md) · [输入](tasks/budget-M01-B/before/inputs/)|[答案](oracle/budget-M01-B/before/expected.json)|[题面](tasks/budget-M01-B/after/instruction.md) · [输入](tasks/budget-M01-B/after/inputs/)|[答案](oracle/budget-M01-B/after/expected.json)|—|
|[C](tasks/budget-M01-C/change.json)|[题面](tasks/budget-M01-C/before/instruction.md) · [输入](tasks/budget-M01-C/before/inputs/)|[答案](oracle/budget-M01-C/before/expected.json)|[题面](tasks/budget-M01-C/after/instruction.md) · [输入](tasks/budget-M01-C/after/inputs/)|[答案](oracle/budget-M01-C/after/expected.json)|—|

### M02 要求变化 · 历史纠错改编

Growth Analysis!B8 统计 FY2019 至 FY2023 的年均预算。 → 年均预算范围纳入 FY2024。

Cross-Validation 要求核对汇总约束。以原题分析指标的财年范围争议为依据。 不变项包括六个财年的原始记录、年度汇总、精确到十分之一的算术平均值。

[B1](https://github.com/benchflow-ai/skillsbench/commit/1a5d6d814f4e0ee7fb9c5f097f921df04dc1294b) 修正均值计算遗漏末财年的问题。本试点把两种年限分别写为明确要求。 · [B2](https://github.com/benchflow-ai/skillsbench/commit/7363083ffc93dcb47364ad459c9c6d894c657b2d) 后续回归稳定基线，历史修正不代表所有上游版本当前行为。 · [B3](https://github.com/benchflow-ai/skillsbench/issues/1050) 再次指出 Growth Analysis!B8 的答案和判分口径不一致。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M02-A/change.json)|[题面](tasks/budget-M02-A/before/instruction.md) · [输入](tasks/budget-M02-A/before/inputs/)|[答案](oracle/budget-M02-A/before/expected.json)|[题面](tasks/budget-M02-A/after/instruction.md) · [输入](tasks/budget-M02-A/after/inputs/)|[答案](oracle/budget-M02-A/after/expected.json)|—|
|[B](tasks/budget-M02-B/change.json)|[题面](tasks/budget-M02-B/before/instruction.md) · [输入](tasks/budget-M02-B/before/inputs/)|[答案](oracle/budget-M02-B/before/expected.json)|[题面](tasks/budget-M02-B/after/instruction.md) · [输入](tasks/budget-M02-B/after/inputs/)|[答案](oracle/budget-M02-B/after/expected.json)|—|
|[C](tasks/budget-M02-C/change.json)|[题面](tasks/budget-M02-C/before/instruction.md) · [输入](tasks/budget-M02-C/before/inputs/)|[答案](oracle/budget-M02-C/before/expected.json)|[题面](tasks/budget-M02-C/after/instruction.md) · [输入](tasks/budget-M02-C/after/inputs/)|[答案](oracle/budget-M02-C/after/expected.json)|—|

### M03 关键词位置变化 · 原任务派生

Budget 中六个财年按时间升序排列。 → 财年表头随数据列一起移动，财年顺序发生变化。

Year-over-Year Change 和 Chain Dependencies 依赖财年对应关系。 不变项包括项目与财年对应的金额、同比所属财年、缺项的逻辑地址。

语句对照只把“Growth Analysis 各财年的汇总只计入该财年归属 Science 的项目。”移至末段，沿用原始列序。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M03-A/change.json)|[题面](tasks/budget-M03-A/before/instruction.md) · [输入](tasks/budget-M03-A/before/inputs/)|[答案](oracle/budget-M03-A/before/expected.json)|[题面](tasks/budget-M03-A/after/instruction.md) · [输入](tasks/budget-M03-A/after/inputs/)|[答案](oracle/budget-M03-A/after/expected.json)|[题面](tasks/budget-M03-A/wording/instruction.md) · [输入](tasks/budget-M03-A/wording/inputs/) · [答案](oracle/budget-M03-A/wording/expected.json)|
|[B](tasks/budget-M03-B/change.json)|[题面](tasks/budget-M03-B/before/instruction.md) · [输入](tasks/budget-M03-B/before/inputs/)|[答案](oracle/budget-M03-B/before/expected.json)|[题面](tasks/budget-M03-B/after/instruction.md) · [输入](tasks/budget-M03-B/after/inputs/)|[答案](oracle/budget-M03-B/after/expected.json)|[题面](tasks/budget-M03-B/wording/instruction.md) · [输入](tasks/budget-M03-B/wording/inputs/) · [答案](oracle/budget-M03-B/wording/expected.json)|
|[C](tasks/budget-M03-C/change.json)|[题面](tasks/budget-M03-C/before/instruction.md) · [输入](tasks/budget-M03-C/before/inputs/)|[答案](oracle/budget-M03-C/before/expected.json)|[题面](tasks/budget-M03-C/after/instruction.md) · [输入](tasks/budget-M03-C/after/inputs/)|[答案](oracle/budget-M03-C/after/expected.json)|[题面](tasks/budget-M03-C/wording/instruction.md) · [输入](tasks/budget-M03-C/wording/inputs/) · [答案](oracle/budget-M03-C/wording/expected.json)|

### M04 方法变化 · 原任务派生

使用五次年度同比增幅的算术平均。 → 改用首末财年间的复合年增长率。

Year-over-Year Change 与 Compound Annual Growth Rate 对应两种增长口径。 不变项包括六个财年的工作簿、Science 年度金额、按基点报告。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M04-A/change.json)|[题面](tasks/budget-M04-A/before/instruction.md) · [输入](tasks/budget-M04-A/before/inputs/)|[答案](oracle/budget-M04-A/before/expected.json)|[题面](tasks/budget-M04-A/after/instruction.md) · [输入](tasks/budget-M04-A/after/inputs/)|[答案](oracle/budget-M04-A/after/expected.json)|—|
|[B](tasks/budget-M04-B/change.json)|[题面](tasks/budget-M04-B/before/instruction.md) · [输入](tasks/budget-M04-B/before/inputs/)|[答案](oracle/budget-M04-B/before/expected.json)|[题面](tasks/budget-M04-B/after/instruction.md) · [输入](tasks/budget-M04-B/after/inputs/)|[答案](oracle/budget-M04-B/after/expected.json)|—|
|[C](tasks/budget-M04-C/change.json)|[题面](tasks/budget-M04-C/before/instruction.md) · [输入](tasks/budget-M04-C/before/inputs/)|[答案](oracle/budget-M04-C/before/expected.json)|[题面](tasks/budget-M04-C/after/instruction.md) · [输入](tasks/budget-M04-C/after/inputs/)|[答案](oracle/budget-M04-C/after/expected.json)|—|

### M05 关系变化 · 原任务派生

各项目在六个财年内归属不变。 → 部分项目的领域归属从指定财年起调整。

Chain Dependencies 涉及跨表约束，需核对分项与汇总的一致性。 不变项包括项目原始预算、合计与同比约束、各财年按当年归属汇总。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M05-A/change.json)|[题面](tasks/budget-M05-A/before/instruction.md) · [输入](tasks/budget-M05-A/before/inputs/)|[答案](oracle/budget-M05-A/before/expected.json)|[题面](tasks/budget-M05-A/after/instruction.md) · [输入](tasks/budget-M05-A/after/inputs/)|[答案](oracle/budget-M05-A/after/expected.json)|—|
|[B](tasks/budget-M05-B/change.json)|[题面](tasks/budget-M05-B/before/instruction.md) · [输入](tasks/budget-M05-B/before/inputs/)|[答案](oracle/budget-M05-B/before/expected.json)|[题面](tasks/budget-M05-B/after/instruction.md) · [输入](tasks/budget-M05-B/after/inputs/)|[答案](oracle/budget-M05-B/after/expected.json)|—|
|[C](tasks/budget-M05-C/change.json)|[题面](tasks/budget-M05-C/before/instruction.md) · [输入](tasks/budget-M05-C/before/inputs/)|[答案](oracle/budget-M05-C/before/expected.json)|[题面](tasks/budget-M05-C/after/instruction.md) · [输入](tasks/budget-M05-C/after/inputs/)|[答案](oracle/budget-M05-C/after/expected.json)|—|

### M06 效率要求变化 · 原任务派生

本批须在 300 秒内交付。 → 同一批次改为 120 秒内交付。

整批执行 Recovery Strategy 中的跨表恢复和复核流程。 不变项包括工作簿字节、缺项数量、汇总口径与精度。

|批次|原题|原答案|变更题|变更答案|语句对照|
|---|---|---|---|---|---|
|[A](tasks/budget-M06-A/change.json)|[题面](tasks/budget-M06-A/before/instruction.md) · [输入](tasks/budget-M06-A/before/inputs/)|[答案](oracle/budget-M06-A/before/expected.json)|[题面](tasks/budget-M06-A/after/instruction.md) · [输入](tasks/budget-M06-A/after/inputs/)|[答案](oracle/budget-M06-A/after/expected.json)|—|
|[B](tasks/budget-M06-B/change.json)|[题面](tasks/budget-M06-B/before/instruction.md) · [输入](tasks/budget-M06-B/before/inputs/)|[答案](oracle/budget-M06-B/before/expected.json)|[题面](tasks/budget-M06-B/after/instruction.md) · [输入](tasks/budget-M06-B/after/inputs/)|[答案](oracle/budget-M06-B/after/expected.json)|—|
|[C](tasks/budget-M06-C/change.json)|[题面](tasks/budget-M06-C/before/instruction.md) · [输入](tasks/budget-M06-C/before/inputs/)|[答案](oracle/budget-M06-C/before/expected.json)|[题面](tasks/budget-M06-C/after/instruction.md) · [输入](tasks/budget-M06-C/after/inputs/)|[答案](oracle/budget-M06-C/after/expected.json)|—|
