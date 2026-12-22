# SkillEvoBench v0.7 · 四垂域需求变化

[逐题审查](REVIEW.md) · [机器索引](manifest.jsonl) · [原件及许可](THIRD_PARTY_NOTICES.md)

研究对象是需求改变后，原始 Skill 或其更新副本能否帮助 Agent 交付**新的标准答案**。需求可以在旧任务完全正确时出现。没有为技能添加解题程序。构建器与答案只留在研究端。

16 个真实 Skill，每个包含 6 组变化，每组 A、B、C 三个输入批次，每个批次各有 before 和 after。总计 96 组、288 对、576 份题面和答案。每个垂域各 72 对。二进制相同的输入在配对内复用，共有 381 种输入文件组合。批次复用同一规则，统计时请区分输入量和独立任务族数。

| 垂域 | 任务族和场景 |
|---|---|
| 政企服务 | budget 项目预算复核、ticket 企业服务工单、filing 企业办件复核、desk 窗口排队统计 |
| 科学计算 | acc 巡航仿真时序、flood 水文站聚合、station 脉冲测时、lake 湖温趋势 |
| 工厂机器操控 | reflow 回流焊曲线、hvac 暖通模型辨识、servo 伺服位移台、defects 工位缺陷归码。均为离线处理，未接入实机 |
| 金融 | recon 银行对账、variance 收入差异分解、prepaid 预付费用分摊、income 月度损益核对 |

| 编号 | 变化 | 配对条件与例子 |
|---|---|---|
| M01 | 数据 | 更换表格、编码或单位，业务事实和答案相同。如采样时间从秒改为毫秒 |
| M02 | 要求 | 固定数据，修改范围或阈值。如只统计等待至少三分钟的票。答案不同 |
| M03 | 关键词位置 | 同一关键条件换位置，保留数据和原句。答案相同 |
| M04 | 方法 | 固定输入，改计算规则。如湖温趋势由普通最小二乘改为 Sen 斜率。答案不同 |
| M05 | 关系 | 调整归属、生效时间或记录配对。如改派承办窗口。答案不同 |
| M06 | 效率要求 | 相同大批输入和答案，时限从 300 秒缩至 120 秒。边界计入通过。时限是任务设定，尚未逐族校准到不同硬件 |

例如 [desk-M02-A](tasks/desk-M02-A/change.json) 有两张东区已接待的票，分别等待 3 分钟和 1 分钟。取消和西区记录均不计。[旧题](tasks/desk-M02-A/before/instruction.md) 统计全部，[答案](oracle/desk-M02-A/before/expected.json) 为 2 张、240 秒。[新题](tasks/desk-M02-A/after/instruction.md) 仅计至少 3 分钟的票，[答案](oracle/desk-M02-A/after/expected.json) 为 1 张、180 秒。

## 操作

从本目录执行。构建和判分只依赖 Python 标准库，建议 Python 3.12。导出目录须为新目录。

```powershell
python -B dataset.py verify
python -B dataset.py export desk-M02-A after ../run-desk-A
python -B dataset.py grade desk-M02-A after ../run-desk-A/result.json
```

前两条命令完成自检和单题导出。Agent 在导出目录按 instruction.md 操作并提交 result.json 后，研究端运行第三条。M06 还需由评测端传入实测的 `--elapsed-ms`，从提交任务和数据开始到取得完整交付物为止。应使用单调时钟，模型加载、并发与硬件设置固定。判分器校验传入时长和答案，不自行控制被测进程。

- A 用于开发。B 用于候选选定后的验证。C 保留作测试。
- 每个任务只交付其原始 Skill、许可、所需连接说明、题面和输入。使用独立工作目录或独立容器，不把整个研究目录挂给答题者。分开运行配对两侧以避免复制旧答案。自进化可跨题保留候选 Skill。
- 返回 JSON 对象，键顺序无关，字段、类型、数值、数组顺序按题面判定。重复键、非有限数、缺失或多余字段均不通过。M04 验证方法产生的结果，单凭最终答案无法证明内部步骤。
- `dataset.py build` 会按固定原件重写研究端题目和答案。正常复核只用 verify。snapshot.py 内的来源注册表也供构建器使用，重新抓取原件才需要上级目录的本地上游仓库与 v0.4。
- 全量验证包括从交付文件复算、临时目录重建、核验原件、典型错例、格式错例、过期答案、时限边界和单题导出。它可发现计算与打包错误，仍需检查题面对规则的定义，特别是金额单位和映射生效条件。

## 来源

8 个原件来自 SkillsBench，8 个来自 Anthropic Knowledge Work Plugins。每个 change.json 有原场景、适配依据、变更说明和前后路径。[来源锁](sources.lock.json) 记录实际版本。budget-M02 根据[上游预算题纠错记录](https://github.com/benchflow-ai/skillsbench/pull/1006)改编，其余 95 组根据原场景或技能支持的操作派生。输入由本项目构造，不能据此声称有 96 条真实历史需求。论文与公开再分发前请查阅[第三方材料清单](THIRD_PARTY_NOTICES.md)。
