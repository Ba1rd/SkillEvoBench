# 北区销售明细的筛选与排序

请提交 UTF-8 编码的 result.json，仅含下述结果对象。整数用 JSON 整数表示，数组按题意排列，对象字段顺序不限。

请核对北区销售明细。sales.csv 的 date、product、quantity、price、region 分别表示日期、商品、销量、单价和销售区域。文件为带表头的 UTF-8 CSV，销量是整数，若含逗号则逗号表示千位分隔符。

分组表 groups.csv 每行表示 region 属于 report_group。只纳入所属报表组包含 North 的销售记录，每条销售记录最多列一次。

将入选记录按销量从高到低排列，销量相同时保留原文件先后次序。每笔销售单列。

交付一个对象，仅含 total_rows 和 sales。total_rows 是 sales.csv 的全部数据行数，不计表头。sales 是入选明细数组，每项须含 row（原表数据行号，首条为 1）、product（商品名字符串）和 quantity（整数件数）。只保留上述字段。
