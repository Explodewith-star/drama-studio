# v1.2 实施路线 · 13 个阶段

放行条件与并行准备见 [派工表](plan/06-Handoff/QUEUE.md)，单卡重任务串行。

|阶段|目标|签收依据|工作入口|
|---|---|---|---|
| S0 | 源码与本机恢复 | 私仓引用、恢复记录与许可 | [执行](plan/02-Runbooks/S0.md) · [开发](plan/03-Engineering/BASE.md) |
| S1 | 三镜试拍与对照 | 首镜、三镜、画质对照与环境封存 | [执行](plan/02-Runbooks/S1.md) · [开发](plan/03-Engineering/BASE.md) |
| S1A | 工作台选版 | 双版本切换与恢复 | [执行](plan/02-Runbooks/S1A.md) · [开发](plan/03-Engineering/BASE.md) |
| S1B | 角色、场景与关键帧 | 跨机位样本与可复用首帧 | [执行](plan/02-Runbooks/S1B.md) · [开发](plan/03-Engineering/S1B.md) |
| S2 | 原生回传 | 真实取件、单卡串行与恢复 | [执行](plan/02-Runbooks/S2.md) · [开发](plan/03-Engineering/S2.md) |
| S2B | 声音、口型与剪辑 | 动态时间线及两种对白路径 | [执行](plan/02-Runbooks/S2B.md) · [开发](plan/03-Engineering/S2B.md) |
| S2C | 单集试生产 | 完整试播、指定返工与成本报告 | [执行](plan/02-Runbooks/S2C.md) · [开发](plan/03-Engineering/S2C.md) |
| S2A | 记忆与图组件准入 | 按试播缺口选型与退出 | [执行](plan/02-Runbooks/S2A.md) · [开发](plan/03-Engineering/S2A.md) |
| S3 | 剧情记忆 | 20集、120题与隔离回放 | [执行](plan/02-Runbooks/S3.md) · [开发](plan/03-Engineering/S3.md) |
| S3A | 小说改编与编剧 | 原著覆盖、可续写任务与创作盲审 | [执行](plan/02-Runbooks/S3A.md) · [开发](plan/03-Engineering/S3A.md) |
| S4 | 依赖与局部返工 | 三类改稿、过期拦截与回退 | [执行](plan/02-Runbooks/S4.md) · [开发](plan/03-Engineering/S4.md) |
| S4A | 持续执行与质检 | 断会话演练、三级审核、经验库与看板 | [执行](plan/02-Runbooks/S4A.md) · [开发](plan/03-Engineering/S4A.md) |
| S5 | 分批生产与交付 | 联合恢复与逐集签收 | [执行](plan/02-Runbooks/S5.md) · [开发](plan/03-Engineering/S5.md) |

[当前任务](CURRENT_TASK.md) · [交接单](HANDOVER.md) · [总方案](plan/01-Plan/PLAN.md)
