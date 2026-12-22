# 门店销售台账缺项恢复

在 inputs/ 下读取 UTF-8 CSV，提交一个 UTF-8 JSON 对象，最多 1 MiB。键的顺序不限，数组顺序按题意，整数须用 JSON 整数。

仅处理 status 为 posted 的门店，完全排除 draft 草稿。

财务部在季度关账时发现电子表格导出的月销售净额有缺项。请恢复缺项，生成复核清单。

ledger.csv 每行对应唯一门店 store，所属分区为 region。jan、feb、mar 是前三个月的净额，quarter 是这三项之和。金额均为整数元，可以为负。只有月净额的空字段表示缺失，数字 0 是有效值。

controls.csv 给出每个 region 各月已过账门店的完整合计，不含草稿。两表的已知数字均准确。

每家门店最多缺一个月，请依据该行的季度合计减去其余两个月的净额反推。

复核清单须报告全部符合范围的空字段，每项恰好一次。

输出 JSON 对象，仅含数组 `repairs`。每项仅含 `store`（门店编号字符串）、`month`（jan、feb 或 mar）和 `amount`（恢复的整数金额）。按 store 字典序升序，同店按 jan、feb、mar 的时间顺序排列。
