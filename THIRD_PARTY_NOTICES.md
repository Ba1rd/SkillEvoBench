# SkillEvoBench v0.7 第三方材料与署名

这份本地研究快照收录 16 个原始 Skill。上游文件与本项目编写的题面、合成输入、标准答案和验证代码分开记录。下列说明仅涵盖 v0.7 随附的第三方原件。评测模型和项目外层的自进化工具另有各自的许可。

[来源清单](sources.lock.json) 记录 16 份 SKILL.md、4 份许可证和 3 份 CONNECTORS.md 的提交、原路径、Git blob 和 SHA-256。本次核对了 23 份文件的字节摘要。任务编号、场景和变化是本项目编排，论文中请分别注明上游来源、所用提交及本地改编范围。

| 任务族 | 本地原件 | 固定版本原文 | 许可依据 |
|---|---|---|---|
| acc | [csv-processing](skills/csv-processing/SKILL.md) | [SkillsBench · b63b7b2](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/adaptive-cruise-control/environment/skills/csv-processing/SKILL.md) | Apache-2.0 |
| budget | [data-reconciliation](skills/data-reconciliation/SKILL.md) | [SkillsBench · b63b7b2](https://github.com/benchflow-ai/skillsbench/blob/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af/tasks/xlsx-recover-data/environment/skills/data-reconciliation/SKILL.md) | Apache-2.0 |
| defects | [manufacturing-failure-reason-codebook-normalization](skills/manufacturing-failure-reason-codebook-normalization/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-codebook-normalization/environment/skills/manufacturing-failure-reason-codebook-normalization/SKILL.md) | Apache-2.0 |
| desk | [sql-queries](skills/sql-queries/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/sql-queries/SKILL.md) | Apache-2.0 |
| filing | [validate-data](skills/validate-data/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md) | Apache-2.0 |
| flood | [flood-detection](skills/flood-detection/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/flood-risk-analysis/environment/skills/flood-detection/SKILL.md) | 文件标注 MIT，仓库 Apache-2.0 |
| hvac | [first-order-model-fitting](skills/first-order-model-fitting/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/hvac-control/environment/skills/first-order-model-fitting/SKILL.md) | Apache-2.0 |
| income | [financial-statements](skills/financial-statements/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/financial-statements/SKILL.md) | Apache-2.0 |
| lake | [trend-analysis](skills/trend-analysis/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/lake-warming-attribution/environment/skills/trend-analysis/SKILL.md) | 文件标注 MIT，仓库 Apache-2.0 |
| prepaid | [journal-entry-prep](skills/journal-entry-prep/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/journal-entry-prep/SKILL.md) | Apache-2.0 |
| recon | [reconciliation](skills/reconciliation/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation/SKILL.md) | Apache-2.0 |
| reflow | [reflow-profile-compliance-toolkit](skills/reflow-profile-compliance-toolkit/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/manufacturing-equipment-maintenance/environment/skills/reflow-profile-compliance-toolkit/SKILL.md) | Apache-2.0 |
| servo | [simulation-metrics](skills/simulation-metrics/SKILL.md) | [SkillsBench · c4fd665](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks/adaptive-cruise-control/environment/skills/simulation-metrics/SKILL.md) | Apache-2.0 |
| station | [statistical-analysis](skills/statistical-analysis/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/statistical-analysis/SKILL.md) | Apache-2.0 |
| ticket | [ticket-triage](skills/ticket-triage/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage/SKILL.md) | Apache-2.0 |
| variance | [variance-analysis](skills/variance-analysis/SKILL.md) | [Anthropic · cda82fc](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/variance-analysis/SKILL.md) | Apache-2.0 |

## 保留的上游资料

- BenchFlow 团队与 SkillsBench 社区的 [c4fd665](https://github.com/benchflow-ai/skillsbench/commit/c4fd665ad7221c9071263668fd77adf6ad3703d7) 提供 6 项新快照。另 2 项继承自试点的 [b63b7b2](https://github.com/benchflow-ai/skillsbench/commit/b63b7b2850226b6aa4fb5929a8c1ac7bc4d9a6af)。两个版本本地保存的仓库许可文件字节一致，随附 [Apache License 2.0 原文](licenses/SkillsBench-LICENSE)。
- Anthropic 的 [Knowledge Work Plugins cda82fc](https://github.com/anthropics/knowledge-work-plugins/commit/cda82fc853026cda5cfac488ea6d931cf5c89859) 提供 8 项。三个插件分别附 [customer-support 许可](licenses/customer-support-LICENSE) 和 [连接说明](CONNECTORS.md)、[data 许可](licenses/data-LICENSE) 和 [连接说明](support/data/CONNECTORS.md)、[finance 许可](licenses/finance-LICENSE) 和 [连接说明](support/finance/CONNECTORS.md)。三份许可均为 Apache-2.0。
- 在所核查的上游目录与试点来源记录中，未发现需另附的相关 NOTICE 文件。再分发涉及 Apache-2.0 的材料时，请保留许可及适用声明，标出文件修改，并在采用新版本后重查 NOTICE。具体条款见 [Apache License 2.0 第 4 条](https://www.apache.org/licenses/LICENSE-2.0#redistribution)。

## 待核实的两项文件声明

[flood-detection](skills/flood-detection/SKILL.md) 与 [trend-analysis](skills/trend-analysis/SKILL.md) 均在文件头标明 MIT，所在 SkillsBench 仓库根许可为 Apache-2.0。来源清单的 spdx 字段按文件头记录。两份原件所在目录均未附单独的 MIT 全文或可确定的版权人声明。本版保留两层来源信息，未据此认定可以任选许可。

[MIT 许可原文](https://opensource.org/license/mit) 要求随副本或实质性部分保留版权及许可声明。对外提供包含这两份原件的材料前，建议向上游核实适用条款并补齐相应声明。尚未核实期间，可在公开材料中仅保留原件链接、固定版本与校验值，供研究者从上游取得对应文件。

本清单记录本地核查结果，未对本项目的新编材料指定公开许可，也未对整包再分发作法律判断。
