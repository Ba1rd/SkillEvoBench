请生成截至 2025-09-28 的银行对账跟进表，核对企业总账 GL 与银行流水 BANK 两侧的未平项。

仅使用 state=posted 的流水，排除 pending 记录。

inputs/entries.csv 的 id 是唯一流水号，side 表示来源，day 是记账日，amount 为有符号金额，入账为正、支出为负。unit=fen 表示整数分，unit=yuan 表示元，逗号是千位符，括号表示负数。

按 inputs/settlement.csv 的 id→group 匹配结算组。分组后计算每组 GL 合计减 BANK 合计，一侧无记录时该侧按零算。差额非零才是未平项。账龄是截止日与组内最早有效记账日之差，按自然日计算。

只统计账龄至少 90 天的未平项。敞口定义为全部入选组差额之和的绝对值。

提交 result.json 对象，仅包含 groups（入选组数）、net（入选组有符号差额之和）、exposure（敞口）和 oldest（入选组最大账龄，无入选组填 0）。全部字段均为整数，金额单位为分。
