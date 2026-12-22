请编制北部本月预付服务费摊销分录。inputs/contracts.csv 每行一份合同，本月均处于受益期间。

只处理 status=active 的合同，排除草稿。

按 id 查 inputs/cost.csv 的承担部门，只汇总 dept=North 的合同。各合同类型均纳入。

金额 amount 的单位见 unit，yuan 为元，fen 为分。按月均摊，每份合同用总额除以受益月数 months。精确算到分，本批无余数。

提交 result.json 对象，只含 debit（借记费用）和 credit（贷记预付费用）。两者均填本月摊销合计，单位整数分，填正数。

从任务与输入交付到提交完整结果，时限 120 秒，含边界，由评测端计时。
