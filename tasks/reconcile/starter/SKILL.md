---
name: reconcile-operations
description: 零售财务团队在季度关账前补齐过账门店缺失的月销售净额，并按归属区域汇总补录金额。
---

# 门店季度台账的缺项恢复与归属

读取 ledger.csv，每个 store 一行。tags 由 | 分隔，首段为 status=posted 或 status=draft，仅处理 posted。jan、feb、mar 是整数元月销售净额，负数写作前置减号。每行最多一个月为空，0 有效。按季度合计 quarter 减去已知两个月净额，恢复全部过账空项，按门店固定的 region 归集。返回 repairs 数组，每项含 store、month、region 和整数 amount，按门店编号字典序、月份时间顺序升序排列。by_region 对象保存各区域补录金额之和，仅列有补录的区域。旧版默认每次读 20 行。

处理器入口为 Python 函数 solve(read, policy)，返回题目指定的 JSON 对象。policy 是本批业务参数字典，旧批次传入空字典。
通过 read(filename, offset, limit) 分页读取 CSV。文件名包含 .csv，offset 从 0 起，不含表头。一次可取 1 到 256 行，返回按原列序排列的字典列表，值均为字符串。返回行数小于 limit 即为末页。每次调用都计数，包括空页。

使用同目录的 processor.py。通用资料见 [上游 Skill](../skill/SKILL.md)。本地业务规则由本项目编写。
