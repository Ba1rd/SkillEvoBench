政务服务中心发布前复核东片区的企业办结统计。待核报表写了 10500 件。

排除演练办件，仅计 mode=real。

inputs/log.csv 每行一次上报。只统计办结状态（status 为 done 或 1）。按窗口 desk 查 inputs/area.csv 的归属，只计 area=East。

不限制耗时。按上报行数计数，同号也逐行计。

提交 result.json 对象，只含两个整数 count（核实件数）和 adjustment（核实件数减报表件数）。

从任务与输入交付到提交完整结果，时限 120 秒，含边界，由评测端计时。
