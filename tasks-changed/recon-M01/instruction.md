# 多银行流水还原与未平账龄

**生效通知**　统一流水表改为总账分录簿与两家银行各自的分页导出，银行页可能重叠。

请用 Python 3 实现 `solve(job)`，以本次生效规程为准。原始 Skill 提供通用业务参考。只交付程序源代码，不读写文件、不联网。程序必须适用于多份独立作业，返回可编码为 JSON 的对象。作业中的数组对应 Python 列表。只提供一份示例输入，其他输入也遵守本规程。对象键顺序不计，数组顺序、字段、整数类型均严格核对。

编制集团现金对账的未平项账龄表。cutoff 为本地截止日（YYYY-MM-DD），采用 UTC+08:00。账户、业务参考号和流水号为区分大小写且保留前导零的字符串。统一折算为整数分，收正付负。

按 accounts 表把来源代码 source 与本地号 local 一起换成统一 account。同一个本地号在不同来源可能对应不同账户。以下三类输入均将 no、v、ref、state 依次映射为流水号 serial、十进制整数版本号 revision、业务参考号 ref 和状态 state。每个来源都可能为空。

- journals 是来源 GL 的总账簿。每本的 local 和 day（本地 YYYY-MM-DD）适用于全部 lines。借方 debit 为正、贷方 credit 为负，两栏均以元表示，逗号为千位符，空串为零，净额为借减贷。
- pages 中 source 为 N 的银行页给出 local。按本页 columns 解释 rows 的各列，每页顺序可不同。utc 是 UTC 时间，转为本地记账日。amount 为非负元，逗号是小数点，句点是千位符。dc 取 C 为收，D 为付。
- pages 中 source 为 S 的银行页给出 local。按 movements 的原顺序读，date 为本地 DD/MM/YYYY。每行 total 是本页从 opening 起逐行累加的有符号控制总数，单位为分。金额等于本行 total 减上一行 total，首行减本页 opening。所有行均参与还原，包括重复导出的版本、未入账和截止日后的行。各页独立，不跨页承接控制总数。

N 与 S 均作为 BANK。页间可能重叠，相同 (account, side, serial, revision) 还原后的字段一致，只保留一份。

先按 (account, side, serial) 识别同笔流水，只取 revision 数值最大的整行。再筛选 state 为 posted、记账日不晚于 cutoff 且金额非零的行。新版本未入账或已撤销时，不恢复旧版。

按 (account, ref) 分组，按本地记账日升序处理。组内总账金额原符号计入，银行金额反号计入。同号差额排队，遇异号逐笔抵销最早的未平金额，允许部分抵销。抵销后若新行仍有余额则按新行日期加入队尾。同日次序不影响按日账龄。差额为零的组计为已平。

返回仅含 open、cleared、net、overdue 的对象。open 按 (account, ref) 字符串元组升序列出未平组，每项仅含 account、ref、gap（有符号余额）、age（cutoff 减最早尚有余额的记账日所得自然日数）、aged（组内账龄严格大于 30 天的剩余金额绝对值之和）。cleared 为已平组数，net 为所有 gap 之和，overdue 为所有 aged 之和。合计无值取零，所有数值均为整数，金额单位为分。

示例输入见同目录的 `example.json`。
