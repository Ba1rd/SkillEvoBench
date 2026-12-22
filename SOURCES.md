# 任务与需求的证据

2026-12-18 核对。原始任务、评审意见和历史纠错分别记录。以对应路径查询 GitHub 公开历史，获得销售示例 3 条、巡航任务 9 条、工作簿任务 12 条提交记录。查询范围限这三个上游路径，没有追踪其他仓库分支或私有需求。来源摘要和提交清单见 [history.json](history.json)，Skill 七个文件的 SHA-256、Git blob 与固定版本见 [sources.lock.json](sources.lock.json)。

## 销售表

[Vercel 示例](https://github.com/vercel-labs/bash-tool/blob/70ba5ad4d01be465e76acb5b6bd0c6221a2af1b9/examples/skills-tool/index.ts#L80-L96) 给出 date、product、quantity、price、region 五列销售表，要求查看文件、筛选 North 并按销量降序排列。本项目延续该工作流，明确要求全表计数、投影列和同销量时的行序。原件 [csv](skills/csv/SKILL.md) 提供概览、筛选、选列和排序脚本。原文示例使用 /skills/csv/scripts/ 路径，离线导出保留 skills/csv/ 相对目录和所有原始脚本。运行时可由调用方提供对应路径映射及 Bash 环境。

[C1](https://github.com/vercel-labs/bash-tool/commit/25c0cbce7b2585c7deb70f26ef76aa82e2ef872f) 引入示例。[C2](https://github.com/vercel-labs/bash-tool/commit/3f841f0544708e09ec679aeacf0acf3cac0b6705) 改变脚本引用路径和工具调用说明。[C3](https://github.com/vercel-labs/bash-tool/commit/b3037f72f32f78919a68e79039bdd1e1b3e21e96) 说明纯文档 Skill 的用法。后两项没有改变销售选取规则，故六类业务变化均标为原任务派生。M01 的千位分隔符要求从合法 CSV 记录中保留数值。M04 的名次规则取决于降序序列，M05 把单区域筛选扩展为分组表中的成员判断。

## 自适应巡航仿真

[原始任务](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/task.md) 涵盖控制器、参数调整、仿真和日志。[本次选取的 Skill](skills/csv-processing/SKILL.md) 只负责 CSV、时序筛选、缺值和统计。试点沿用 150 秒、每 0.1 秒一个采样点和四个传感器字段，围绕离线日志复核出题。M02 从原 Skill 中的 30 至 60 秒左闭右开筛选条件出发。M05 保留所需的仿真输出列，新增时间戳偏移约定。

[A1 原始评审](https://github.com/benchflow-ai/skillsbench/pull/253#discussion_r2705960826) 希望明确仿真输出列序。M03 从这一评审关注点设计传感器输入列重排。评审讨论的是输出约束，移位方向、目标字段和语句位置由本项目设定。[A2 后续修正](https://github.com/benchflow-ai/skillsbench/commit/30d31e972211c2287e63257a5f5c05eba5d74bba) 涉及测试器动态导入，未用于推导 CSV 统计需求。

## 航天预算

[原始任务](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/task.md) 涉及恢复预算工作簿中用 ??? 标出的缺值。[所选 Skill](skills/data-reconciliation/SKILL.md) 提供合计差额、同比、复合增长与跨表恢复思路。新制工作簿含 Budget、Controls、Assignments 和 Growth Analysis 四张表，所有项目编号和金额均为合成值。为使财年移位时的答案可等价比较，Budget 按项目与财年标识缺项，分析表按单元格地址返回。

[B1 对应的 PR #1006](https://github.com/benchflow-ai/skillsbench/pull/1006) 修正了 Growth Analysis!B8 的年均值少取末年的问题。[B2 的基线恢复](https://github.com/benchflow-ai/skillsbench/commit/7363083ffc93dcb47364ad459c9c6d894c657b2d) 和 [B3 的问题报告](https://github.com/benchflow-ai/skillsbench/issues/1050) 说明必须明确核对版本。M02 将这一差异改编为两份独立的需求，变化前统计 FY2019–2023，变化后统计 FY2019–2024。上游记录是判分口径争议，不能据此推断实际业务方曾修改政策或原始 Skill 需要修复。

例如 A 批次的 [原答案](oracle/budget-M02-A/before/expected.json) 和 [变更答案](oracle/budget-M02-A/after/expected.json) 分别给出 173238 和 175665，数值单位为千美元的十分之一。两侧工作簿、缺项恢复结果及各财年合计相同。

## 验收依据

| 任务 | 生成标准结果 | 从交付输入独立复算 |
|---|---|---|
| 销售 | 根据生成记录筛选和稳定排序 | 读取 CSV，使用 SQLite 集合查询和窗口排名 |
| 仿真 | 按整数时间步和厘米制计算 | 按十进制秒匹配时间戳，使用 Decimal 计算再换算单位 |
| 预算 | 先构造完整账本，再遮蔽单元格 | 仅从缺项工作簿求解，使用有理数和整数幂核对舍入 |

另外使用独立环境的 openpyxl 3.1.5 解析 36 份变化前后工作簿，交叉复算 2,410 个项目金额与 252 个分析项，均匹配。该检查属于本版一次性复核，常规离线验收不依赖 openpyxl。M03 的附加语句题与原题共享输入及结果。没有对模型能力、Skill 效用或执行速度进行实验。
