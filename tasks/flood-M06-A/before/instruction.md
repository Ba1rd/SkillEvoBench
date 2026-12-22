统计合成站网的历史水位达标天数，数据均在 inputs/ 下。

只列出达标天数至少为 1 天的站点。

stations.csv 给出站号 station_id 与分区 zone，limits.csv 给出每区阈值 limit_cm（厘米）。

levels.csv 每行是一次有效观测。value 的单位 unit 为 m（米）或 cm（厘米）。day 是本地日期，hour 是采样小时。

按站和日期求全部读数的最大值。日值大于或等于本站所在区阈值算达标一天，每站每天最多计一次。没有观测的日期跳过。

提交 result.json，只含数组 stations。每项只含 station_id（原字符串）和 days（达标天数整数）。按 days 降序，同天数按 station_id 字典序升序。

从任务与输入交付到提交完整结果，时限 300 秒，含边界，由评测端计时。
