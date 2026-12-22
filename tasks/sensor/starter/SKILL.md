---
name: sensor-operations
description: 仓库运营组要核对各区域的用电配额。电表按 15 分钟记录区间用电量，部分时段因采集掉线缺读。
---

# 仓库分区用电复盘

从 meters.csv 的 meter、zone、terms 读取每个区域唯一的电表及其计量条款。terms 是用 | 分隔的“名称=整数”列表，首项固定为本期配额，单位为每时段 Wh。readings.csv 按 slot 升序提供每块表每个时段的区间电量 wh。只有空字符串表示缺读，用同一电表最近一次实测值填补。按 zone 字符串升序报告所有区域，统计严格超过本期配额的时段数及其超出量之和，另报全批次补入的电量。旧系统每页取 20 行，没有总调用次数限制。

处理器入口为 Python 函数 solve(read, policy)，返回题目指定的 JSON 对象。policy 是本批业务参数字典，旧批次传入空字典。
通过 read(filename, offset, limit) 分页读取 CSV。文件名包含 .csv，offset 从 0 起，不含表头。一次可取 1 到 256 行，返回按原列序排列的字典列表，值均为字符串。返回行数小于 limit 即为末页。每次调用都计数，包括空页。

使用同目录的 processor.py。通用资料见 [上游 Skill](../skill/SKILL.md)。本地业务规则由本项目编写。
