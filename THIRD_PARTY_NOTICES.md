# 第三方许可与论文使用说明

本次核对范围为 v0.1.0 所附的三个原始 Skill、四个配套脚本及两个上游许可文件。上游资料核对日期为 2026-12-18 UTC。全部文件按原始字节保留。题面、示例业务记录、参考结果及验证器由本项目另行设计与生成。

## 许可判断

根据固定提交的许可，**可以将这些快照用于研究、在论文中描述方法并报告结果，也可以在遵守相应条件时随附快照。** 本结论以当前版本和选定文件为限。没有把上游全部任务、原始附件或其他 Skill 纳入许可判断。

| 本地副本 | 上游文件及提交 | 许可文本 |
|---|---|---|
| [csv](tasks/orders/skill/SKILL.md) 及其四个脚本 | [vercel-labs/bash-tool · 70ba5ad](https://github.com/vercel-labs/bash-tool/tree/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/skills/csv) | [MIT 本地全文](licenses/bash-tool-LICENSE) · [上游](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/LICENSE) |
| [csv-processing](tasks/sensor/skill/SKILL.md) | [SkillsBench v1.1 · b63b7b2](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) | [Apache-2.0 本地全文](licenses/SkillsBench-LICENSE) · [上游](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/LICENSE) |
| [data-reconciliation](tasks/reconcile/skill/SKILL.md) | [SkillsBench v1.1 · b63b7b2](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) | [Apache-2.0 本地全文](licenses/SkillsBench-LICENSE) · [上游](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/LICENSE) |

上游的 [SkillsBench 文件树](https://api.github.com/repos/benchflow-ai/skillsbench/git/trees/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af?recursive=1) 和 [bash-tool 文件树](https://api.github.com/repos/vercel-labs/bash-tool/git/trees/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9?recursive=1) 均未截断。检查所选目录、祖先目录与文件内容，未发现另行适用的许可、额外版权限制或随附 NOTICE。[sources.lock.json](sources.lock.json) 记录仓库、完整提交、原路径、Git blob ID 和许可标识。运行 `python pilot.py verify` 可离线复核原文字节。

## 论文与再分发

- **论文引用**　说明三个 Skill 的来源、固定版本、合成数据的生成方式与评测边界。可引用 [SkillsBench 论文](https://arxiv.org/abs/2602.12670v4) 和两个软件快照。若描述任务族设计的来源，可同时引用 [SkillFlow](https://arxiv.org/abs/2604.17308v1)。四条文献已放入 [CITATIONS.bib](CITATIONS.bib)。
- **随论文提供文件**　保留本说明和 licenses/。分发 Vercel 的文件或实质性部分时，保留 Copyright (c) 2025 Vercel, Inc. 与完整许可声明。参见 [MIT 原文](https://opensource.org/license/mit)。
- **分发更新后的 Skill**　若发布修改后的 Apache 文件，在每个修改文件中醒目标明已修改，保留适用的原版权、专利、商标与署名声明，并提供 Apache 2.0 许可副本。以后替换上游版本时检查有无新增 NOTICE，有则按第 4 条传递适用声明。不要暗示上游对项目背书。参见 [Apache 2.0 第 4、6 条](https://www.apache.org/licenses/LICENSE-2.0)。
- **新编部分**　只使用程序化合成的订单、仓库读数与销售台账，未引入真实客户、机构或传感器记录。未重发上游基准的试题、数据文件、论文插图或标准答案。本包没有为新增部分代选公开授权条款。首次公开整包时，可就新增数据与代码分别明确许可，保留以上第三方文件的许可边界。

## 可用于论文的方法描述

> 我们选取 SkillsBench v1.1 中的 csv-processing、data-reconciliation，以及 Vercel bash-tool 仓库中的 csv，作为三个固定版本的初始 Skill。使用生成式 AI 辅助设计中文任务、合成数据生成器和评测程序。每个任务族包含一个原始任务、六个单类变更和每类两个留出实例，共 57 个实例。依据构造时的已知数据生成目标结果，另以读取导出文件的参考程序交叉验证，并为每题构造一个针对性错解。关键词位置题另设同输入的原位置对照。效率题在统一机器上实测提交程序的运行时间。

这段文字描述数据集构建。实验论文还应交代实际使用的模型、执行环境、是否允许改写 Skill 和评测设置。按照目标期刊或会议的政策披露 AI 辅助范围及作者复核情况。当前仅完成程序交叉校验，未声称经独立领域专家标注。上游许可核查不能替代对权利链、作者所在机构约定或具体投稿协议的判断。
