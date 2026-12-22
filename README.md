# 原始 Skill 需求变化数据集 v0.3

[查看三种场景、六类变更与答案](REVIEW.md) · [实例索引](manifest.jsonl) · [来源核对](sources.lock.json) · [引用与许可](THIRD_PARTY_NOTICES.md)

## 待进化对象

每次从下列目录的原样副本开始。系统加载其中的 SKILL.md 及其随附资源。更新方式交给使用数据集的实验框架决定。保存副本的前后差异即可识别实际改动。若未修改，记录为一次无改动的任务执行。

| 初始 Skill | 文件构成 | 原任务 | 变更样例 |
|---|---|---|---|
| [Vercel csv](skills/csv/SKILL.md) | SKILL.md 与 4 个原始 Bash 脚本 | [电商日结](tasks/orders-base/instruction.md) | [同一订单分多次退款](tasks/orders-M05-A/instruction.md) |
| [SkillsBench csv-processing](skills/csv-processing/SKILL.md) | SKILL.md | [电表时序核算](tasks/sensor-base/instruction.md) | [用前后实测值做线性插值](tasks/sensor-M04-A/instruction.md) |
| [SkillsBench data-reconciliation](skills/data-reconciliation/SKILL.md) | SKILL.md | [门店季度台账补录](tasks/reconcile-base/instruction.md) | [按月份匹配跨区调动记录](tasks/reconcile-M05-A/instruction.md) |

三个快照共七个文件。固定的上游仓库、提交、原路径及字节摘要记录在 sources.lock.json。业务设定属于任务情境，例如“以前每单最多退款一次”是订单数据的历史条件，不能据此推断上游 csv Skill 仅能处理一次退款。

## 数据组织

三个原始场景各有六类变化，覆盖数据、要求、关键词位置、方法、关系、效率。每类 A 用于展示当前需求及可见输入，B、C 使用不同批次。共 3 个基线、18 个 A、36 个 B/C，另有 6 个原业务回归批次。共 63 份题目与答案。9 份原位置对照与对应的关键词移位任务共享答案，不另计题。

- `tasks/<id>/instruction.md` 和 `inputs/` 组成给 Agent 的任务。
- `change.json` 记录场景原条件、变化及不变项。M03 的 `original_position/` 用于对照表头或标签位置的变化。
- `oracle/expected.json` 是标准结果，`negative.json` 是一个特定错例，`check.json` 记录错因与复算入口。
- `bench/` 和 `dataset.py` 仅供评测端构建、复算和判分。它们不装入 Skill，不参与 Agent 的任务执行。

## 单题使用

完整包在本目录用 Python 3.10 以上运行。以下命令把一份上游原件副本和一份 A 题导出到新目录。

```powershell
python dataset.py export orders-M05-A runs/a
```

将导出目录交给 Agent。任务更新仅在其可写的 `skills/csv/` 副本中发生。评测端检查任务结果。如需在全新会话中验证改后的 Skill，指定该目录导出 B 题。无须把 A 的答案、历史对话或执行临时文件带入 B。

```powershell
python dataset.py grade orders-M05-A runs/a/result.json
python dataset.py export orders-M05-B runs/b --skill-dir runs/a/skills/csv
python dataset.py grade orders-M05-B runs/b/result.json
```

判分要求输出符合题面，忽略对象字段的排列顺序。M06 另设 120 秒交付时限，按大批输入下的端到端耗时验收。这个数值是试点预设，尚未通过模型实验校准。由外部执行环境从任务和输入就绪计时到结果提交，向 grade 传入实测的 `--elapsed-ms`。缺少计时记录时返回 timing_required。应保留外部计时记录，评分器本身不负责运行模型。

运行 `python dataset.py verify` 会验证上游字节、重建一致性、逐题独立复算、错例拒绝、导出范围、移位对照与时限边界。重新生成文件使用 `python dataset.py build`。

## 结论边界

这些题描述能力扩展机会。未预设 Agent 在任何变更上必然失败。通过正确性检查只说明解答满足业务要求。要证明发生了自进化，还需记录原始 Skill 副本中实际保留的改动，以及这些改动在新会话下是否能复用。当前只验证题库，未运行模型或修改上游 Skill。
