# SkillEvoBench v0.10.0-pilot.5　银行对账

本地试点含 1 个真实 Skill、6 对任务、12 道题面。每对题在两版中使用相同的编号。共 95 对执行用例，每侧 95 份标准答案。每道题只有第一份输入可见。一个程序要处理整道题的全部输入。

| 变化 | 作业 | 对照 | 用例对数 | 业务输出改变的对数 |
|---|---|---|---:|---:|
| recon-M01 · 数据 | 多银行流水还原与未平账龄 | [原题](tasks-original/recon-M01/instruction.md) · [变化题](tasks-changed/recon-M01/instruction.md) | 12 | 0 |
| recon-M02 · 要求 | 跨期签认与凭证修订 | [原题](tasks-original/recon-M02/instruction.md) · [变化题](tasks-changed/recon-M02/instruction.md) | 21 | 14 |
| recon-M03 · 关键词位置 | 银行未达账的分笔核销、冲回与升级 | [原题](tasks-original/recon-M03/instruction.md) · [变化题](tasks-changed/recon-M03/instruction.md) | 12 | 0 |
| recon-M04 · 方法 | 跨行清分核销与最优方案复核 | [原题](tasks-original/recon-M04/instruction.md) · [变化题](tasks-changed/recon-M04/instruction.md) | 28 | 18 |
| recon-M05 · 关系 | 收款权变更与多方净额清算 | [原题](tasks-original/recon-M05/instruction.md) · [变化题](tasks-changed/recon-M05/instruction.md) | 12 | 10 |
| recon-M06 · 效率要求 | 限额调取分行清算档案 | [原题](tasks-original/recon-M06/instruction.md) · [变化题](tasks-changed/recon-M06/instruction.md) | 10 | 0 |

M02 的专项签认跨越修订生效日，须结合原规程、修订和过渡条件逐批核对。M05 先从业务记录还原收款授权，再结算和复核冻结情景。两题均须把当前一侧的附件与题面一起提供给作答者。

## 交付与判分

作答时只取一侧一道题的 instruction.md、该题全部 materials 附件（如有）、example.json 和只读的 [原始 Skill](skills/reconciliation/SKILL.md)。随包保留上游许可与连接器说明。禁止发送本页、配对信息、评测端目录、另一侧题面和任何标准答案。M03 两侧仅移动同层条款，提示正文保持一致。其余变化题提供生效通知。

每份程序在独立环境处理各项输入，全部满足规程才通过该题。部分用例通过数供定位错误。M06 另检查每次调档费用、所有目标分行的覆盖情况及包号合法性，重复调用重复收费。它衡量档案访问成本，和模型的推理耗时分开记录。不能以某一份特定选包清单作为正确条件。

[评测端核对表](private/REVIEW.md)记录规则、不变项、标准答案和独立复算方法。六道题各自成对，不串行传递答案。较早版本中的单次输出成绩不能与本版直接相减。

## 来源与使用范围

原始 Skill 取自 Anthropic knowledge-work-plugins 的 finance/skills/reconciliation，见 [锁定的上游路径、提交与摘要](sources.lock.json) 和 [Apache 2.0 许可](licenses/finance-LICENSE)。上游提供银行对账、未平账龄与升级指引。此处的企业规程、格式、模拟数据、资源价格和需求变动均为合成扩展。所有测试仅做离线计算。上游 Skill 原件未修改。
