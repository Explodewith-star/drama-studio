# Drama Studio · AI 短剧生产系统

面向 Leo 的单机短剧生产主工程。首个验证项目是《AI 公寓》。制作工作台为 ArcReel，ComfyUI 负责本机推理。WanGP 只用于画质对照与回退。

**v1.2 · 2026-12-24**　[13 阶段路线](ROADMAP.md) · [总方案](plan/01-Plan/PLAN.md) · [执行与开发](plan/START.md) · [验收清单](plan/05-QA/cases.csv)

![从创作到交付的目标架构](plan/01-Plan/architecture.png)

**接手顺序**　先读 [进度](PROJECT_STATUS.md)、[当前任务](CURRENT_TASK.md) 和 [桌面交接](HANDOVER.md)。工程纪律见 [AGENTS](AGENTS.md)。

| 要找什么 | 入口 |
|---|---|
| 总体决策与架构 | [v1.2 总方案](plan/01-Plan/PLAN.md) · [架构图](plan/01-Plan/architecture.png) · [变更原因](DECISIONS.md) |
| 各阶段任务 | [路线图](ROADMAP.md) · [工单](plan/06-Handoff/QUEUE.md) · [验收表](plan/05-QA/cases.csv) |
| 固定版本 | [版本矩阵](VERSION_MATRIX.md) · [仓库锁](manifests/repositories.lock.json) · [许可](LICENSE-INVENTORY.md) |
| 部署、升级和恢复 | [脚本用法](scripts/README.md) · [运行报告](TEST_REPORT.md) · [已知问题](KNOWN_ISSUES.md) |
| 开发 | [工程总则](plan/03-Engineering/BASE.md) · [接口](contracts/README.md) · [测试](tests/README.md) |

本仓只保存制片资料、工作流、测试、契约和来源记录。第三方上游分别管理。模型、声音、定妆图与试拍视频不进 Git。桌面端使用 Leo 的完整 v1.1 执行包作为本地素材源，核对 [原件摘要](manifests/original-plan.sha256)。不要把整个解压目录拖进仓库。

[变更记录](CHANGELOG.md) · [第三方说明](THIRD-PARTY-NOTICES.md) · [状态数据](manifests/status.json)

## 私有工程导航

| 仓库 | 用途 | 默认分支 | S0 基线 |
|---|---|---|---|
| [drama-studio](https://github.com/Explodewith-star/drama-studio) | 交接、计划、工作流与工具 | main | [进度](PROJECT_STATUS.md) |
| [drama-comfyui](https://github.com/Explodewith-star/drama-comfyui) | 单卡生成 | master | [v0.49.3](https://github.com/Explodewith-star/drama-comfyui/tree/studio-main) |
| [drama-arcreel](https://github.com/Explodewith-star/drama-arcreel) | 工作台 | main | [v0.40.0](https://github.com/Explodewith-star/drama-arcreel/tree/studio-main) |
| [drama-wangp](https://github.com/Explodewith-star/drama-wangp) | 隔离对照与回退 | main | [对照快照](https://github.com/Explodewith-star/drama-wangp/commit/57dacc42903f0e7e7bff46c771edf6f232d5a801) |

部署按锁定 SHA，首次恢复优先遵循根目录交接单。plan 内为 v1.2 当前手册，v1.1 原包只提供基准素材及配套校验工具，旧的公网克隆步骤在私仓就绪后不重复执行。
