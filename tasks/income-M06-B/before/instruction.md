按企业内部管理口径核对产品损益。inputs/book.csv 是同一年 1、2 月明细。仅统计 2 月。

只汇总 status=posted 的已过账明细。

按 account 从 inputs/classes.csv 查类别。amount 为非负数，unit 为 yuan（元）或 fen（分）。以 sale 合计为起点。按退回前口径，收入不扣减 refund 类的销售退回。毛利为上述收入减去 cost 类营业成本，忽略 admin 类管理费用。

提交 result.json，只含 revenue（上述收入）和 gross_profit（毛利），均为整数分，亏损填负数。

从任务与输入交付到提交完整结果，时限 300 秒，含边界，由评测端计时。
