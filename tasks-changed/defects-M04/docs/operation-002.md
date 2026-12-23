排除 source=demo 的演练单。

工厂测试中心正在整理设备检测的缺陷日志。inputs/logs.csv 每行一条检测单，按 lot 在 inputs/products.csv 找到产品 product。除明确排除的来源外，所有记录均需处理。

把 reason 按半角或全角分号拆成缺陷片段。只在 inputs/book.csv 同产品、同工位 station 的行里找关键词。

片段包含 keyword 即可匹配。多项匹配优先取字符数最多的关键词，仍并列取 code 字典序最小者。区分大小写。没有匹配的片段记为 UNKNOWN。

提交 result.json 对象。每个入选检测单 id 对应一个字符串数组，按原片段顺序依次填入 code 或 UNKNOWN，保留重复项。
