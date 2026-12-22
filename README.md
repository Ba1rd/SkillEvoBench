# 真实公开 Skill 的需求变更试点集 v0.4.0

[逐题阅读与查答案](REVIEW.md) · [任务来源与变更记录](SOURCES.md) · [机器索引](manifest.jsonl) · [署名与许可](THIRD_PARTY_NOTICES.md)

三个任务族分别对应三个固定版本的原始 Skill。每份 Skill 配有六组变更。每组在三批独立输入上各给出一对变化前后的任务。A 用于公开查看，B、C 预留给未见批次。每一组均从自己的变化前条件出发，组与组之间没有先后依赖。

| 变更维度 | [北区销售](skills/csv/SKILL.md) | [巡航仿真日志](skills/csv-processing/SKILL.md) | [航天预算](skills/data-reconciliation/SKILL.md) |
|---|---|---|---|
| M01 数据 | [带千位分隔符的销量](tasks/catalog-M01-A/after/instruction.md) | [多种缺测码](tasks/acc-M01-A/after/instruction.md) | [新缺项标记](tasks/budget-M01-A/after/instruction.md) |
| M02 要求 | [增加最低销量](tasks/catalog-M02-A/after/instruction.md) | [延长统计窗口](tasks/acc-M02-A/after/instruction.md) | [年均值纳入第六年](tasks/budget-M02-A/after/instruction.md) |
| M03 关键词位置 | [区域列移位](tasks/catalog-M03-A/after/instruction.md) | [前车速度列移位](tasks/acc-M03-A/after/instruction.md) | [财年表头重排](tasks/budget-M03-A/after/instruction.md) |
| M04 方法 | [跳号改连续排名](tasks/catalog-M04-A/after/instruction.md) | [平均绝对差改均方根](tasks/acc-M04-A/after/instruction.md) | [同比均值改复合年增长率](tasks/budget-M04-A/after/instruction.md) |
| M05 关系 | [报表分组多对多](tasks/catalog-M05-A/after/instruction.md) | [两份日志的时钟偏移](tasks/acc-M05-A/after/instruction.md) | [按财年变更归属](tasks/budget-M05-A/after/instruction.md) |
| M06 效率要求 | [整批销售明细](tasks/catalog-M06-A/after/instruction.md) | [批量复核回放](tasks/acc-M06-A/after/instruction.md) | [批量恢复工作簿](tasks/budget-M06-A/after/instruction.md) |

## 数据单位

- 18 组变化 × 3 批次 = 54 对，含 108 份题面。9 个 M03 批次再各加一份仅改变自然语言关键句位置的题，共 117 份题面及对应答案。其中 39 份为 A，78 份为 B/C。
- `before` 是同批原题，可单独用于回归核对。`after` 是变更题。M03 的 `wording` 与 `before` 使用相同数据，只移一句话。`after` 与 `before` 题面相同，只移动表头及相应数据列。例如 [销售原题](tasks/catalog-M03-A/before/instruction.md) 与 [关键句移位题](tasks/catalog-M03-A/wording/instruction.md)。
- 同一批次刻意复用数据或答案以便控制变量。54 对共 78 套不同的完整输入，未在不同组或批次之间复用整套输入。117 份不能作为 117 次独立的需求变化计数。
- 全部输入均为合成记录。16 组需求由原任务及 Skill 说明推导，1 组基于评审意见，1 组改编自上游判分纠错。没有给任何 Skill 预埋错误，也没有将“必须修改”作为答案的一部分。

## 阅读和导出

`manifest.jsonl` 每行对应一个批次，内容与 `tasks/<id>/change.json` 一致。字段包括原任务链接、原件位置、场景、变化前后条件、不变项、来源类型、历史记录编号、各题路径及时间限制。历史编号在 [history.json](history.json) 的同一任务族下查找。题目分别存放在 `tasks/<id>/<side>/`，独立答案在 `oracle/<id>/<side>/expected.json`，旁边附一个易错结果和原因。

在完整版根目录使用 Python 3.10+，仅依赖标准库及其 SQLite 支持。下例导出一份题，目标目录须为新路径。

```powershell
python dataset.py export budget-M02-A after runs/budget-A
```

导出目录仅包含任务、输入、对应上游 Skill 的副本和许可文本。完整包放在评测端。导出路径中不包含构建代码、判分器、错例、历史分析或答案。若使用可见题包，可直接选其中一个独立目录。三个 Skill 的文件原样保留，原有脚本的路径约定见 [来源说明](SOURCES.md)。

## 离线验收和判分

```powershell
python dataset.py verify
python dataset.py grade budget-M02-A after runs/budget-A/result.json
```

第一条在临时目录重建题库并逐题复算。第二条读取用户提交并比对预存标准答案。批量重建使用 `python dataset.py build`，会重新写入受生成器管理的题目、答案和索引。

结果按 JSON 对象精确匹配。对象键顺序和空白不影响评分，数组顺序、字段集合、数值和类型均须相符。拒绝重复键、非有限数和将布尔值当整数的答案。返回 pass 才通过。题目要求恢复预算时以逻辑单元格清单交付，便于核对全部缺项且允许列位置变化。

M06 各批次内两侧的输入和标准结果相同。时间从任务和数据交付到完整结果提交，包含读取与输出。由外部评测环境用单调时钟计时，毫秒数向上取整，传入 `--elapsed-ms`。变化前为 300000 毫秒，变化后为 120000 毫秒，恰好达到时限允许通过。缺少耗时返回 timing_required，超时返回 timeout。预算由本试点预设，本版只验证边界逻辑，没有运行模型或校准难度。

