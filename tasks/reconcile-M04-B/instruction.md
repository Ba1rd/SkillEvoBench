# 门店季度台账的缺项恢复与归属

给出一个 UTF-8 JSON 结果文件 result.json。对象字段顺序不限，数组顺序按题意，整数用 JSON 整数。

我们在做一季度关账。请帮我核对这 17 家门店的销售台账，列出需要补录的月净额，并按区域汇总补录金额。

ledger.csv 每行对应一家门店，store 是唯一编号。tags 用 | 分隔各项标签。只处理 status=posted 的已过账记录，跳过 status=draft。jan、feb、mar 分别是一至三月的销售净额，quarter 是三个月的完整合计。金额以整数元计。月净额空白才表示缺项，0 是有效记录。

只有一个月缺失时，补入季度合计与已知月净额之和的差额。若缺两个月，我们约定按缺月营业天数，用最大余数法分摊这笔非负差额 D。对应的 days_jan、days_feb 或 days_mar 是营业天数 w，W 为两个缺月营业天数之和。先给每月分配 D×w 除以 W 的整数商，再将剩余整元按余数从大到小分配，每月至多加 1 元。若余数相同，较早的月份优先。

门店所属区域以 ledger.csv 的 region 为准。所有符合条件的缺项都要列出，即使补录金额为零或负数。

请交付一个 JSON 对象。repairs 数组记录每个补录项，字段为 store（门店编号字符串）、month（jan、feb 或 mar）、region（区域字符串）和 amount（补录整数金额）。按 store 字典序升序排列，同店按月份先后排列。by_region 对象以区域名为键，值为 repairs 中该区域的补录金额之和，仅含有补录项的区域。请附上 allocation_steps 数组供复核，每个双缺月门店的每个缺月各占一项，排序与 repairs 一致。每项包含 store、month 及四个整数 floor（商）、remainder（余数）、divisor（W）、extra（分配的额外元数，为 0 或 1）。不添加其他字段。
