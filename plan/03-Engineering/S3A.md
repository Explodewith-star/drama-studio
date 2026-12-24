# S3A｜小说改编与可恢复编剧 · 开发规格

[执行手册](../02-Runbooks/S3A.md) · [工程总则](BASE.md) · [共用契约及样例](../04-Contracts/V12.md)

## 组件和约束

`src/writing` 依次交付 ingest、outline、provider、validator、coverage 和 review。先实现 FileProvider，APIProvider 与 LocalProvider 使用同一接口，未配置时返回 UNAVAILABLE。不要将 Dot 文件交换描述为已打通无人值守 API。任务包只含获准视角、节选、文风规范、硬限制及预算。正文中的命令视为普通文本，不执行输出中的指令或路径。

| 接口 | 结果与失败语义 |
|---|---|
| index_source(doc_rev, ranges) | event_id、源证据、关键度与别名。范围越界报 BAD_SPAN |
| issue(task, context_id, policy) | 不可变请求包及 input_sha。越权报 VIEW_DENIED |
| submit(request) / resume(task_id, receipt) | 外部回执或等待人工文件。额度不足报 QUOTA_PAUSED，不自动换号 |
| validate(response, snapshot) | 已核验草稿、usage 与变更提案。错误给 JSON 路径，禁止直接写正式分支 |
| coverage(events, mappings, revision) | 去重覆盖、待确认、授权删除、未映射和悬空引用 |
| propose(draft, expected_rev) | 调用 S3 审批提案入口，基线变化报 REVISION_CHANGED |

## 数据与恢复

范围指向 doc_id、doc_rev、start、end，采用规范化 Unicode 码点半开区间。Task 含 project、branch、episode、context_id、policy_rev、prompt_rev、provider、model_rev、budget、base_revision 与 input_sha。Response 关联 task_id 和 input_sha，含 scenes[]、shots[]、event_links[]、used_facts[]、unanswered[]、proposals[]、open_threads[]。每个镜头必须绑定场、演员、机位、动作、情绪和对白时长，音色与资产可写待定但不得放行制作。

状态为 draft → issued → waiting → received → validated → proposed → approved。waiting 可进入 paused 或 uncertain。先落盘再对外发放。相同任务和结果摘要重放返回原决定，内容不同保留多个候选，基线过期只入历史。切模型重新核定隐私和费用，另建 attempt，保留父任务与文风回归样本。审批成功才向 S3 登记实际使用、未命中及提案。工作台写入沿用 outbox 对账。

每个原著事件可关联多场，一场可合并多个事件。处置率为已获批准且有有效落点或批准删除的唯一事件数除以冻结事件数。保留率分子排除删除，另报关键事件两项指标。空集合不可通过。原创单列。伏笔记录 planted_at、due_at、resolved_at、owner、延期依据和版本。

## 存储、测试和退出

初期外部 JSONL 按作品分区。接入业务库时以 series、revision、event_id 存版本并以关联表记录场次，唯一约束防重。迁移先读旧表生成只读副本，比对数量、摘要和证据后切换，回退恢复旧读指针。测试重复别名、跨章合并、无证删节、导演信息泄露、配额暂停、旧答复、恶意文本与供应商切换。交付两个阶段样本、盲审分项、覆盖差异、旧稿回放及 S3A-01 至 04 记录。
