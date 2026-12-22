# 四垂域任务与验收目录

每行一组变化在一批输入上的对照。A 可用于开发，B/C 分开留出。答案留在评测端。

## 政企服务 · 企业窗口排队记录统计

[sql-queries](skills/sql-queries/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/sql-queries/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/README.md)

### M01 数据

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M01-A/change.json)|等候时长由分钟改用秒或两种单位混合记录。|[题面](tasks/desk-M01-A/before/instruction.md)|[答案](oracle/desk-M01-A/before/expected.json)|[题面](tasks/desk-M01-A/after/instruction.md)|[答案](oracle/desk-M01-A/after/expected.json)|
|[B](tasks/desk-M01-B/change.json)|等候时长由分钟改用秒或两种单位混合记录。|[题面](tasks/desk-M01-B/before/instruction.md)|[答案](oracle/desk-M01-B/before/expected.json)|[题面](tasks/desk-M01-B/after/instruction.md)|[答案](oracle/desk-M01-B/after/expected.json)|
|[C](tasks/desk-M01-C/change.json)|等候时长由分钟改用秒或两种单位混合记录。|[题面](tasks/desk-M01-C/before/instruction.md)|[答案](oracle/desk-M01-C/before/expected.json)|[题面](tasks/desk-M01-C/after/instruction.md)|[答案](oracle/desk-M01-C/after/expected.json)|

### M02 要求

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M02-A/change.json)|只计等候至少 3 分钟的记录，含边界。|[题面](tasks/desk-M02-A/before/instruction.md)|[答案](oracle/desk-M02-A/before/expected.json)|[题面](tasks/desk-M02-A/after/instruction.md)|[答案](oracle/desk-M02-A/after/expected.json)|
|[B](tasks/desk-M02-B/change.json)|只计等候至少 5 分钟的记录，含边界。|[题面](tasks/desk-M02-B/before/instruction.md)|[答案](oracle/desk-M02-B/before/expected.json)|[题面](tasks/desk-M02-B/after/instruction.md)|[答案](oracle/desk-M02-B/after/expected.json)|
|[C](tasks/desk-M02-C/change.json)|只计等候至少 7 分钟的记录，含边界。|[题面](tasks/desk-M02-C/before/instruction.md)|[答案](oracle/desk-M02-C/before/expected.json)|[题面](tasks/desk-M02-C/after/instruction.md)|[答案](oracle/desk-M02-C/after/expected.json)|

### M03 关键词位置

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M03-A/change.json)|把仅计已接待记录的条件移到末段。|[题面](tasks/desk-M03-A/before/instruction.md)|[答案](oracle/desk-M03-A/before/expected.json)|[题面](tasks/desk-M03-A/after/instruction.md)|[答案](oracle/desk-M03-A/after/expected.json)|
|[B](tasks/desk-M03-B/change.json)|把仅计已接待记录的条件移到末段。|[题面](tasks/desk-M03-B/before/instruction.md)|[答案](oracle/desk-M03-B/before/expected.json)|[题面](tasks/desk-M03-B/after/instruction.md)|[答案](oracle/desk-M03-B/after/expected.json)|
|[C](tasks/desk-M03-C/change.json)|把仅计已接待记录的条件移到末段。|[题面](tasks/desk-M03-C/before/instruction.md)|[答案](oracle/desk-M03-C/before/expected.json)|[题面](tasks/desk-M03-C/after/instruction.md)|[答案](oracle/desk-M03-C/after/expected.json)|

### M04 方法

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M04-A/change.json)|等候时间从求总和改为取最大值。|[题面](tasks/desk-M04-A/before/instruction.md)|[答案](oracle/desk-M04-A/before/expected.json)|[题面](tasks/desk-M04-A/after/instruction.md)|[答案](oracle/desk-M04-A/after/expected.json)|
|[B](tasks/desk-M04-B/change.json)|等候时间从求总和改为取最大值。|[题面](tasks/desk-M04-B/before/instruction.md)|[答案](oracle/desk-M04-B/before/expected.json)|[题面](tasks/desk-M04-B/after/instruction.md)|[答案](oracle/desk-M04-B/after/expected.json)|
|[C](tasks/desk-M04-C/change.json)|等候时间从求总和改为取最大值。|[题面](tasks/desk-M04-C/before/instruction.md)|[答案](oracle/desk-M04-C/before/expected.json)|[题面](tasks/desk-M04-C/after/instruction.md)|[答案](oracle/desk-M04-C/after/expected.json)|

### M05 关系

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M05-A/change.json)|将 q 窗口从东区划归西区。|[题面](tasks/desk-M05-A/before/instruction.md)|[答案](oracle/desk-M05-A/before/expected.json)|[题面](tasks/desk-M05-A/after/instruction.md)|[答案](oracle/desk-M05-A/after/expected.json)|
|[B](tasks/desk-M05-B/change.json)|将 q 窗口从东区划归西区。|[题面](tasks/desk-M05-B/before/instruction.md)|[答案](oracle/desk-M05-B/before/expected.json)|[题面](tasks/desk-M05-B/after/instruction.md)|[答案](oracle/desk-M05-B/after/expected.json)|
|[C](tasks/desk-M05-C/change.json)|将 q 窗口从东区划归西区。|[题面](tasks/desk-M05-C/before/instruction.md)|[答案](oracle/desk-M05-C/before/expected.json)|[题面](tasks/desk-M05-C/after/instruction.md)|[答案](oracle/desk-M05-C/after/expected.json)|

### M06 效率要求

sql-queries 包含按键连接、分组聚合及计数示例。窗口和排队规则为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/desk-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/desk-M06-A/before/instruction.md)|[答案](oracle/desk-M06-A/before/expected.json)|[题面](tasks/desk-M06-A/after/instruction.md)|[答案](oracle/desk-M06-A/after/expected.json)|
|[B](tasks/desk-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/desk-M06-B/before/instruction.md)|[答案](oracle/desk-M06-B/before/expected.json)|[题面](tasks/desk-M06-B/after/instruction.md)|[答案](oracle/desk-M06-B/after/expected.json)|
|[C](tasks/desk-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/desk-M06-C/before/instruction.md)|[答案](oracle/desk-M06-C/before/expected.json)|[题面](tasks/desk-M06-C/after/instruction.md)|[答案](oracle/desk-M06-C/after/expected.json)|

## 科学计算 · 湖泊温度的长期趋势

[trend-analysis](skills/trend-analysis/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/lake-warming-attribution/environment/skills/trend-analysis/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/lake-warming-attribution/task.md)

### M01 数据

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M01-A/change.json)|年均温从毫摄氏度整数改为摄氏度小数。|[题面](tasks/lake-M01-A/before/instruction.md)|[答案](oracle/lake-M01-A/before/expected.json)|[题面](tasks/lake-M01-A/after/instruction.md)|[答案](oracle/lake-M01-A/after/expected.json)|
|[B](tasks/lake-M01-B/change.json)|年均温从毫摄氏度整数改为摄氏度小数。|[题面](tasks/lake-M01-B/before/instruction.md)|[答案](oracle/lake-M01-B/before/expected.json)|[题面](tasks/lake-M01-B/after/instruction.md)|[答案](oracle/lake-M01-B/after/expected.json)|
|[C](tasks/lake-M01-C/change.json)|年均温从毫摄氏度整数改为摄氏度小数。|[题面](tasks/lake-M01-C/before/instruction.md)|[答案](oracle/lake-M01-C/before/expected.json)|[题面](tasks/lake-M01-C/after/instruction.md)|[答案](oracle/lake-M01-C/after/expected.json)|

### M02 要求

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M02-A/change.json)|统计截止年从 2021 调整到 2020。|[题面](tasks/lake-M02-A/before/instruction.md)|[答案](oracle/lake-M02-A/before/expected.json)|[题面](tasks/lake-M02-A/after/instruction.md)|[答案](oracle/lake-M02-A/after/expected.json)|
|[B](tasks/lake-M02-B/change.json)|统计截止年从 2021 调整到 2019。|[题面](tasks/lake-M02-B/before/instruction.md)|[答案](oracle/lake-M02-B/before/expected.json)|[题面](tasks/lake-M02-B/after/instruction.md)|[答案](oracle/lake-M02-B/after/expected.json)|
|[C](tasks/lake-M02-C/change.json)|统计截止年从 2021 调整到 2018。|[题面](tasks/lake-M02-C/before/instruction.md)|[答案](oracle/lake-M02-C/before/expected.json)|[题面](tasks/lake-M02-C/after/instruction.md)|[答案](oracle/lake-M02-C/after/expected.json)|

### M03 关键词位置

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M03-A/change.json)|仅移动终审记录的筛选句。|[题面](tasks/lake-M03-A/before/instruction.md)|[答案](oracle/lake-M03-A/before/expected.json)|[题面](tasks/lake-M03-A/after/instruction.md)|[答案](oracle/lake-M03-A/after/expected.json)|
|[B](tasks/lake-M03-B/change.json)|仅移动终审记录的筛选句。|[题面](tasks/lake-M03-B/before/instruction.md)|[答案](oracle/lake-M03-B/before/expected.json)|[题面](tasks/lake-M03-B/after/instruction.md)|[答案](oracle/lake-M03-B/after/expected.json)|
|[C](tasks/lake-M03-C/change.json)|仅移动终审记录的筛选句。|[题面](tasks/lake-M03-C/before/instruction.md)|[答案](oracle/lake-M03-C/before/expected.json)|[题面](tasks/lake-M03-C/after/instruction.md)|[答案](oracle/lake-M03-C/after/expected.json)|

### M04 方法

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M04-A/change.json)|最小二乘回归改为 Sen 斜率。|[题面](tasks/lake-M04-A/before/instruction.md)|[答案](oracle/lake-M04-A/before/expected.json)|[题面](tasks/lake-M04-A/after/instruction.md)|[答案](oracle/lake-M04-A/after/expected.json)|
|[B](tasks/lake-M04-B/change.json)|最小二乘回归改为 Sen 斜率。|[题面](tasks/lake-M04-B/before/instruction.md)|[答案](oracle/lake-M04-B/before/expected.json)|[题面](tasks/lake-M04-B/after/instruction.md)|[答案](oracle/lake-M04-B/after/expected.json)|
|[C](tasks/lake-M04-C/change.json)|最小二乘回归改为 Sen 斜率。|[题面](tasks/lake-M04-C/before/instruction.md)|[答案](oracle/lake-M04-C/before/expected.json)|[题面](tasks/lake-M04-C/after/instruction.md)|[答案](oracle/lake-M04-C/after/expected.json)|

### M05 关系

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M05-A/change.json)|更新部分湖泊的代表测站映射。|[题面](tasks/lake-M05-A/before/instruction.md)|[答案](oracle/lake-M05-A/before/expected.json)|[题面](tasks/lake-M05-A/after/instruction.md)|[答案](oracle/lake-M05-A/after/expected.json)|
|[B](tasks/lake-M05-B/change.json)|更新部分湖泊的代表测站映射。|[题面](tasks/lake-M05-B/before/instruction.md)|[答案](oracle/lake-M05-B/before/expected.json)|[题面](tasks/lake-M05-B/after/instruction.md)|[答案](oracle/lake-M05-B/after/expected.json)|
|[C](tasks/lake-M05-C/change.json)|更新部分湖泊的代表测站映射。|[题面](tasks/lake-M05-C/before/instruction.md)|[答案](oracle/lake-M05-C/before/expected.json)|[题面](tasks/lake-M05-C/after/instruction.md)|[答案](oracle/lake-M05-C/after/expected.json)|

### M06 效率要求

上游湖温任务第一问的斜率部分。trend-analysis 列出线性回归与 Sen 斜率。测站、终审状态及模拟年温为派生场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/lake-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/lake-M06-A/before/instruction.md)|[答案](oracle/lake-M06-A/before/expected.json)|[题面](tasks/lake-M06-A/after/instruction.md)|[答案](oracle/lake-M06-A/after/expected.json)|
|[B](tasks/lake-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/lake-M06-B/before/instruction.md)|[答案](oracle/lake-M06-B/before/expected.json)|[题面](tasks/lake-M06-B/after/instruction.md)|[答案](oracle/lake-M06-B/after/expected.json)|
|[C](tasks/lake-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/lake-M06-C/before/instruction.md)|[答案](oracle/lake-M06-C/before/expected.json)|[题面](tasks/lake-M06-C/after/instruction.md)|[答案](oracle/lake-M06-C/after/expected.json)|

## 工厂机器操控 · 设备工位故障原因编码

[manufacturing-failure-reason-codebook-normalization](skills/manufacturing-failure-reason-codebook-normalization/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-codebook-normalization/environment/skills/manufacturing-failure-reason-codebook-normalization/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-codebook-normalization/task.md)

### M01 数据

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M01-A/change.json)|导出日志改用全角分号。|[题面](tasks/defects-M01-A/before/instruction.md)|[答案](oracle/defects-M01-A/before/expected.json)|[题面](tasks/defects-M01-A/after/instruction.md)|[答案](oracle/defects-M01-A/after/expected.json)|
|[B](tasks/defects-M01-B/change.json)|导出日志改用全角分号。|[题面](tasks/defects-M01-B/before/instruction.md)|[答案](oracle/defects-M01-B/before/expected.json)|[题面](tasks/defects-M01-B/after/instruction.md)|[答案](oracle/defects-M01-B/after/expected.json)|
|[C](tasks/defects-M01-C/change.json)|导出日志改用全角分号。|[题面](tasks/defects-M01-C/before/instruction.md)|[答案](oracle/defects-M01-C/before/expected.json)|[题面](tasks/defects-M01-C/after/instruction.md)|[答案](oracle/defects-M01-C/after/expected.json)|

### M02 要求

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M02-A/change.json)|仅汇总产线来源，剔除返修单。|[题面](tasks/defects-M02-A/before/instruction.md)|[答案](oracle/defects-M02-A/before/expected.json)|[题面](tasks/defects-M02-A/after/instruction.md)|[答案](oracle/defects-M02-A/after/expected.json)|
|[B](tasks/defects-M02-B/change.json)|仅汇总产线来源，剔除返修单。|[题面](tasks/defects-M02-B/before/instruction.md)|[答案](oracle/defects-M02-B/before/expected.json)|[题面](tasks/defects-M02-B/after/instruction.md)|[答案](oracle/defects-M02-B/after/expected.json)|
|[C](tasks/defects-M02-C/change.json)|仅汇总产线来源，剔除返修单。|[题面](tasks/defects-M02-C/before/instruction.md)|[答案](oracle/defects-M02-C/before/expected.json)|[题面](tasks/defects-M02-C/after/instruction.md)|[答案](oracle/defects-M02-C/after/expected.json)|

### M03 关键词位置

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M03-A/change.json)|只移动排除演练单的句子。|[题面](tasks/defects-M03-A/before/instruction.md)|[答案](oracle/defects-M03-A/before/expected.json)|[题面](tasks/defects-M03-A/after/instruction.md)|[答案](oracle/defects-M03-A/after/expected.json)|
|[B](tasks/defects-M03-B/change.json)|只移动排除演练单的句子。|[题面](tasks/defects-M03-B/before/instruction.md)|[答案](oracle/defects-M03-B/before/expected.json)|[题面](tasks/defects-M03-B/after/instruction.md)|[答案](oracle/defects-M03-B/after/expected.json)|
|[C](tasks/defects-M03-C/change.json)|只移动排除演练单的句子。|[题面](tasks/defects-M03-C/before/instruction.md)|[答案](oracle/defects-M03-C/before/expected.json)|[题面](tasks/defects-M03-C/after/instruction.md)|[答案](oracle/defects-M03-C/after/expected.json)|

### M04 方法

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M04-A/change.json)|整段精确匹配改为最长关键词匹配。|[题面](tasks/defects-M04-A/before/instruction.md)|[答案](oracle/defects-M04-A/before/expected.json)|[题面](tasks/defects-M04-A/after/instruction.md)|[答案](oracle/defects-M04-A/after/expected.json)|
|[B](tasks/defects-M04-B/change.json)|整段精确匹配改为最长关键词匹配。|[题面](tasks/defects-M04-B/before/instruction.md)|[答案](oracle/defects-M04-B/before/expected.json)|[题面](tasks/defects-M04-B/after/instruction.md)|[答案](oracle/defects-M04-B/after/expected.json)|
|[C](tasks/defects-M04-C/change.json)|整段精确匹配改为最长关键词匹配。|[题面](tasks/defects-M04-C/before/instruction.md)|[答案](oracle/defects-M04-C/before/expected.json)|[题面](tasks/defects-M04-C/after/instruction.md)|[答案](oracle/defects-M04-C/after/expected.json)|

### M05 关系

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M05-A/change.json)|修订部分批号与产品的对应关系。|[题面](tasks/defects-M05-A/before/instruction.md)|[答案](oracle/defects-M05-A/before/expected.json)|[题面](tasks/defects-M05-A/after/instruction.md)|[答案](oracle/defects-M05-A/after/expected.json)|
|[B](tasks/defects-M05-B/change.json)|修订部分批号与产品的对应关系。|[题面](tasks/defects-M05-B/before/instruction.md)|[答案](oracle/defects-M05-B/before/expected.json)|[题面](tasks/defects-M05-B/after/instruction.md)|[答案](oracle/defects-M05-B/after/expected.json)|
|[C](tasks/defects-M05-C/change.json)|修订部分批号与产品的对应关系。|[题面](tasks/defects-M05-C/before/instruction.md)|[答案](oracle/defects-M05-C/before/expected.json)|[题面](tasks/defects-M05-C/after/instruction.md)|[答案](oracle/defects-M05-C/after/expected.json)|

### M06 效率要求

原任务要求按产品码表切分并归一化缺陷说明。原件规定工位范围与 UNKNOWN。这里采用合成码表和确定性匹配，不评主观置信度。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/defects-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/defects-M06-A/before/instruction.md)|[答案](oracle/defects-M06-A/before/expected.json)|[题面](tasks/defects-M06-A/after/instruction.md)|[答案](oracle/defects-M06-A/after/expected.json)|
|[B](tasks/defects-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/defects-M06-B/before/instruction.md)|[答案](oracle/defects-M06-B/before/expected.json)|[题面](tasks/defects-M06-B/after/instruction.md)|[答案](oracle/defects-M06-B/after/expected.json)|
|[C](tasks/defects-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/defects-M06-C/before/instruction.md)|[答案](oracle/defects-M06-C/before/expected.json)|[题面](tasks/defects-M06-C/after/instruction.md)|[答案](oracle/defects-M06-C/after/expected.json)|

## 金融 · 月度损益表与营业成本核对

[financial-statements](skills/financial-statements/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/financial-statements/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)

### M01 数据

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M01-A/change.json)|明细由元改为分或元分混合。|[题面](tasks/income-M01-A/before/instruction.md)|[答案](oracle/income-M01-A/before/expected.json)|[题面](tasks/income-M01-A/after/instruction.md)|[答案](oracle/income-M01-A/after/expected.json)|
|[B](tasks/income-M01-B/change.json)|明细由元改为分或元分混合。|[题面](tasks/income-M01-B/before/instruction.md)|[答案](oracle/income-M01-B/before/expected.json)|[题面](tasks/income-M01-B/after/instruction.md)|[答案](oracle/income-M01-B/after/expected.json)|
|[C](tasks/income-M01-C/change.json)|明细由元改为分或元分混合。|[题面](tasks/income-M01-C/before/instruction.md)|[答案](oracle/income-M01-C/before/expected.json)|[题面](tasks/income-M01-C/after/instruction.md)|[答案](oracle/income-M01-C/after/expected.json)|

### M02 要求

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M02-A/change.json)|由单月扩展至两月累计。|[题面](tasks/income-M02-A/before/instruction.md)|[答案](oracle/income-M02-A/before/expected.json)|[题面](tasks/income-M02-A/after/instruction.md)|[答案](oracle/income-M02-A/after/expected.json)|
|[B](tasks/income-M02-B/change.json)|由单月扩展至两月累计。|[题面](tasks/income-M02-B/before/instruction.md)|[答案](oracle/income-M02-B/before/expected.json)|[题面](tasks/income-M02-B/after/instruction.md)|[答案](oracle/income-M02-B/after/expected.json)|
|[C](tasks/income-M02-C/change.json)|由单月扩展至两月累计。|[题面](tasks/income-M02-C/before/instruction.md)|[答案](oracle/income-M02-C/before/expected.json)|[题面](tasks/income-M02-C/after/instruction.md)|[答案](oracle/income-M02-C/after/expected.json)|

### M03 关键词位置

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M03-A/change.json)|将过账条件移至末段。|[题面](tasks/income-M03-A/before/instruction.md)|[答案](oracle/income-M03-A/before/expected.json)|[题面](tasks/income-M03-A/after/instruction.md)|[答案](oracle/income-M03-A/after/expected.json)|
|[B](tasks/income-M03-B/change.json)|将过账条件移至末段。|[题面](tasks/income-M03-B/before/instruction.md)|[答案](oracle/income-M03-B/before/expected.json)|[题面](tasks/income-M03-B/after/instruction.md)|[答案](oracle/income-M03-B/after/expected.json)|
|[C](tasks/income-M03-C/change.json)|将过账条件移至末段。|[题面](tasks/income-M03-C/before/instruction.md)|[答案](oracle/income-M03-C/before/expected.json)|[题面](tasks/income-M03-C/after/instruction.md)|[答案](oracle/income-M03-C/after/expected.json)|

### M04 方法

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M04-A/change.json)|按退回前收入计算改为扣除销售退回后计算。|[题面](tasks/income-M04-A/before/instruction.md)|[答案](oracle/income-M04-A/before/expected.json)|[题面](tasks/income-M04-A/after/instruction.md)|[答案](oracle/income-M04-A/after/expected.json)|
|[B](tasks/income-M04-B/change.json)|按退回前收入计算改为扣除销售退回后计算。|[题面](tasks/income-M04-B/before/instruction.md)|[答案](oracle/income-M04-B/before/expected.json)|[题面](tasks/income-M04-B/after/instruction.md)|[答案](oracle/income-M04-B/after/expected.json)|
|[C](tasks/income-M04-C/change.json)|按退回前收入计算改为扣除销售退回后计算。|[题面](tasks/income-M04-C/before/instruction.md)|[答案](oracle/income-M04-C/before/expected.json)|[题面](tasks/income-M04-C/after/instruction.md)|[答案](oracle/income-M04-C/after/expected.json)|

### M05 关系

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M05-A/change.json)|将 E 科目的归属从管理费用改为营业成本。|[题面](tasks/income-M05-A/before/instruction.md)|[答案](oracle/income-M05-A/before/expected.json)|[题面](tasks/income-M05-A/after/instruction.md)|[答案](oracle/income-M05-A/after/expected.json)|
|[B](tasks/income-M05-B/change.json)|将 E 科目的归属从管理费用改为营业成本。|[题面](tasks/income-M05-B/before/instruction.md)|[答案](oracle/income-M05-B/before/expected.json)|[题面](tasks/income-M05-B/after/instruction.md)|[答案](oracle/income-M05-B/after/expected.json)|
|[C](tasks/income-M05-C/change.json)|将 E 科目的归属从管理费用改为营业成本。|[题面](tasks/income-M05-C/before/instruction.md)|[答案](oracle/income-M05-C/before/expected.json)|[题面](tasks/income-M05-C/after/instruction.md)|[答案](oracle/income-M05-C/after/expected.json)|

### M06 效率要求

financial-statements 的损益表列示收入、营业成本及毛利。退回前与退回后比较为模拟内部管理口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/income-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/income-M06-A/before/instruction.md)|[答案](oracle/income-M06-A/before/expected.json)|[题面](tasks/income-M06-A/after/instruction.md)|[答案](oracle/income-M06-A/after/expected.json)|
|[B](tasks/income-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/income-M06-B/before/instruction.md)|[答案](oracle/income-M06-B/before/expected.json)|[题面](tasks/income-M06-B/after/instruction.md)|[答案](oracle/income-M06-B/after/expected.json)|
|[C](tasks/income-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/income-M06-C/before/instruction.md)|[答案](oracle/income-M06-C/before/expected.json)|[题面](tasks/income-M06-C/after/instruction.md)|[答案](oracle/income-M06-C/after/expected.json)|

## 政企服务 · 企业办件数据复核

[validate-data](skills/validate-data/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/README.md)

### M01 数据

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M01-A/change.json)|办结状态从文本编码切换至数字编码。|[题面](tasks/filing-M01-A/before/instruction.md)|[答案](oracle/filing-M01-A/before/expected.json)|[题面](tasks/filing-M01-A/after/instruction.md)|[答案](oracle/filing-M01-A/after/expected.json)|
|[B](tasks/filing-M01-B/change.json)|办结状态从文本编码切换至数字编码。|[题面](tasks/filing-M01-B/before/instruction.md)|[答案](oracle/filing-M01-B/before/expected.json)|[题面](tasks/filing-M01-B/after/instruction.md)|[答案](oracle/filing-M01-B/after/expected.json)|
|[C](tasks/filing-M01-C/change.json)|办结状态从文本编码切换至数字编码。|[题面](tasks/filing-M01-C/before/instruction.md)|[答案](oracle/filing-M01-C/before/expected.json)|[题面](tasks/filing-M01-C/after/instruction.md)|[答案](oracle/filing-M01-C/after/expected.json)|

### M02 要求

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M02-A/change.json)|从全部办结记录改为统计 2 天内办结的记录，含当天数。|[题面](tasks/filing-M02-A/before/instruction.md)|[答案](oracle/filing-M02-A/before/expected.json)|[题面](tasks/filing-M02-A/after/instruction.md)|[答案](oracle/filing-M02-A/after/expected.json)|
|[B](tasks/filing-M02-B/change.json)|从全部办结记录改为统计 3 天内办结的记录，含当天数。|[题面](tasks/filing-M02-B/before/instruction.md)|[答案](oracle/filing-M02-B/before/expected.json)|[题面](tasks/filing-M02-B/after/instruction.md)|[答案](oracle/filing-M02-B/after/expected.json)|
|[C](tasks/filing-M02-C/change.json)|从全部办结记录改为统计 5 天内办结的记录，含当天数。|[题面](tasks/filing-M02-C/before/instruction.md)|[答案](oracle/filing-M02-C/before/expected.json)|[题面](tasks/filing-M02-C/after/instruction.md)|[答案](oracle/filing-M02-C/after/expected.json)|

### M03 关键词位置

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M03-A/change.json)|将排除演练办件的条件移到题面末尾。|[题面](tasks/filing-M03-A/before/instruction.md)|[答案](oracle/filing-M03-A/before/expected.json)|[题面](tasks/filing-M03-A/after/instruction.md)|[答案](oracle/filing-M03-A/after/expected.json)|
|[B](tasks/filing-M03-B/change.json)|将排除演练办件的条件移到题面末尾。|[题面](tasks/filing-M03-B/before/instruction.md)|[答案](oracle/filing-M03-B/before/expected.json)|[题面](tasks/filing-M03-B/after/instruction.md)|[答案](oracle/filing-M03-B/after/expected.json)|
|[C](tasks/filing-M03-C/change.json)|将排除演练办件的条件移到题面末尾。|[题面](tasks/filing-M03-C/before/instruction.md)|[答案](oracle/filing-M03-C/before/expected.json)|[题面](tasks/filing-M03-C/after/instruction.md)|[答案](oracle/filing-M03-C/after/expected.json)|

### M04 方法

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M04-A/change.json)|办结统计改按申请号去重，重复上报只算一次。|[题面](tasks/filing-M04-A/before/instruction.md)|[答案](oracle/filing-M04-A/before/expected.json)|[题面](tasks/filing-M04-A/after/instruction.md)|[答案](oracle/filing-M04-A/after/expected.json)|
|[B](tasks/filing-M04-B/change.json)|办结统计改按申请号去重，重复上报只算一次。|[题面](tasks/filing-M04-B/before/instruction.md)|[答案](oracle/filing-M04-B/before/expected.json)|[题面](tasks/filing-M04-B/after/instruction.md)|[答案](oracle/filing-M04-B/after/expected.json)|
|[C](tasks/filing-M04-C/change.json)|办结统计改按申请号去重，重复上报只算一次。|[题面](tasks/filing-M04-C/before/instruction.md)|[答案](oracle/filing-M04-C/before/expected.json)|[题面](tasks/filing-M04-C/after/instruction.md)|[答案](oracle/filing-M04-C/after/expected.json)|

### M05 关系

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M05-A/change.json)|部分窗口改归其他服务片区，按最新归属表复核。|[题面](tasks/filing-M05-A/before/instruction.md)|[答案](oracle/filing-M05-A/before/expected.json)|[题面](tasks/filing-M05-A/after/instruction.md)|[答案](oracle/filing-M05-A/after/expected.json)|
|[B](tasks/filing-M05-B/change.json)|部分窗口改归其他服务片区，按最新归属表复核。|[题面](tasks/filing-M05-B/before/instruction.md)|[答案](oracle/filing-M05-B/before/expected.json)|[题面](tasks/filing-M05-B/after/instruction.md)|[答案](oracle/filing-M05-B/after/expected.json)|
|[C](tasks/filing-M05-C/change.json)|部分窗口改归其他服务片区，按最新归属表复核。|[题面](tasks/filing-M05-C/before/instruction.md)|[答案](oracle/filing-M05-C/before/expected.json)|[题面](tasks/filing-M05-C/after/instruction.md)|[答案](oracle/filing-M05-C/after/expected.json)|

### M06 效率要求

validate-data 的 Review Methodology and Assumptions 和 Verify Calculations and Aggregations 强调核查纳入范围、指标定义与重算。企业办件台账及制度口径为合成场景。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/filing-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/filing-M06-A/before/instruction.md)|[答案](oracle/filing-M06-A/before/expected.json)|[题面](tasks/filing-M06-A/after/instruction.md)|[答案](oracle/filing-M06-A/after/expected.json)|
|[B](tasks/filing-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/filing-M06-B/before/instruction.md)|[答案](oracle/filing-M06-B/before/expected.json)|[题面](tasks/filing-M06-B/after/instruction.md)|[答案](oracle/filing-M06-B/after/expected.json)|
|[C](tasks/filing-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/filing-M06-C/before/instruction.md)|[答案](oracle/filing-M06-C/before/expected.json)|[题面](tasks/filing-M06-C/after/instruction.md)|[答案](oracle/filing-M06-C/after/expected.json)|

## 科学计算 · 观测站重复脉冲测时

[statistical-analysis](skills/statistical-analysis/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/statistical-analysis/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/README.md)

### M01 数据

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M01-A/change.json)|整数毫秒 → 十进制秒|[题面](tasks/station-M01-A/before/instruction.md)|[答案](oracle/station-M01-A/before/expected.json)|[题面](tasks/station-M01-A/after/instruction.md)|[答案](oracle/station-M01-A/after/expected.json)|
|[B](tasks/station-M01-B/change.json)|整数毫秒 → 十进制秒|[题面](tasks/station-M01-B/before/instruction.md)|[答案](oracle/station-M01-B/before/expected.json)|[题面](tasks/station-M01-B/after/instruction.md)|[答案](oracle/station-M01-B/after/expected.json)|
|[C](tasks/station-M01-C/change.json)|整数毫秒 → 十进制秒|[题面](tasks/station-M01-C/before/instruction.md)|[答案](oracle/station-M01-C/before/expected.json)|[题面](tasks/station-M01-C/after/instruction.md)|[答案](oracle/station-M01-C/after/expected.json)|

### M02 要求

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M02-A/change.json)|前 3 次测量 → 全部 5 次测量|[题面](tasks/station-M02-A/before/instruction.md)|[答案](oracle/station-M02-A/before/expected.json)|[题面](tasks/station-M02-A/after/instruction.md)|[答案](oracle/station-M02-A/after/expected.json)|
|[B](tasks/station-M02-B/change.json)|前 3 次测量 → 全部 5 次测量|[题面](tasks/station-M02-B/before/instruction.md)|[答案](oracle/station-M02-B/before/expected.json)|[题面](tasks/station-M02-B/after/instruction.md)|[答案](oracle/station-M02-B/after/expected.json)|
|[C](tasks/station-M02-C/change.json)|前 3 次测量 → 全部 5 次测量|[题面](tasks/station-M02-C/before/instruction.md)|[答案](oracle/station-M02-C/before/expected.json)|[题面](tasks/station-M02-C/after/instruction.md)|[答案](oracle/station-M02-C/after/expected.json)|

### M03 关键词位置

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M03-A/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/station-M03-A/before/instruction.md)|[答案](oracle/station-M03-A/before/expected.json)|[题面](tasks/station-M03-A/after/instruction.md)|[答案](oracle/station-M03-A/after/expected.json)|
|[B](tasks/station-M03-B/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/station-M03-B/before/instruction.md)|[答案](oracle/station-M03-B/before/expected.json)|[题面](tasks/station-M03-B/after/instruction.md)|[答案](oracle/station-M03-B/after/expected.json)|
|[C](tasks/station-M03-C/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/station-M03-C/before/instruction.md)|[答案](oracle/station-M03-C/before/expected.json)|[题面](tasks/station-M03-C/after/instruction.md)|[答案](oracle/station-M03-C/after/expected.json)|

### M04 方法

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M04-A/change.json)|算术均值 → 中位数|[题面](tasks/station-M04-A/before/instruction.md)|[答案](oracle/station-M04-A/before/expected.json)|[题面](tasks/station-M04-A/after/instruction.md)|[答案](oracle/station-M04-A/after/expected.json)|
|[B](tasks/station-M04-B/change.json)|算术均值 → 中位数|[题面](tasks/station-M04-B/before/instruction.md)|[答案](oracle/station-M04-B/before/expected.json)|[题面](tasks/station-M04-B/after/instruction.md)|[答案](oracle/station-M04-B/after/expected.json)|
|[C](tasks/station-M04-C/change.json)|算术均值 → 中位数|[题面](tasks/station-M04-C/before/instruction.md)|[答案](oracle/station-M04-C/before/expected.json)|[题面](tasks/station-M04-C/after/instruction.md)|[答案](oracle/station-M04-C/after/expected.json)|

### M05 关系

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M05-A/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/station-M05-A/before/instruction.md)|[答案](oracle/station-M05-A/before/expected.json)|[题面](tasks/station-M05-A/after/instruction.md)|[答案](oracle/station-M05-A/after/expected.json)|
|[B](tasks/station-M05-B/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/station-M05-B/before/instruction.md)|[答案](oracle/station-M05-B/before/expected.json)|[题面](tasks/station-M05-B/after/instruction.md)|[答案](oracle/station-M05-B/after/expected.json)|
|[C](tasks/station-M05-C/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/station-M05-C/before/instruction.md)|[答案](oracle/station-M05-C/before/expected.json)|[题面](tasks/station-M05-C/after/instruction.md)|[答案](oracle/station-M05-C/after/expected.json)|

### M06 效率要求

上游 statistical-analysis 的 Central Tendency 描述均值与中位数及异常值对统计量的影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/station-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/station-M06-A/before/instruction.md)|[答案](oracle/station-M06-A/before/expected.json)|[题面](tasks/station-M06-A/after/instruction.md)|[答案](oracle/station-M06-A/after/expected.json)|
|[B](tasks/station-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/station-M06-B/before/instruction.md)|[答案](oracle/station-M06-B/before/expected.json)|[题面](tasks/station-M06-B/after/instruction.md)|[答案](oracle/station-M06-B/after/expected.json)|
|[C](tasks/station-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/station-M06-C/before/instruction.md)|[答案](oracle/station-M06-C/before/expected.json)|[题面](tasks/station-M06-C/after/instruction.md)|[答案](oracle/station-M06-C/after/expected.json)|

## 工厂机器操控 · 伺服位移台离线阶跃回放

[simulation-metrics](skills/simulation-metrics/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/adaptive-cruise-control/environment/skills/simulation-metrics/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/adaptive-cruise-control/task.md)

### M01 数据

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M01-A/change.json)|毫米 → 微米|[题面](tasks/servo-M01-A/before/instruction.md)|[答案](oracle/servo-M01-A/before/expected.json)|[题面](tasks/servo-M01-A/after/instruction.md)|[答案](oracle/servo-M01-A/after/expected.json)|
|[B](tasks/servo-M01-B/change.json)|毫米 → 微米|[题面](tasks/servo-M01-B/before/instruction.md)|[答案](oracle/servo-M01-B/before/expected.json)|[题面](tasks/servo-M01-B/after/instruction.md)|[答案](oracle/servo-M01-B/after/expected.json)|
|[C](tasks/servo-M01-C/change.json)|毫米 → 微米|[题面](tasks/servo-M01-C/before/instruction.md)|[答案](oracle/servo-M01-C/before/expected.json)|[题面](tasks/servo-M01-C/after/instruction.md)|[答案](oracle/servo-M01-C/after/expected.json)|

### M02 要求

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M02-A/change.json)|报告所有试验 → 仅报告超调百分数达到下界的试验|[题面](tasks/servo-M02-A/before/instruction.md)|[答案](oracle/servo-M02-A/before/expected.json)|[题面](tasks/servo-M02-A/after/instruction.md)|[答案](oracle/servo-M02-A/after/expected.json)|
|[B](tasks/servo-M02-B/change.json)|报告所有试验 → 仅报告超调百分数达到下界的试验|[题面](tasks/servo-M02-B/before/instruction.md)|[答案](oracle/servo-M02-B/before/expected.json)|[题面](tasks/servo-M02-B/after/instruction.md)|[答案](oracle/servo-M02-B/after/expected.json)|
|[C](tasks/servo-M02-C/change.json)|报告所有试验 → 仅报告超调百分数达到下界的试验|[题面](tasks/servo-M02-C/before/instruction.md)|[答案](oracle/servo-M02-C/before/expected.json)|[题面](tasks/servo-M02-C/after/instruction.md)|[答案](oracle/servo-M02-C/after/expected.json)|

### M03 关键词位置

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M03-A/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/servo-M03-A/before/instruction.md)|[答案](oracle/servo-M03-A/before/expected.json)|[题面](tasks/servo-M03-A/after/instruction.md)|[答案](oracle/servo-M03-A/after/expected.json)|
|[B](tasks/servo-M03-B/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/servo-M03-B/before/instruction.md)|[答案](oracle/servo-M03-B/before/expected.json)|[题面](tasks/servo-M03-B/after/instruction.md)|[答案](oracle/servo-M03-B/after/expected.json)|
|[C](tasks/servo-M03-C/change.json)|移位指定测点的关键要求，数据及其余文字不变。|[题面](tasks/servo-M03-C/before/instruction.md)|[答案](oracle/servo-M03-C/before/expected.json)|[题面](tasks/servo-M03-C/after/instruction.md)|[答案](oracle/servo-M03-C/after/expected.json)|

### M04 方法

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M04-A/change.json)|峰值超调 → 末样本绝对偏差|[题面](tasks/servo-M04-A/before/instruction.md)|[答案](oracle/servo-M04-A/before/expected.json)|[题面](tasks/servo-M04-A/after/instruction.md)|[答案](oracle/servo-M04-A/after/expected.json)|
|[B](tasks/servo-M04-B/change.json)|峰值超调 → 末样本绝对偏差|[题面](tasks/servo-M04-B/before/instruction.md)|[答案](oracle/servo-M04-B/before/expected.json)|[题面](tasks/servo-M04-B/after/instruction.md)|[答案](oracle/servo-M04-B/after/expected.json)|
|[C](tasks/servo-M04-C/change.json)|峰值超调 → 末样本绝对偏差|[题面](tasks/servo-M04-C/before/instruction.md)|[答案](oracle/servo-M04-C/before/expected.json)|[题面](tasks/servo-M04-C/after/instruction.md)|[答案](oracle/servo-M04-C/after/expected.json)|

### M05 关系

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M05-A/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/servo-M05-A/before/instruction.md)|[答案](oracle/servo-M05-A/before/expected.json)|[题面](tasks/servo-M05-A/after/instruction.md)|[答案](oracle/servo-M05-A/after/expected.json)|
|[B](tasks/servo-M05-B/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/servo-M05-B/before/instruction.md)|[答案](oracle/servo-M05-B/before/expected.json)|[题面](tasks/servo-M05-B/after/instruction.md)|[答案](oracle/servo-M05-B/after/expected.json)|
|[C](tasks/servo-M05-C/change.json)|变更记录与测点的对应表，依照当前映射计算。|[题面](tasks/servo-M05-C/before/instruction.md)|[答案](oracle/servo-M05-C/before/expected.json)|[题面](tasks/servo-M05-C/after/instruction.md)|[答案](oracle/servo-M05-C/after/expected.json)|

### M06 效率要求

上游 simulation-metrics 的 Overshoot 和 Steady-State Error。将离散响应统计迁移到伺服台仿真，末值口径由本题定义。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/servo-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/servo-M06-A/before/instruction.md)|[答案](oracle/servo-M06-A/before/expected.json)|[题面](tasks/servo-M06-A/after/instruction.md)|[答案](oracle/servo-M06-A/after/expected.json)|
|[B](tasks/servo-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/servo-M06-B/before/instruction.md)|[答案](oracle/servo-M06-B/before/expected.json)|[题面](tasks/servo-M06-B/after/instruction.md)|[答案](oracle/servo-M06-B/after/expected.json)|
|[C](tasks/servo-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/servo-M06-C/before/instruction.md)|[答案](oracle/servo-M06-C/before/expected.json)|[题面](tasks/servo-M06-C/after/instruction.md)|[答案](oracle/servo-M06-C/after/expected.json)|

## 金融 · 预付费用分摊与月末入账

[journal-entry-prep](skills/journal-entry-prep/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/journal-entry-prep/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)

### M01 数据

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M01-A/change.json)|预付金额从元改列为分。|[题面](tasks/prepaid-M01-A/before/instruction.md)|[答案](oracle/prepaid-M01-A/before/expected.json)|[题面](tasks/prepaid-M01-A/after/instruction.md)|[答案](oracle/prepaid-M01-A/after/expected.json)|
|[B](tasks/prepaid-M01-B/change.json)|预付金额从元改列为分。|[题面](tasks/prepaid-M01-B/before/instruction.md)|[答案](oracle/prepaid-M01-B/before/expected.json)|[题面](tasks/prepaid-M01-B/after/instruction.md)|[答案](oracle/prepaid-M01-B/after/expected.json)|
|[C](tasks/prepaid-M01-C/change.json)|预付金额从元改列为分。|[题面](tasks/prepaid-M01-C/before/instruction.md)|[答案](oracle/prepaid-M01-C/before/expected.json)|[题面](tasks/prepaid-M01-C/after/instruction.md)|[答案](oracle/prepaid-M01-C/after/expected.json)|

### M02 要求

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M02-A/change.json)|费用汇总从全部合同类型收窄到维护合同。|[题面](tasks/prepaid-M02-A/before/instruction.md)|[答案](oracle/prepaid-M02-A/before/expected.json)|[题面](tasks/prepaid-M02-A/after/instruction.md)|[答案](oracle/prepaid-M02-A/after/expected.json)|
|[B](tasks/prepaid-M02-B/change.json)|费用汇总从全部合同类型收窄到维护合同。|[题面](tasks/prepaid-M02-B/before/instruction.md)|[答案](oracle/prepaid-M02-B/before/expected.json)|[题面](tasks/prepaid-M02-B/after/instruction.md)|[答案](oracle/prepaid-M02-B/after/expected.json)|
|[C](tasks/prepaid-M02-C/change.json)|费用汇总从全部合同类型收窄到维护合同。|[题面](tasks/prepaid-M02-C/before/instruction.md)|[答案](oracle/prepaid-M02-C/before/expected.json)|[题面](tasks/prepaid-M02-C/after/instruction.md)|[答案](oracle/prepaid-M02-C/after/expected.json)|

### M03 关键词位置

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M03-A/change.json)|把只计生效合同的要求移至末段。|[题面](tasks/prepaid-M03-A/before/instruction.md)|[答案](oracle/prepaid-M03-A/before/expected.json)|[题面](tasks/prepaid-M03-A/after/instruction.md)|[答案](oracle/prepaid-M03-A/after/expected.json)|
|[B](tasks/prepaid-M03-B/change.json)|把只计生效合同的要求移至末段。|[题面](tasks/prepaid-M03-B/before/instruction.md)|[答案](oracle/prepaid-M03-B/before/expected.json)|[题面](tasks/prepaid-M03-B/after/instruction.md)|[答案](oracle/prepaid-M03-B/after/expected.json)|
|[C](tasks/prepaid-M03-C/change.json)|把只计生效合同的要求移至末段。|[题面](tasks/prepaid-M03-C/before/instruction.md)|[答案](oracle/prepaid-M03-C/before/expected.json)|[题面](tasks/prepaid-M03-C/after/instruction.md)|[答案](oracle/prepaid-M03-C/after/expected.json)|

### M04 方法

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M04-A/change.json)|按受益月数均摊改为按当月实际使用份额摊销。|[题面](tasks/prepaid-M04-A/before/instruction.md)|[答案](oracle/prepaid-M04-A/before/expected.json)|[题面](tasks/prepaid-M04-A/after/instruction.md)|[答案](oracle/prepaid-M04-A/after/expected.json)|
|[B](tasks/prepaid-M04-B/change.json)|按受益月数均摊改为按当月实际使用份额摊销。|[题面](tasks/prepaid-M04-B/before/instruction.md)|[答案](oracle/prepaid-M04-B/before/expected.json)|[题面](tasks/prepaid-M04-B/after/instruction.md)|[答案](oracle/prepaid-M04-B/after/expected.json)|
|[C](tasks/prepaid-M04-C/change.json)|按受益月数均摊改为按当月实际使用份额摊销。|[题面](tasks/prepaid-M04-C/before/instruction.md)|[答案](oracle/prepaid-M04-C/before/expected.json)|[题面](tasks/prepaid-M04-C/after/instruction.md)|[答案](oracle/prepaid-M04-C/after/expected.json)|

### M05 关系

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M05-A/change.json)|合同的费用承担部门改派，仍只生成北部的分录。|[题面](tasks/prepaid-M05-A/before/instruction.md)|[答案](oracle/prepaid-M05-A/before/expected.json)|[题面](tasks/prepaid-M05-A/after/instruction.md)|[答案](oracle/prepaid-M05-A/after/expected.json)|
|[B](tasks/prepaid-M05-B/change.json)|合同的费用承担部门改派，仍只生成北部的分录。|[题面](tasks/prepaid-M05-B/before/instruction.md)|[答案](oracle/prepaid-M05-B/before/expected.json)|[题面](tasks/prepaid-M05-B/after/instruction.md)|[答案](oracle/prepaid-M05-B/after/expected.json)|
|[C](tasks/prepaid-M05-C/change.json)|合同的费用承担部门改派，仍只生成北部的分录。|[题面](tasks/prepaid-M05-C/before/instruction.md)|[答案](oracle/prepaid-M05-C/before/expected.json)|[题面](tasks/prepaid-M05-C/after/instruction.md)|[答案](oracle/prepaid-M05-C/after/expected.json)|

### M06 效率要求

journal-entry-prep 的 Prepaid Expense Amortization 涵盖受益期间、月摊销额及借贷方向。用量分配及部门归属为模拟业务约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/prepaid-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/prepaid-M06-A/before/instruction.md)|[答案](oracle/prepaid-M06-A/before/expected.json)|[题面](tasks/prepaid-M06-A/after/instruction.md)|[答案](oracle/prepaid-M06-A/after/expected.json)|
|[B](tasks/prepaid-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/prepaid-M06-B/before/instruction.md)|[答案](oracle/prepaid-M06-B/before/expected.json)|[题面](tasks/prepaid-M06-B/after/instruction.md)|[答案](oracle/prepaid-M06-B/after/expected.json)|
|[C](tasks/prepaid-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/prepaid-M06-C/before/instruction.md)|[答案](oracle/prepaid-M06-C/before/expected.json)|[题面](tasks/prepaid-M06-C/after/instruction.md)|[答案](oracle/prepaid-M06-C/after/expected.json)|

## 政企服务 · 航天项目办公室年度预算复核

[data-reconciliation](skills/data-reconciliation/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/task.md)

### M01 数据

Recovery Strategy 的缺项识别和可解性判断，原任务用 ??? 标记缺项。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M01-A/change.json)|项目预算只用 ??? 标记缺项。 → 另一套导出模板引入不同的缺项标记。|[题面](tasks/budget-M01-A/before/instruction.md)|[答案](oracle/budget-M01-A/before/expected.json)|[题面](tasks/budget-M01-A/after/instruction.md)|[答案](oracle/budget-M01-A/after/expected.json)|
|[B](tasks/budget-M01-B/change.json)|项目预算只用 ??? 标记缺项。 → 另一套导出模板引入不同的缺项标记。|[题面](tasks/budget-M01-B/before/instruction.md)|[答案](oracle/budget-M01-B/before/expected.json)|[题面](tasks/budget-M01-B/after/instruction.md)|[答案](oracle/budget-M01-B/after/expected.json)|
|[C](tasks/budget-M01-C/change.json)|项目预算只用 ??? 标记缺项。 → 另一套导出模板引入不同的缺项标记。|[题面](tasks/budget-M01-C/before/instruction.md)|[答案](oracle/budget-M01-C/before/expected.json)|[题面](tasks/budget-M01-C/after/instruction.md)|[答案](oracle/budget-M01-C/after/expected.json)|

### M02 要求

Cross-Validation 要求核对汇总约束。以原题分析指标的财年范围争议为依据。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M02-A/change.json)|Growth Analysis!B8 统计 FY2019 至 FY2023 的年均预算。 → 年均预算范围纳入 FY2024。|[题面](tasks/budget-M02-A/before/instruction.md)|[答案](oracle/budget-M02-A/before/expected.json)|[题面](tasks/budget-M02-A/after/instruction.md)|[答案](oracle/budget-M02-A/after/expected.json)|
|[B](tasks/budget-M02-B/change.json)|Growth Analysis!B8 统计 FY2019 至 FY2023 的年均预算。 → 年均预算范围纳入 FY2024。|[题面](tasks/budget-M02-B/before/instruction.md)|[答案](oracle/budget-M02-B/before/expected.json)|[题面](tasks/budget-M02-B/after/instruction.md)|[答案](oracle/budget-M02-B/after/expected.json)|
|[C](tasks/budget-M02-C/change.json)|Growth Analysis!B8 统计 FY2019 至 FY2023 的年均预算。 → 年均预算范围纳入 FY2024。|[题面](tasks/budget-M02-C/before/instruction.md)|[答案](oracle/budget-M02-C/before/expected.json)|[题面](tasks/budget-M02-C/after/instruction.md)|[答案](oracle/budget-M02-C/after/expected.json)|

### M03 关键词位置

Cross-Validation 核对分项与合计，需明确每财年汇总涉及的领域范围。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M03-A/change.json)|所属领域的筛选条件位于分析指标说明之前。 → 将同一句 Science 领域筛选条件移到题面末尾。|[题面](tasks/budget-M03-A/before/instruction.md)|[答案](oracle/budget-M03-A/before/expected.json)|[题面](tasks/budget-M03-A/after/instruction.md)|[答案](oracle/budget-M03-A/after/expected.json)|
|[B](tasks/budget-M03-B/change.json)|所属领域的筛选条件位于分析指标说明之前。 → 将同一句 Science 领域筛选条件移到题面末尾。|[题面](tasks/budget-M03-B/before/instruction.md)|[答案](oracle/budget-M03-B/before/expected.json)|[题面](tasks/budget-M03-B/after/instruction.md)|[答案](oracle/budget-M03-B/after/expected.json)|
|[C](tasks/budget-M03-C/change.json)|所属领域的筛选条件位于分析指标说明之前。 → 将同一句 Science 领域筛选条件移到题面末尾。|[题面](tasks/budget-M03-C/before/instruction.md)|[答案](oracle/budget-M03-C/before/expected.json)|[题面](tasks/budget-M03-C/after/instruction.md)|[答案](oracle/budget-M03-C/after/expected.json)|

### M04 方法

Year-over-Year Change 与 Compound Annual Growth Rate 对应两种增长口径。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M04-A/change.json)|使用五次年度同比增幅的算术平均。 → 改用首末财年间的复合年增长率。|[题面](tasks/budget-M04-A/before/instruction.md)|[答案](oracle/budget-M04-A/before/expected.json)|[题面](tasks/budget-M04-A/after/instruction.md)|[答案](oracle/budget-M04-A/after/expected.json)|
|[B](tasks/budget-M04-B/change.json)|使用五次年度同比增幅的算术平均。 → 改用首末财年间的复合年增长率。|[题面](tasks/budget-M04-B/before/instruction.md)|[答案](oracle/budget-M04-B/before/expected.json)|[题面](tasks/budget-M04-B/after/instruction.md)|[答案](oracle/budget-M04-B/after/expected.json)|
|[C](tasks/budget-M04-C/change.json)|使用五次年度同比增幅的算术平均。 → 改用首末财年间的复合年增长率。|[题面](tasks/budget-M04-C/before/instruction.md)|[答案](oracle/budget-M04-C/before/expected.json)|[题面](tasks/budget-M04-C/after/instruction.md)|[答案](oracle/budget-M04-C/after/expected.json)|

### M05 关系

Chain Dependencies 涉及跨表约束，需核对分项与汇总的一致性。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M05-A/change.json)|各项目在六个财年内归属不变。 → 部分项目的领域归属从指定财年起调整。|[题面](tasks/budget-M05-A/before/instruction.md)|[答案](oracle/budget-M05-A/before/expected.json)|[题面](tasks/budget-M05-A/after/instruction.md)|[答案](oracle/budget-M05-A/after/expected.json)|
|[B](tasks/budget-M05-B/change.json)|各项目在六个财年内归属不变。 → 部分项目的领域归属从指定财年起调整。|[题面](tasks/budget-M05-B/before/instruction.md)|[答案](oracle/budget-M05-B/before/expected.json)|[题面](tasks/budget-M05-B/after/instruction.md)|[答案](oracle/budget-M05-B/after/expected.json)|
|[C](tasks/budget-M05-C/change.json)|各项目在六个财年内归属不变。 → 部分项目的领域归属从指定财年起调整。|[题面](tasks/budget-M05-C/before/instruction.md)|[答案](oracle/budget-M05-C/before/expected.json)|[题面](tasks/budget-M05-C/after/instruction.md)|[答案](oracle/budget-M05-C/after/expected.json)|

### M06 效率要求

整批执行 Recovery Strategy 中的跨表恢复和复核流程。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/budget-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/budget-M06-A/before/instruction.md)|[答案](oracle/budget-M06-A/before/expected.json)|[题面](tasks/budget-M06-A/after/instruction.md)|[答案](oracle/budget-M06-A/after/expected.json)|
|[B](tasks/budget-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/budget-M06-B/before/instruction.md)|[答案](oracle/budget-M06-B/before/expected.json)|[题面](tasks/budget-M06-B/after/instruction.md)|[答案](oracle/budget-M06-B/after/expected.json)|
|[C](tasks/budget-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/budget-M06-C/before/instruction.md)|[答案](oracle/budget-M06-C/before/expected.json)|[题面](tasks/budget-M06-C/after/instruction.md)|[答案](oracle/budget-M06-C/after/expected.json)|

## 政企服务 · 企业办事平台工单去重与派单

[ticket-triage](skills/ticket-triage/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/README.md)

### M01 数据

Parse the Issue、Duplicate Detection 需要识别同一事件的有效报告和先后顺序。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M01-A/change.json)|受理时间统一为 UTC+08:00 → 改用 UTC 的 Z 表示，部分批次混用两种表示。|[题面](tasks/ticket-M01-A/before/instruction.md)|[答案](oracle/ticket-M01-A/before/expected.json)|[题面](tasks/ticket-M01-A/after/instruction.md)|[答案](oracle/ticket-M01-A/after/expected.json)|
|[B](tasks/ticket-M01-B/change.json)|受理时间统一为 UTC+08:00 → 改用 UTC 的 Z 表示，部分批次混用两种表示。|[题面](tasks/ticket-M01-B/before/instruction.md)|[答案](oracle/ticket-M01-B/before/expected.json)|[题面](tasks/ticket-M01-B/after/instruction.md)|[答案](oracle/ticket-M01-B/after/expected.json)|
|[C](tasks/ticket-M01-C/change.json)|受理时间统一为 UTC+08:00 → 改用 UTC 的 Z 表示，部分批次混用两种表示。|[题面](tasks/ticket-M01-C/before/instruction.md)|[答案](oracle/ticket-M01-C/before/expected.json)|[题面](tasks/ticket-M01-C/after/instruction.md)|[答案](oracle/ticket-M01-C/after/expected.json)|

### M02 要求

Priority Framework 按影响分级。专报的取舍是大厅的业务要求。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M02-A/change.json)|派单清单包含全部级别 → 值班专报只列 P1 和 P2。|[题面](tasks/ticket-M02-A/before/instruction.md)|[答案](oracle/ticket-M02-A/before/expected.json)|[题面](tasks/ticket-M02-A/after/instruction.md)|[答案](oracle/ticket-M02-A/after/expected.json)|
|[B](tasks/ticket-M02-B/change.json)|派单清单包含全部级别 → 值班专报只列 P1 和 P2。|[题面](tasks/ticket-M02-B/before/instruction.md)|[答案](oracle/ticket-M02-B/before/expected.json)|[题面](tasks/ticket-M02-B/after/instruction.md)|[答案](oracle/ticket-M02-B/after/expected.json)|
|[C](tasks/ticket-M02-C/change.json)|派单清单包含全部级别 → 值班专报只列 P1 和 P2。|[题面](tasks/ticket-M02-C/before/instruction.md)|[答案](oracle/ticket-M02-C/before/expected.json)|[题面](tasks/ticket-M02-C/after/instruction.md)|[答案](oracle/ticket-M02-C/after/expected.json)|

### M03 关键词位置

Triage Best Practices 强调通读工单，Duplicate Detection 关注处理状态。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M03-A/change.json)|排除已办结工单的关键句从前部移至后文，规则逐字保留。|[题面](tasks/ticket-M03-A/before/instruction.md)|[答案](oracle/ticket-M03-A/before/expected.json)|[题面](tasks/ticket-M03-A/after/instruction.md)|[答案](oracle/ticket-M03-A/after/expected.json)|
|[B](tasks/ticket-M03-B/change.json)|排除已办结工单的关键句从前部移至后文，规则逐字保留。|[题面](tasks/ticket-M03-B/before/instruction.md)|[答案](oracle/ticket-M03-B/before/expected.json)|[题面](tasks/ticket-M03-B/after/instruction.md)|[答案](oracle/ticket-M03-B/after/expected.json)|
|[C](tasks/ticket-M03-C/change.json)|排除已办结工单的关键句从前部移至后文，规则逐字保留。|[题面](tasks/ticket-M03-C/before/instruction.md)|[答案](oracle/ticket-M03-C/before/expected.json)|[题面](tasks/ticket-M03-C/after/instruction.md)|[答案](oracle/ticket-M03-C/after/expected.json)|

### M04 方法

Duplicate Detection、Priority Escalation Triggers 涉及重复报告与多客户影响。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M04-A/change.json)|按单份报告最大阻塞人数评估 → 按企业分别取峰值后相加。|[题面](tasks/ticket-M04-A/before/instruction.md)|[答案](oracle/ticket-M04-A/before/expected.json)|[题面](tasks/ticket-M04-A/after/instruction.md)|[答案](oracle/ticket-M04-A/after/expected.json)|
|[B](tasks/ticket-M04-B/change.json)|按单份报告最大阻塞人数评估 → 按企业分别取峰值后相加。|[题面](tasks/ticket-M04-B/before/instruction.md)|[答案](oracle/ticket-M04-B/before/expected.json)|[题面](tasks/ticket-M04-B/after/instruction.md)|[答案](oracle/ticket-M04-B/after/expected.json)|
|[C](tasks/ticket-M04-C/change.json)|按单份报告最大阻塞人数评估 → 按企业分别取峰值后相加。|[题面](tasks/ticket-M04-C/before/instruction.md)|[答案](oracle/ticket-M04-C/before/expected.json)|[题面](tasks/ticket-M04-C/after/instruction.md)|[答案](oracle/ticket-M04-C/after/expected.json)|

### M05 关系

Determine Routing 根据工单划分受理队伍，分厅交接表是场景扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M05-A/change.json)|每个分厅和事项固定一支队伍 → 责任表加入生效时间不同的交接记录。|[题面](tasks/ticket-M05-A/before/instruction.md)|[答案](oracle/ticket-M05-A/before/expected.json)|[题面](tasks/ticket-M05-A/after/instruction.md)|[答案](oracle/ticket-M05-A/after/expected.json)|
|[B](tasks/ticket-M05-B/change.json)|每个分厅和事项固定一支队伍 → 责任表加入生效时间不同的交接记录。|[题面](tasks/ticket-M05-B/before/instruction.md)|[答案](oracle/ticket-M05-B/before/expected.json)|[题面](tasks/ticket-M05-B/after/instruction.md)|[答案](oracle/ticket-M05-B/after/expected.json)|
|[C](tasks/ticket-M05-C/change.json)|每个分厅和事项固定一支队伍 → 责任表加入生效时间不同的交接记录。|[题面](tasks/ticket-M05-C/before/instruction.md)|[答案](oracle/ticket-M05-C/before/expected.json)|[题面](tasks/ticket-M05-C/after/instruction.md)|[答案](oracle/ticket-M05-C/after/expected.json)|

### M06 效率要求

批量执行查重、分级和派单。外部交付时限与单个工单的响应 SLA 独立。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/ticket-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/ticket-M06-A/before/instruction.md)|[答案](oracle/ticket-M06-A/before/expected.json)|[题面](tasks/ticket-M06-A/after/instruction.md)|[答案](oracle/ticket-M06-A/after/expected.json)|
|[B](tasks/ticket-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/ticket-M06-B/before/instruction.md)|[答案](oracle/ticket-M06-B/before/expected.json)|[题面](tasks/ticket-M06-B/after/instruction.md)|[答案](oracle/ticket-M06-B/after/expected.json)|
|[C](tasks/ticket-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/ticket-M06-C/before/instruction.md)|[答案](oracle/ticket-M06-C/before/expected.json)|[题面](tasks/ticket-M06-C/after/instruction.md)|[答案](oracle/ticket-M06-C/after/expected.json)|

## 科学计算 · 巡航仿真时序日志分析

[csv-processing](skills/csv-processing/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/task.md)

### M01 数据

Handling Missing Values 示例使用空串、NA 和 null 识别缺测，Accessing Data 展示非空筛选。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M01-A/change.json)|未检测到前车时，前车速度与车距留空。 → 采集端用 NA、null 或其他约定的缺测码表示同一批空值。|[题面](tasks/acc-M01-A/before/instruction.md)|[答案](oracle/acc-M01-A/before/expected.json)|[题面](tasks/acc-M01-A/after/instruction.md)|[答案](oracle/acc-M01-A/after/expected.json)|
|[B](tasks/acc-M01-B/change.json)|未检测到前车时，前车速度与车距留空。 → 采集端用 NA、null 或其他约定的缺测码表示同一批空值。|[题面](tasks/acc-M01-B/before/instruction.md)|[答案](oracle/acc-M01-B/before/expected.json)|[题面](tasks/acc-M01-B/after/instruction.md)|[答案](oracle/acc-M01-B/after/expected.json)|
|[C](tasks/acc-M01-C/change.json)|未检测到前车时，前车速度与车距留空。 → 采集端用 NA、null 或其他约定的缺测码表示同一批空值。|[题面](tasks/acc-M01-C/before/instruction.md)|[答案](oracle/acc-M01-C/before/expected.json)|[题面](tasks/acc-M01-C/after/instruction.md)|[答案](oracle/acc-M01-C/after/expected.json)|

### M02 要求

Accessing Data 提供时间列大于等于 30 且小于 60 的联合条件筛选。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M02-A/change.json)|仅汇报 30 秒至 60 秒前的有效观测。 → 将汇报窗口延长到 90 秒前，起点不变。|[题面](tasks/acc-M02-A/before/instruction.md)|[答案](oracle/acc-M02-A/before/expected.json)|[题面](tasks/acc-M02-A/after/instruction.md)|[答案](oracle/acc-M02-A/after/expected.json)|
|[B](tasks/acc-M02-B/change.json)|仅汇报 30 秒至 60 秒前的有效观测。 → 将汇报窗口延长到 90 秒前，起点不变。|[题面](tasks/acc-M02-B/before/instruction.md)|[答案](oracle/acc-M02-B/before/expected.json)|[题面](tasks/acc-M02-B/after/instruction.md)|[答案](oracle/acc-M02-B/after/expected.json)|
|[C](tasks/acc-M02-C/change.json)|仅汇报 30 秒至 60 秒前的有效观测。 → 将汇报窗口延长到 90 秒前，起点不变。|[题面](tasks/acc-M02-C/before/instruction.md)|[答案](oracle/acc-M02-C/before/expected.json)|[题面](tasks/acc-M02-C/after/instruction.md)|[答案](oracle/acc-M02-C/after/expected.json)|

### M03 关键词位置

Accessing Data 展示时间筛选与有效记录选择，移位后仍须符合这两个条件。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M03-A/change.json)|统计窗口与有效样本条件在速度差定义前。 → 把同一句统计条件移至题面末尾。|[题面](tasks/acc-M03-A/before/instruction.md)|[答案](oracle/acc-M03-A/before/expected.json)|[题面](tasks/acc-M03-A/after/instruction.md)|[答案](oracle/acc-M03-A/after/expected.json)|
|[B](tasks/acc-M03-B/change.json)|统计窗口与有效样本条件在速度差定义前。 → 把同一句统计条件移至题面末尾。|[题面](tasks/acc-M03-B/before/instruction.md)|[答案](oracle/acc-M03-B/before/expected.json)|[题面](tasks/acc-M03-B/after/instruction.md)|[答案](oracle/acc-M03-B/after/expected.json)|
|[C](tasks/acc-M03-C/change.json)|统计窗口与有效样本条件在速度差定义前。 → 把同一句统计条件移至题面末尾。|[题面](tasks/acc-M03-C/before/instruction.md)|[答案](oracle/acc-M03-C/before/expected.json)|[题面](tasks/acc-M03-C/after/instruction.md)|[答案](oracle/acc-M03-C/after/expected.json)|

### M04 方法

Common Operations 包含两列求差及均值、极值等统计。均方根是对统计方法的扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M04-A/change.json)|用平均绝对差表示速度差的整体水平。 → 用均方根表示速度差的整体水平。|[题面](tasks/acc-M04-A/before/instruction.md)|[答案](oracle/acc-M04-A/before/expected.json)|[题面](tasks/acc-M04-A/after/instruction.md)|[答案](oracle/acc-M04-A/after/expected.json)|
|[B](tasks/acc-M04-B/change.json)|用平均绝对差表示速度差的整体水平。 → 用均方根表示速度差的整体水平。|[题面](tasks/acc-M04-B/before/instruction.md)|[答案](oracle/acc-M04-B/before/expected.json)|[题面](tasks/acc-M04-B/after/instruction.md)|[答案](oracle/acc-M04-B/after/expected.json)|
|[C](tasks/acc-M04-C/change.json)|用平均绝对差表示速度差的整体水平。 → 用均方根表示速度差的整体水平。|[题面](tasks/acc-M04-C/before/instruction.md)|[答案](oracle/acc-M04-C/before/expected.json)|[题面](tasks/acc-M04-C/after/instruction.md)|[答案](oracle/acc-M04-C/after/expected.json)|

### M05 关系

Reading CSV 和 Writing CSV 涉及读写时序数据。上游任务同时使用传感器表与仿真结果表，跨表时钟配对是新增要求。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M05-A/change.json)|传感器与仿真日志按相同时间戳配对。 → 按已知的记录延迟配对传感器和仿真日志。|[题面](tasks/acc-M05-A/before/instruction.md)|[答案](oracle/acc-M05-A/before/expected.json)|[题面](tasks/acc-M05-A/after/instruction.md)|[答案](oracle/acc-M05-A/after/expected.json)|
|[B](tasks/acc-M05-B/change.json)|传感器与仿真日志按相同时间戳配对。 → 按已知的记录延迟配对传感器和仿真日志。|[题面](tasks/acc-M05-B/before/instruction.md)|[答案](oracle/acc-M05-B/before/expected.json)|[题面](tasks/acc-M05-B/after/instruction.md)|[答案](oracle/acc-M05-B/after/expected.json)|
|[C](tasks/acc-M05-C/change.json)|传感器与仿真日志按相同时间戳配对。 → 按已知的记录延迟配对传感器和仿真日志。|[题面](tasks/acc-M05-C/before/instruction.md)|[答案](oracle/acc-M05-C/before/expected.json)|[题面](tasks/acc-M05-C/after/instruction.md)|[答案](oracle/acc-M05-C/after/expected.json)|

### M06 效率要求

Building Results Incrementally 展示逐项累积结果，Common Operations 提供按列统计。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/acc-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/acc-M06-A/before/instruction.md)|[答案](oracle/acc-M06-A/before/expected.json)|[题面](tasks/acc-M06-A/after/instruction.md)|[答案](oracle/acc-M06-A/after/expected.json)|
|[B](tasks/acc-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/acc-M06-B/before/instruction.md)|[答案](oracle/acc-M06-B/before/expected.json)|[题面](tasks/acc-M06-B/after/instruction.md)|[答案](oracle/acc-M06-B/after/expected.json)|
|[C](tasks/acc-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/acc-M06-C/before/instruction.md)|[答案](oracle/acc-M06-C/before/expected.json)|[题面](tasks/acc-M06-C/after/instruction.md)|[答案](oracle/acc-M06-C/after/expected.json)|

## 科学计算 · 水文站历史观测聚合

[flood-detection](skills/flood-detection/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/flood-risk-analysis/environment/skills/flood-detection/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/flood-risk-analysis/task.md)

### M01 数据

Best Practices 要求比较水位和阈值之前统一单位。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M01-A/change.json)|水位统一按米记录 → 改用厘米或混合单位，表示同一读数。|[题面](tasks/flood-M01-A/before/instruction.md)|[答案](oracle/flood-M01-A/before/expected.json)|[题面](tasks/flood-M01-A/after/instruction.md)|[答案](oracle/flood-M01-A/after/expected.json)|
|[B](tasks/flood-M01-B/change.json)|水位统一按米记录 → 改用厘米或混合单位，表示同一读数。|[题面](tasks/flood-M01-B/before/instruction.md)|[答案](oracle/flood-M01-B/before/expected.json)|[题面](tasks/flood-M01-B/after/instruction.md)|[答案](oracle/flood-M01-B/after/expected.json)|
|[C](tasks/flood-M01-C/change.json)|水位统一按米记录 → 改用厘米或混合单位，表示同一读数。|[题面](tasks/flood-M01-C/before/instruction.md)|[答案](oracle/flood-M01-C/before/expected.json)|[题面](tasks/flood-M01-C/after/instruction.md)|[答案](oracle/flood-M01-C/after/expected.json)|

### M02 要求

上游 task.md 和 Processing Multiple Stations 均保留至少一天的站点。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M02-A/change.json)|至少有一个达标日的站点 → 达标天数达到指定下限的站点。|[题面](tasks/flood-M02-A/before/instruction.md)|[答案](oracle/flood-M02-A/before/expected.json)|[题面](tasks/flood-M02-A/after/instruction.md)|[答案](oracle/flood-M02-A/after/expected.json)|
|[B](tasks/flood-M02-B/change.json)|至少有一个达标日的站点 → 达标天数达到指定下限的站点。|[题面](tasks/flood-M02-B/before/instruction.md)|[答案](oracle/flood-M02-B/before/expected.json)|[题面](tasks/flood-M02-B/after/instruction.md)|[答案](oracle/flood-M02-B/after/expected.json)|
|[C](tasks/flood-M02-C/change.json)|至少有一个达标日的站点 → 达标天数达到指定下限的站点。|[题面](tasks/flood-M02-C/before/instruction.md)|[答案](oracle/flood-M02-C/before/expected.json)|[题面](tasks/flood-M02-C/after/instruction.md)|[答案](oracle/flood-M02-C/after/expected.json)|

### M03 关键词位置

Best Practices 及原题只报告有达标日的站点。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M03-A/change.json)|站点入选条件由开头移至后文，文字和数据不变。|[题面](tasks/flood-M03-A/before/instruction.md)|[答案](oracle/flood-M03-A/before/expected.json)|[题面](tasks/flood-M03-A/after/instruction.md)|[答案](oracle/flood-M03-A/after/expected.json)|
|[B](tasks/flood-M03-B/change.json)|站点入选条件由开头移至后文，文字和数据不变。|[题面](tasks/flood-M03-B/before/instruction.md)|[答案](oracle/flood-M03-B/before/expected.json)|[题面](tasks/flood-M03-B/after/instruction.md)|[答案](oracle/flood-M03-B/after/expected.json)|
|[C](tasks/flood-M03-C/change.json)|站点入选条件由开头移至后文，文字和数据不变。|[题面](tasks/flood-M03-C/before/instruction.md)|[答案](oracle/flood-M03-C/before/expected.json)|[题面](tasks/flood-M03-C/after/instruction.md)|[答案](oracle/flood-M03-C/after/expected.json)|

### M04 方法

Why Daily Maximum? 区分捕捉峰值的最大值与趋势统计使用的平均值。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M04-A/change.json)|日最大值 → 日内观测值的算术平均数，重新统计历史水位达标天数。|[题面](tasks/flood-M04-A/before/instruction.md)|[答案](oracle/flood-M04-A/before/expected.json)|[题面](tasks/flood-M04-A/after/instruction.md)|[答案](oracle/flood-M04-A/after/expected.json)|
|[B](tasks/flood-M04-B/change.json)|日最大值 → 日内观测值的算术平均数，重新统计历史水位达标天数。|[题面](tasks/flood-M04-B/before/instruction.md)|[答案](oracle/flood-M04-B/before/expected.json)|[题面](tasks/flood-M04-B/after/instruction.md)|[答案](oracle/flood-M04-B/after/expected.json)|
|[C](tasks/flood-M04-C/change.json)|日最大值 → 日内观测值的算术平均数，重新统计历史水位达标天数。|[题面](tasks/flood-M04-C/before/instruction.md)|[答案](oracle/flood-M04-C/before/expected.json)|[题面](tasks/flood-M04-C/after/instruction.md)|[答案](oracle/flood-M04-C/after/expected.json)|

### M05 关系

Processing Multiple Stations 按站点查阈值，分区关系为本地派生。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M05-A/change.json)|按原始分区匹配阈值 → 调整部分站点所属分区，水位和分区阈值不变。|[题面](tasks/flood-M05-A/before/instruction.md)|[答案](oracle/flood-M05-A/before/expected.json)|[题面](tasks/flood-M05-A/after/instruction.md)|[答案](oracle/flood-M05-A/after/expected.json)|
|[B](tasks/flood-M05-B/change.json)|按原始分区匹配阈值 → 调整部分站点所属分区，水位和分区阈值不变。|[题面](tasks/flood-M05-B/before/instruction.md)|[答案](oracle/flood-M05-B/before/expected.json)|[题面](tasks/flood-M05-B/after/instruction.md)|[答案](oracle/flood-M05-B/after/expected.json)|
|[C](tasks/flood-M05-C/change.json)|按原始分区匹配阈值 → 调整部分站点所属分区，水位和分区阈值不变。|[题面](tasks/flood-M05-C/before/instruction.md)|[答案](oracle/flood-M05-C/before/expected.json)|[题面](tasks/flood-M05-C/after/instruction.md)|[答案](oracle/flood-M05-C/after/expected.json)|

### M06 效率要求

Processing Multiple Stations 对站点逐一聚合。时限为试点设置。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/flood-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/flood-M06-A/before/instruction.md)|[答案](oracle/flood-M06-A/before/expected.json)|[题面](tasks/flood-M06-A/after/instruction.md)|[答案](oracle/flood-M06-A/after/expected.json)|
|[B](tasks/flood-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/flood-M06-B/before/instruction.md)|[答案](oracle/flood-M06-B/before/expected.json)|[题面](tasks/flood-M06-B/after/instruction.md)|[答案](oracle/flood-M06-B/after/expected.json)|
|[C](tasks/flood-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/flood-M06-C/before/instruction.md)|[答案](oracle/flood-M06-C/before/expected.json)|[题面](tasks/flood-M06-C/after/instruction.md)|[答案](oracle/flood-M06-C/after/expected.json)|

## 工厂机器操控 · 回流焊工艺曲线离线复核

[reflow-profile-compliance-toolkit](skills/reflow-profile-compliance-toolkit/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-equipment-maintenance/environment/skills/reflow-profile-compliance-toolkit/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-equipment-maintenance/task.md)

### M01 数据

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M01-A/change.json)|采集时标从秒切换为毫秒，热曲线不变。|[题面](tasks/reflow-M01-A/before/instruction.md)|[答案](oracle/reflow-M01-A/before/expected.json)|[题面](tasks/reflow-M01-A/after/instruction.md)|[答案](oracle/reflow-M01-A/after/expected.json)|
|[B](tasks/reflow-M01-B/change.json)|采集时标从秒切换为毫秒，热曲线不变。|[题面](tasks/reflow-M01-B/before/instruction.md)|[答案](oracle/reflow-M01-B/before/expected.json)|[题面](tasks/reflow-M01-B/after/instruction.md)|[答案](oracle/reflow-M01-B/after/expected.json)|
|[C](tasks/reflow-M01-C/change.json)|采集时标从秒切换为毫秒，热曲线不变。|[题面](tasks/reflow-M01-C/before/instruction.md)|[答案](oracle/reflow-M01-C/before/expected.json)|[题面](tasks/reflow-M01-C/after/instruction.md)|[答案](oracle/reflow-M01-C/after/expected.json)|

### M02 要求

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M02-A/change.json)|审核时长窗口下限从 40 秒提高到 45 秒，仍包含边界。|[题面](tasks/reflow-M02-A/before/instruction.md)|[答案](oracle/reflow-M02-A/before/expected.json)|[题面](tasks/reflow-M02-A/after/instruction.md)|[答案](oracle/reflow-M02-A/after/expected.json)|
|[B](tasks/reflow-M02-B/change.json)|审核时长窗口下限从 40 秒提高到 46 秒，仍包含边界。|[题面](tasks/reflow-M02-B/before/instruction.md)|[答案](oracle/reflow-M02-B/before/expected.json)|[题面](tasks/reflow-M02-B/after/instruction.md)|[答案](oracle/reflow-M02-B/after/expected.json)|
|[C](tasks/reflow-M02-C/change.json)|审核时长窗口下限从 40 秒提高到 47 秒，仍包含边界。|[题面](tasks/reflow-M02-C/before/instruction.md)|[答案](oracle/reflow-M02-C/before/expected.json)|[题面](tasks/reflow-M02-C/after/instruction.md)|[答案](oracle/reflow-M02-C/after/expected.json)|

### M03 关键词位置

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M03-A/change.json)|只移动抽检炉次的筛选句。|[题面](tasks/reflow-M03-A/before/instruction.md)|[答案](oracle/reflow-M03-A/before/expected.json)|[题面](tasks/reflow-M03-A/after/instruction.md)|[答案](oracle/reflow-M03-A/after/expected.json)|
|[B](tasks/reflow-M03-B/change.json)|只移动抽检炉次的筛选句。|[题面](tasks/reflow-M03-B/before/instruction.md)|[答案](oracle/reflow-M03-B/before/expected.json)|[题面](tasks/reflow-M03-B/after/instruction.md)|[答案](oracle/reflow-M03-B/after/expected.json)|
|[C](tasks/reflow-M03-C/change.json)|只移动抽检炉次的筛选句。|[题面](tasks/reflow-M03-C/before/instruction.md)|[答案](oracle/reflow-M03-C/before/expected.json)|[题面](tasks/reflow-M03-C/after/instruction.md)|[答案](oracle/reflow-M03-C/after/expected.json)|

### M04 方法

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M04-A/change.json)|TAL 从左端点保持法切换到相邻样本线性插值。|[题面](tasks/reflow-M04-A/before/instruction.md)|[答案](oracle/reflow-M04-A/before/expected.json)|[题面](tasks/reflow-M04-A/after/instruction.md)|[答案](oracle/reflow-M04-A/after/expected.json)|
|[B](tasks/reflow-M04-B/change.json)|TAL 从左端点保持法切换到相邻样本线性插值。|[题面](tasks/reflow-M04-B/before/instruction.md)|[答案](oracle/reflow-M04-B/before/expected.json)|[题面](tasks/reflow-M04-B/after/instruction.md)|[答案](oracle/reflow-M04-B/after/expected.json)|
|[C](tasks/reflow-M04-C/change.json)|TAL 从左端点保持法切换到相邻样本线性插值。|[题面](tasks/reflow-M04-C/before/instruction.md)|[答案](oracle/reflow-M04-C/before/expected.json)|[题面](tasks/reflow-M04-C/after/instruction.md)|[答案](oracle/reflow-M04-C/after/expected.json)|

### M05 关系

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M05-A/change.json)|根据更新后的炉次与测点配对表重新确定审核范围。|[题面](tasks/reflow-M05-A/before/instruction.md)|[答案](oracle/reflow-M05-A/before/expected.json)|[题面](tasks/reflow-M05-A/after/instruction.md)|[答案](oracle/reflow-M05-A/after/expected.json)|
|[B](tasks/reflow-M05-B/change.json)|根据更新后的炉次与测点配对表重新确定审核范围。|[题面](tasks/reflow-M05-B/before/instruction.md)|[答案](oracle/reflow-M05-B/before/expected.json)|[题面](tasks/reflow-M05-B/after/instruction.md)|[答案](oracle/reflow-M05-B/after/expected.json)|
|[C](tasks/reflow-M05-C/change.json)|根据更新后的炉次与测点配对表重新确定审核范围。|[题面](tasks/reflow-M05-C/before/instruction.md)|[答案](oracle/reflow-M05-C/before/expected.json)|[题面](tasks/reflow-M05-C/after/instruction.md)|[答案](oracle/reflow-M05-C/after/expected.json)|

### M06 效率要求

原任务第 2 问计算 TAL。原件第 3、4 节提供越线插值、最冷点和并列裁决规则。窗口与有效测点表为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/reflow-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/reflow-M06-A/before/instruction.md)|[答案](oracle/reflow-M06-A/before/expected.json)|[题面](tasks/reflow-M06-A/after/instruction.md)|[答案](oracle/reflow-M06-A/after/expected.json)|
|[B](tasks/reflow-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/reflow-M06-B/before/instruction.md)|[答案](oracle/reflow-M06-B/before/expected.json)|[题面](tasks/reflow-M06-B/after/instruction.md)|[答案](oracle/reflow-M06-B/after/expected.json)|
|[C](tasks/reflow-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/reflow-M06-C/before/instruction.md)|[答案](oracle/reflow-M06-C/before/expected.json)|[题面](tasks/reflow-M06-C/after/instruction.md)|[答案](oracle/reflow-M06-C/after/expected.json)|

## 工厂机器操控 · 暖通设备阶跃响应仿真辨识

[first-order-model-fitting](skills/first-order-model-fitting/SKILL.md) · [原件](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/hvac-control/environment/skills/first-order-model-fitting/SKILL.md) · [上游场景](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/hvac-control/task.md)

### M01 数据

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M01-A/change.json)|采集日志由毫摄氏度改为摄氏度小数，标定表不变。|[题面](tasks/hvac-M01-A/before/instruction.md)|[答案](oracle/hvac-M01-A/before/expected.json)|[题面](tasks/hvac-M01-A/after/instruction.md)|[答案](oracle/hvac-M01-A/after/expected.json)|
|[B](tasks/hvac-M01-B/change.json)|采集日志由毫摄氏度改为摄氏度小数，标定表不变。|[题面](tasks/hvac-M01-B/before/instruction.md)|[答案](oracle/hvac-M01-B/before/expected.json)|[题面](tasks/hvac-M01-B/after/instruction.md)|[答案](oracle/hvac-M01-B/after/expected.json)|
|[C](tasks/hvac-M01-C/change.json)|采集日志由毫摄氏度改为摄氏度小数，标定表不变。|[题面](tasks/hvac-M01-C/before/instruction.md)|[答案](oracle/hvac-M01-C/before/expected.json)|[题面](tasks/hvac-M01-C/after/instruction.md)|[答案](oracle/hvac-M01-C/after/expected.json)|

### M02 要求

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M02-A/change.json)|辨识结果增报时间常数达到 15 秒的慢响应标记。|[题面](tasks/hvac-M02-A/before/instruction.md)|[答案](oracle/hvac-M02-A/before/expected.json)|[题面](tasks/hvac-M02-A/after/instruction.md)|[答案](oracle/hvac-M02-A/after/expected.json)|
|[B](tasks/hvac-M02-B/change.json)|辨识结果增报时间常数达到 15 秒的慢响应标记。|[题面](tasks/hvac-M02-B/before/instruction.md)|[答案](oracle/hvac-M02-B/before/expected.json)|[题面](tasks/hvac-M02-B/after/instruction.md)|[答案](oracle/hvac-M02-B/after/expected.json)|
|[C](tasks/hvac-M02-C/change.json)|辨识结果增报时间常数达到 15 秒的慢响应标记。|[题面](tasks/hvac-M02-C/before/instruction.md)|[答案](oracle/hvac-M02-C/before/expected.json)|[题面](tasks/hvac-M02-C/after/instruction.md)|[答案](oracle/hvac-M02-C/after/expected.json)|

### M03 关键词位置

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M03-A/change.json)|只移动目标试验的筛选句。|[题面](tasks/hvac-M03-A/before/instruction.md)|[答案](oracle/hvac-M03-A/before/expected.json)|[题面](tasks/hvac-M03-A/after/instruction.md)|[答案](oracle/hvac-M03-A/after/expected.json)|
|[B](tasks/hvac-M03-B/change.json)|只移动目标试验的筛选句。|[题面](tasks/hvac-M03-B/before/instruction.md)|[答案](oracle/hvac-M03-B/before/expected.json)|[题面](tasks/hvac-M03-B/after/instruction.md)|[答案](oracle/hvac-M03-B/after/expected.json)|
|[C](tasks/hvac-M03-C/change.json)|只移动目标试验的筛选句。|[题面](tasks/hvac-M03-C/before/instruction.md)|[答案](oracle/hvac-M03-C/before/expected.json)|[题面](tasks/hvac-M03-C/after/instruction.md)|[答案](oracle/hvac-M03-C/after/expected.json)|

### M04 方法

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M04-A/change.json)|时间常数从 63.2% 到达时间改按半升温时间除以 ln(2) 估计。|[题面](tasks/hvac-M04-A/before/instruction.md)|[答案](oracle/hvac-M04-A/before/expected.json)|[题面](tasks/hvac-M04-A/after/instruction.md)|[答案](oracle/hvac-M04-A/after/expected.json)|
|[B](tasks/hvac-M04-B/change.json)|时间常数从 63.2% 到达时间改按半升温时间除以 ln(2) 估计。|[题面](tasks/hvac-M04-B/before/instruction.md)|[答案](oracle/hvac-M04-B/before/expected.json)|[题面](tasks/hvac-M04-B/after/instruction.md)|[答案](oracle/hvac-M04-B/after/expected.json)|
|[C](tasks/hvac-M04-C/change.json)|时间常数从 63.2% 到达时间改按半升温时间除以 ln(2) 估计。|[题面](tasks/hvac-M04-C/before/instruction.md)|[答案](oracle/hvac-M04-C/before/expected.json)|[题面](tasks/hvac-M04-C/after/instruction.md)|[答案](oracle/hvac-M04-C/after/expected.json)|

### M05 关系

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M05-A/change.json)|更新部分试验与指定测点的对应关系。|[题面](tasks/hvac-M05-A/before/instruction.md)|[答案](oracle/hvac-M05-A/before/expected.json)|[题面](tasks/hvac-M05-A/after/instruction.md)|[答案](oracle/hvac-M05-A/after/expected.json)|
|[B](tasks/hvac-M05-B/change.json)|更新部分试验与指定测点的对应关系。|[题面](tasks/hvac-M05-B/before/instruction.md)|[答案](oracle/hvac-M05-B/before/expected.json)|[题面](tasks/hvac-M05-B/after/instruction.md)|[答案](oracle/hvac-M05-B/after/expected.json)|
|[C](tasks/hvac-M05-C/change.json)|更新部分试验与指定测点的对应关系。|[题面](tasks/hvac-M05-C/before/instruction.md)|[答案](oracle/hvac-M05-C/before/expected.json)|[题面](tasks/hvac-M05-C/after/instruction.md)|[答案](oracle/hvac-M05-C/after/expected.json)|

### M06 效率要求

原任务的 calibration_log 与 estimated_params 环节。原件的阶跃响应方程、增益和 63.2% 到达时刻用于离线辨识。测点映射和日志为合成扩展。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/hvac-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/hvac-M06-A/before/instruction.md)|[答案](oracle/hvac-M06-A/before/expected.json)|[题面](tasks/hvac-M06-A/after/instruction.md)|[答案](oracle/hvac-M06-A/after/expected.json)|
|[B](tasks/hvac-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/hvac-M06-B/before/instruction.md)|[答案](oracle/hvac-M06-B/before/expected.json)|[题面](tasks/hvac-M06-B/after/instruction.md)|[答案](oracle/hvac-M06-B/after/expected.json)|
|[C](tasks/hvac-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/hvac-M06-C/before/instruction.md)|[答案](oracle/hvac-M06-C/before/expected.json)|[题面](tasks/hvac-M06-C/after/instruction.md)|[答案](oracle/hvac-M06-C/after/expected.json)|

## 金融 · 总账与银行流水对账

[reconciliation](skills/reconciliation/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)

### M01 数据

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M01-A/change.json)|流水的带符号整数分改为元，负数用括号表示。|[题面](tasks/recon-M01-A/before/instruction.md)|[答案](oracle/recon-M01-A/before/expected.json)|[题面](tasks/recon-M01-A/after/instruction.md)|[答案](oracle/recon-M01-A/after/expected.json)|
|[B](tasks/recon-M01-B/change.json)|流水的带符号整数分改为元，负数用括号表示。|[题面](tasks/recon-M01-B/before/instruction.md)|[答案](oracle/recon-M01-B/before/expected.json)|[题面](tasks/recon-M01-B/after/instruction.md)|[答案](oracle/recon-M01-B/after/expected.json)|
|[C](tasks/recon-M01-C/change.json)|流水的带符号整数分改为元，负数用括号表示。|[题面](tasks/recon-M01-C/before/instruction.md)|[答案](oracle/recon-M01-C/before/expected.json)|[题面](tasks/recon-M01-C/after/instruction.md)|[答案](oracle/recon-M01-C/after/expected.json)|

### M02 要求

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M02-A/change.json)|全部未平项改为只跟进账龄至少 31 天的未平项。|[题面](tasks/recon-M02-A/before/instruction.md)|[答案](oracle/recon-M02-A/before/expected.json)|[题面](tasks/recon-M02-A/after/instruction.md)|[答案](oracle/recon-M02-A/after/expected.json)|
|[B](tasks/recon-M02-B/change.json)|全部未平项改为只跟进账龄至少 61 天的未平项。|[题面](tasks/recon-M02-B/before/instruction.md)|[答案](oracle/recon-M02-B/before/expected.json)|[题面](tasks/recon-M02-B/after/instruction.md)|[答案](oracle/recon-M02-B/after/expected.json)|
|[C](tasks/recon-M02-C/change.json)|全部未平项改为只跟进账龄至少 90 天的未平项。|[题面](tasks/recon-M02-C/before/instruction.md)|[答案](oracle/recon-M02-C/before/expected.json)|[题面](tasks/recon-M02-C/after/instruction.md)|[答案](oracle/recon-M02-C/after/expected.json)|

### M03 关键词位置

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M03-A/change.json)|仅移动排除待入账记录的说明。|[题面](tasks/recon-M03-A/before/instruction.md)|[答案](oracle/recon-M03-A/before/expected.json)|[题面](tasks/recon-M03-A/after/instruction.md)|[答案](oracle/recon-M03-A/after/expected.json)|
|[B](tasks/recon-M03-B/change.json)|仅移动排除待入账记录的说明。|[题面](tasks/recon-M03-B/before/instruction.md)|[答案](oracle/recon-M03-B/before/expected.json)|[题面](tasks/recon-M03-B/after/instruction.md)|[答案](oracle/recon-M03-B/after/expected.json)|
|[C](tasks/recon-M03-C/change.json)|仅移动排除待入账记录的说明。|[题面](tasks/recon-M03-C/before/instruction.md)|[答案](oracle/recon-M03-C/before/expected.json)|[题面](tasks/recon-M03-C/after/instruction.md)|[答案](oracle/recon-M03-C/after/expected.json)|

### M04 方法

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M04-A/change.json)|敞口从净差额的绝对值改为逐组绝对差额之和。|[题面](tasks/recon-M04-A/before/instruction.md)|[答案](oracle/recon-M04-A/before/expected.json)|[题面](tasks/recon-M04-A/after/instruction.md)|[答案](oracle/recon-M04-A/after/expected.json)|
|[B](tasks/recon-M04-B/change.json)|敞口从净差额的绝对值改为逐组绝对差额之和。|[题面](tasks/recon-M04-B/before/instruction.md)|[答案](oracle/recon-M04-B/before/expected.json)|[题面](tasks/recon-M04-B/after/instruction.md)|[答案](oracle/recon-M04-B/after/expected.json)|
|[C](tasks/recon-M04-C/change.json)|敞口从净差额的绝对值改为逐组绝对差额之和。|[题面](tasks/recon-M04-C/before/instruction.md)|[答案](oracle/recon-M04-C/before/expected.json)|[题面](tasks/recon-M04-C/after/instruction.md)|[答案](oracle/recon-M04-C/after/expected.json)|

### M05 关系

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M05-A/change.json)|更新结算映射，将原来分列的收款流水合并到一个结算组。|[题面](tasks/recon-M05-A/before/instruction.md)|[答案](oracle/recon-M05-A/before/expected.json)|[题面](tasks/recon-M05-A/after/instruction.md)|[答案](oracle/recon-M05-A/after/expected.json)|
|[B](tasks/recon-M05-B/change.json)|更新结算映射，将原来分列的收款流水合并到一个结算组。|[题面](tasks/recon-M05-B/before/instruction.md)|[答案](oracle/recon-M05-B/before/expected.json)|[题面](tasks/recon-M05-B/after/instruction.md)|[答案](oracle/recon-M05-B/after/expected.json)|
|[C](tasks/recon-M05-C/change.json)|更新结算映射，将原来分列的收款流水合并到一个结算组。|[题面](tasks/recon-M05-C/before/instruction.md)|[答案](oracle/recon-M05-C/before/expected.json)|[题面](tasks/recon-M05-C/after/instruction.md)|[答案](oracle/recon-M05-C/after/expected.json)|

### M06 效率要求

reconciliation 的 Bank Reconciliation 与 Aging Analysis for Outstanding Items 涉及银行余额和总账核对、未平项账龄。结算映射及敞口口径为本题约定。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/recon-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/recon-M06-A/before/instruction.md)|[答案](oracle/recon-M06-A/before/expected.json)|[题面](tasks/recon-M06-A/after/instruction.md)|[答案](oracle/recon-M06-A/after/expected.json)|
|[B](tasks/recon-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/recon-M06-B/before/instruction.md)|[答案](oracle/recon-M06-B/before/expected.json)|[题面](tasks/recon-M06-B/after/instruction.md)|[答案](oracle/recon-M06-B/after/expected.json)|
|[C](tasks/recon-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/recon-M06-C/before/instruction.md)|[答案](oracle/recon-M06-C/before/expected.json)|[题面](tasks/recon-M06-C/after/instruction.md)|[答案](oracle/recon-M06-C/after/expected.json)|

## 金融 · 收入差异的价格与销量分解

[variance-analysis](skills/variance-analysis/SKILL.md) · [原件](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/variance-analysis/SKILL.md) · [上游场景](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/README.md)

### M01 数据

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M01-A/change.json)|部分或全部销量整数增加千位分隔符。|[题面](tasks/variance-M01-A/before/instruction.md)|[答案](oracle/variance-M01-A/before/expected.json)|[题面](tasks/variance-M01-A/after/instruction.md)|[答案](oracle/variance-M01-A/after/expected.json)|
|[B](tasks/variance-M01-B/change.json)|部分或全部销量整数增加千位分隔符。|[题面](tasks/variance-M01-B/before/instruction.md)|[答案](oracle/variance-M01-B/before/expected.json)|[题面](tasks/variance-M01-B/after/instruction.md)|[答案](oracle/variance-M01-B/after/expected.json)|
|[C](tasks/variance-M01-C/change.json)|部分或全部销量整数增加千位分隔符。|[题面](tasks/variance-M01-C/before/instruction.md)|[答案](oracle/variance-M01-C/before/expected.json)|[题面](tasks/variance-M01-C/after/instruction.md)|[答案](oracle/variance-M01-C/after/expected.json)|

### M02 要求

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M02-A/change.json)|从全部外销明细改为只计单行收入差异绝对值至少 1000 分的外销明细。|[题面](tasks/variance-M02-A/before/instruction.md)|[答案](oracle/variance-M02-A/before/expected.json)|[题面](tasks/variance-M02-A/after/instruction.md)|[答案](oracle/variance-M02-A/after/expected.json)|
|[B](tasks/variance-M02-B/change.json)|从全部外销明细改为只计单行收入差异绝对值至少 2400 分的外销明细。|[题面](tasks/variance-M02-B/before/instruction.md)|[答案](oracle/variance-M02-B/before/expected.json)|[题面](tasks/variance-M02-B/after/instruction.md)|[答案](oracle/variance-M02-B/after/expected.json)|
|[C](tasks/variance-M02-C/change.json)|从全部外销明细改为只计单行收入差异绝对值至少 650 分的外销明细。|[题面](tasks/variance-M02-C/before/instruction.md)|[答案](oracle/variance-M02-C/before/expected.json)|[题面](tasks/variance-M02-C/after/instruction.md)|[答案](oracle/variance-M02-C/after/expected.json)|

### M03 关键词位置

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M03-A/change.json)|只改变外销范围这句要求的位置。|[题面](tasks/variance-M03-A/before/instruction.md)|[答案](oracle/variance-M03-A/before/expected.json)|[题面](tasks/variance-M03-A/after/instruction.md)|[答案](oracle/variance-M03-A/after/expected.json)|
|[B](tasks/variance-M03-B/change.json)|只改变外销范围这句要求的位置。|[题面](tasks/variance-M03-B/before/instruction.md)|[答案](oracle/variance-M03-B/before/expected.json)|[题面](tasks/variance-M03-B/after/instruction.md)|[答案](oracle/variance-M03-B/after/expected.json)|
|[C](tasks/variance-M03-C/change.json)|只改变外销范围这句要求的位置。|[题面](tasks/variance-M03-C/before/instruction.md)|[答案](oracle/variance-M03-C/before/expected.json)|[题面](tasks/variance-M03-C/after/instruction.md)|[答案](oracle/variance-M03-C/after/expected.json)|

### M04 方法

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M04-A/change.json)|收入差异分解从先量后价改为先价后量。|[题面](tasks/variance-M04-A/before/instruction.md)|[答案](oracle/variance-M04-A/before/expected.json)|[题面](tasks/variance-M04-A/after/instruction.md)|[答案](oracle/variance-M04-A/after/expected.json)|
|[B](tasks/variance-M04-B/change.json)|收入差异分解从先量后价改为先价后量。|[题面](tasks/variance-M04-B/before/instruction.md)|[答案](oracle/variance-M04-B/before/expected.json)|[题面](tasks/variance-M04-B/after/instruction.md)|[答案](oracle/variance-M04-B/after/expected.json)|
|[C](tasks/variance-M04-C/change.json)|收入差异分解从先量后价改为先价后量。|[题面](tasks/variance-M04-C/before/instruction.md)|[答案](oracle/variance-M04-C/before/expected.json)|[题面](tasks/variance-M04-C/after/instruction.md)|[答案](oracle/variance-M04-C/after/expected.json)|

### M05 关系

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M05-A/change.json)|部分产品第二个月改归另一事业部，按对应月份汇总。|[题面](tasks/variance-M05-A/before/instruction.md)|[答案](oracle/variance-M05-A/before/expected.json)|[题面](tasks/variance-M05-A/after/instruction.md)|[答案](oracle/variance-M05-A/after/expected.json)|
|[B](tasks/variance-M05-B/change.json)|部分产品第二个月改归另一事业部，按对应月份汇总。|[题面](tasks/variance-M05-B/before/instruction.md)|[答案](oracle/variance-M05-B/before/expected.json)|[题面](tasks/variance-M05-B/after/instruction.md)|[答案](oracle/variance-M05-B/after/expected.json)|
|[C](tasks/variance-M05-C/change.json)|部分产品第二个月改归另一事业部，按对应月份汇总。|[题面](tasks/variance-M05-C/before/instruction.md)|[答案](oracle/variance-M05-C/before/expected.json)|[题面](tasks/variance-M05-C/after/instruction.md)|[答案](oracle/variance-M05-C/after/expected.json)|

### M06 效率要求

variance-analysis 的 Price / Volume Decomposition 给出先量后价公式，Materiality Thresholds and Investigation Triggers 讨论阈值。归属与反向分解为题设。

|批次|变化|原题|原答案|变更题|新答案|
|---|---|---|---|---|---|
|[A](tasks/variance-M06-A/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/variance-M06-A/before/instruction.md)|[答案](oracle/variance-M06-A/before/expected.json)|[题面](tasks/variance-M06-A/after/instruction.md)|[答案](oracle/variance-M06-A/after/expected.json)|
|[B](tasks/variance-M06-B/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/variance-M06-B/before/instruction.md)|[答案](oracle/variance-M06-B/before/expected.json)|[题面](tasks/variance-M06-B/after/instruction.md)|[答案](oracle/variance-M06-B/after/expected.json)|
|[C](tasks/variance-M06-C/change.json)|同一批数据的交付时限从 300 秒缩短至 120 秒。|[题面](tasks/variance-M06-C/before/instruction.md)|[答案](oracle/variance-M06-C/before/expected.json)|[题面](tasks/variance-M06-C/after/instruction.md)|[答案](oracle/variance-M06-C/after/expected.json)|
