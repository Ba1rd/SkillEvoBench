# Skill 需求变化评测集 · 试点版 0.1.0

本项目研究已有 Skill 遇到新需求后，Agent 能否在新数据上复用修改结果，同时保留旧能力。3 个真实 Skill 配有 57 个中文任务实例。CSV 业务数据全部为合成数据。目录名 SkillEvoBench 是本地工作名。

[一页审题与答案摘要](REVIEW.md) · [数据卡与实验方案](DATASET_CARD.md) · [任务索引](manifest.jsonl) · [许可与论文用法](THIRD_PARTY_NOTICES.md) · [BibTeX](CITATIONS.bib)

## 选题

| 任务族 | 原始 Skill | 需要处理的实际问题 | 题例 |
|---|---|---|---|
| [电商商户日结](tasks/orders/README.md) | Vercel · csv | 状态筛选、退款关联、手续费取整与前两名排序 | [逐单计费](tasks/orders/changes/M04/A/instruction.md) |
| [仓库分区用电](tasks/sensor/README.md) | SkillsBench · csv-processing | 越过配额的区间、缺读插补与多表合并 | [多块电表共用配额](tasks/sensor/changes/M05/A/instruction.md) |
| [门店销售台账](tasks/reconcile/README.md) | SkillsBench · data-reconciliation | 由季度合计、分区月合计和跨表约束还原缺失值 | [联立恢复](tasks/reconcile/changes/M05/A/instruction.md) |

每族 19 题。1 题是基线，6 类变更各有可见实例 A 和留出实例 B、C。各分支从同一初始 Skill 出发。顺着每族的 README 可查看变化前后条件、题目与答案。

## 本地使用

在本目录打开终端。构建、验证和 Python 参考解仅使用标准库，建议 Python 3.10 以上。可直接使用现有文件。复查全部实例时运行以下命令。

```powershell
python pilot.py verify
```

例如，导出一道商户日结方法变化题。每次选一个尚不存在的目录。

```powershell
python pilot.py export orders-M04-A runs/order-example
```

只给被测 Agent 挂载导出的目录。它包含题面、输入、原始 Skill 及对应许可。将 Agent 的答案保存为 `runs/order-example/result.json` 后，在评测端判分。

```powershell
python pilot.py grade orders-M04-A runs/order-example/result.json
```

对于 M06，提交独立运行的单文件程序。计时器会在新临时目录内复制输入和程序，传入相对路径 `inputs`，从标准输出接收答案。支持 `.py` 或已装 Bash 的环境中的 `.sh`。在隔离环境内评估不受信任的程序，`run` 本身仅提供临时工作目录和计时功能。

```powershell
python pilot.py run sensor-M06-B runs/solution.py
```

评测者可以直接检查两类示例。第一条命令用原始 CSV 重新计算标准答案。第二条命令将故意算错的手续费交给评分器，预期返回 `passed=false` 和退出码 1。

```powershell
python pilot.py reference orders-M04-A
python pilot.py grade orders-M04-A tasks/orders/changes/M04/A/verifier/negative.json
```

| 操作 | 用途 |
|---|---|
| `python pilot.py export sensor-M03-B runs/original --control` | 保持相同输入和答案，把 M03 指定句放回原处 |
| `python pilot.py export sensor-M03-B runs/no-skill --no-skill` | 仅导出题面和输入，用于无 Skill 对照或另装已更新版本 |
| `python pilot.py verify --report runs/check.json` | 离线重建比对、校验上游文件、验算、验证错解、检查导出和计时 |
| `python pilot.py build` | 从脚本重新生成任务与索引，覆盖已生成文件，手动改题前请保留副本 |

`grade` 和 `run` 成功返回 0，判错返回 1，参数或读取错误返回 2。评分器忽略对象字段顺序，严格检查数组顺序、整数类型、字段集合及数值。重复的 JSON 键、非有限数及超出 1 MiB 的答案均不接受。

## 文件约定

```text
tasks/<family>/
  metadata.yaml             来源、场景、适用理由
  skill/                    固定版本的上游文件
  baseline/                 原始题，布局与下方单个实例相同
  changes/<M01…M06>/<A|B|C>/
    instruction.md          独立可读的用户任务
    inputs/                 两张 UTF-8 CSV 表
    control.md              仅 M03 有原位置对照
    change.yaml             变更前后规则、不变条件、评测参数
    oracle/expected.json    正确输出
    verifier/rule.json      参考解入口、评分器和错因
    verifier/negative.json  针对该题的错误答案
bench/                      各族的生成器、参考解和共用验证程序
splits/                     基线、适配、留出任务 ID
```

[manifest.jsonl](manifest.jsonl) 每行一个实例，按 [JSON Schema](schemas/manifest.schema.json) 描述。路径均相对本目录，`inputs` 内文件名相对该实例的 inputs/。原始任务示例 ID 为 `orders-base`，变更题示例 ID 为 `orders-M04-B`。

完整包供评测者使用，包含全部答案。避免把仓库根目录、参考解或验证报告暴露给被测 Agent。若要将原始 Vercel 脚本直接用于实验，使用提供 Bash、awk、cut、sort 等命令的环境。传感器 Skill 内的示例使用 pandas。记录实验实际提供的依赖，便于复现。
