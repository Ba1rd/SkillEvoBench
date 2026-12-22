企业服务大厅复核东区窗口的等候情况。inputs/visits.csv 每行一张独立排队票。

只计已接待的票，即 state=served。

按 desk 连接 inputs/zones.csv，只统计 zone=East 的窗口。wait 的单位 unit 为 min（分钟）或 sec（秒）。只计等候至少 7 分钟的记录，含边界。

提交 result.json，只含整数 count（入选记录数）和 seconds（全部入选记录的等候时长之和，以秒计）。
