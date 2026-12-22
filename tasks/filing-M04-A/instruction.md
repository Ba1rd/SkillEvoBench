政务服务中心发布前复核东片区的企业办结统计。待核报表写了 2 件。

排除演练办件，仅计 mode=real。

inputs/log.csv 每行一次上报。只统计办结状态（status 为 done 或 1）。按窗口 desk 查 inputs/area.csv 的归属，只计 area=East。

不限制耗时。按申请号 case 去重后计数，同号只算一次。

提交 result.json 对象，只含两个整数 count（核实件数）和 adjustment（核实件数减报表件数）。
