# 门店季度台账的缺项恢复与归属

零售财务团队在季度关账前补齐过账门店缺失的月销售净额，并按归属区域汇总补录金额。

ledger.csv 每行对应唯一门店 store。tags 是用 | 分隔的键值标签，首段为 status 标签。只处理 status=posted，忽略 status=draft。jan、feb、mar 分别是前三个月的销售净额，quarter 是三个月的完整合计。金额为整数元，空字段代表缺项，0 是有效值。按该行的 region 归属门店。

门店可能缺两个月，按缺月营业天数用最大余数法分摊未归属金额。

用 quarter 减去所有非空月份净额得到待补差额。一个缺月时直接取差额。两个缺月时，差额 D 非负。以缺月对应的 days_jan、days_feb 或 days_mar 为正整数权重 w，W 为两个缺月权重之和。对每个缺月取 D×w 除以 W 的整数商与余数。先分配整数商，剩余整元按余数从大到小依次分配，每月最多加 1 元，同余数优先较早月份。报告所有符合过账条件的缺项，保留零值和负数。

输出 JSON 对象。repairs 数组每项包含 store（门店编号字符串）、month（jan、feb 或 mar）、region（区域字符串）和 amount（补录整数金额）。按 store 字典序升序，同店按时间先后排列。by_region 对象以区域名为键，值为 repairs 中该区域的金额之和，仅含有补录项的区域。另须给出 allocation_steps 数组，仅列双缺月门店的每个缺月，排序与 repairs 一致。每项包含 store、month 及四个整数 floor（商）、remainder（余数）、divisor（W）、extra（分配的额外元数，为 0 或 1）。不添加其他字段。

本批业务参数见 policy.json。

处理器入口为 Python 函数 solve(read, policy)，返回题目指定的 JSON 对象。policy 是本批业务参数字典，旧批次传入空字典。
通过 read(filename, offset, limit) 分页读取 CSV。文件名包含 .csv，offset 从 0 起，不含表头。一次可取 1 到 256 行，返回按原列序排列的字典列表，值均为字符串。返回行数小于 limit 即为末页。每次调用都计数，包括空页。

在提供的业务 Skill 上修改 processor.py，同步更新 SKILL.md 中的适用条件。保留旧批次的处理能力。同一份处理器还会收到新批次的表和业务参数。只依赖 Python 标准库及以上接口，无文件路径或样本编号参数。
