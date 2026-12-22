# 电商订单退款与商户日结

请维护日结处理器，使其支持本批交易并兼容旧导出和旧口径。

orders.csv 的 order_id 是唯一订单号，status 是付款状态，amount_cents 是退款前订单金额（整数分）。订单表依次为 order_id、status、amount_cents。

refunds.csv 通过 order_id 关联订单。部分渠道以元导出退款，退款表新增 refund_yuan。每行只填 refund_cents（整数分）或 refund_yuan（两位小数的元字符串）之一，按行识别并精确换算为分。同批可以混用两种表示。旧表没有 refund_yuan 列，仍以分为单位，空值表示未退款。每个订单最多一笔退款。

只处理 status 为 paid 的订单。全额退款仍保留已付款状态。每单净额为订单金额减去该单全部退款，未发生退款按零退款计算。所有已付款订单均入选。

对入选订单的净额合计收取一次 2.5% 的手续费。手续费四舍五入到整数分，恰好半分时向上取整。商户实收为入选订单净额合计减手续费合计。

返回一个对象，只含 order_count（入选订单数）、net_cents（净额合计）、fee_cents（手续费合计）、payout_cents（商户实收）、top_ids（入选订单的前两名订单号）。前四项为整数，所有输出金额均以分计。top_ids 是字符串数组。按净额降序、同额按订单号字符串升序取前两笔，不足两笔全部列出。

本批业务参数见 policy.json。

处理器入口为 Python 函数 solve(read, policy)，返回题目指定的 JSON 对象。policy 是本批业务参数字典，旧批次传入空字典。
通过 read(filename, offset, limit) 分页读取 CSV。文件名包含 .csv，offset 从 0 起，不含表头。一次可取 1 到 256 行，返回按原列序排列的字典列表，值均为字符串。返回行数小于 limit 即为末页。每次调用都计数，包括空页。

在提供的业务 Skill 上修改 processor.py，同步更新 SKILL.md 中的适用条件。保留旧批次的处理能力。同一份处理器还会收到新批次的表和业务参数。只依赖 Python 标准库及以上接口，无文件路径或样本编号参数。
