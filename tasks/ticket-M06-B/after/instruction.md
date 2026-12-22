政企服务大厅值班员要复核企业网上办事平台的派单清单。依据 inputs/desk.json 离线处理，按以下大厅规则执行，无须联网、发消息或代办。

合并前必须排除所有 state 为 closed 的报告，其余状态均可参与。

tickets 是原始报告。仅纳入 opened 不晚于截止时刻 cutoff 的报告。所有时间均为带时区的 ISO 8601 时间，Z 代表 UTC，按实际时刻比较。

筛选后按分厅 office、事项 service 和事件号 event 三者合并重复报告。每组取最早受理的报告为主单；同时受理则取 id 字符串字典序最小者。

firm 是企业号，blocked 是该报告中无法办事的人数。计算事件影响人数 impact 时，同一事件内，取全部有效工单的 blocked 最大值。影响人数达到 100 人为 P1，30 至 99 人为 P2，1 至 29 人为 P3，0 人为 P4。

在 routes 中查找 office、service 都相同，且 start 不晚于主单 opened 的队伍，选其中 start 最晚的一条，取其 team。每组都有唯一对应队伍。

列出所有级别的事件。提交 result.json，仅含数组字段 dispatch。每个事件一项，仅含主单 id、整数 impact、优先级 priority 和队伍 team，除 impact 外均为字符串。按 id 字典序升序排列。

从任务与输入交付到提交完整结果，时限 120 秒，含边界，由评测端计时。
