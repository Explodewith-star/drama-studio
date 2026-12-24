# Drama Studio · AI 短剧生产系统

单机 AI 短剧制作的工程方案、工作流示例和 Python 工具。以《AI 公寓》为例，覆盖从剧本改编、角色与场景管理到单镜试拍、剪辑和成片验收。目标架构采用 ArcReel 工作台和 ComfyUI 本地推理，WanGP 供隔离对照。

**当前进展**　可运行离线检查、源码归档与恢复工具、合成剧情测试。完整生产系统仍按阶段建设，Windows GPU 试拍、真实模型联调和整集自动化尚未验收。

## 快速体验

安装 Python 3.10+ 和 Git。在空目录执行以下命令。克隆后这两项检查只用标准库和 Git，不需要 GPU、模型权重、私有仓库或 API 密钥。

```sh
git clone https://github.com/Explodewith-star/drama-studio.git
cd drama-studio
python -B -m unittest discover -s tests -v
python -B plan/08-Tools/scenarios.py
```

第二条检查使用合成数据验证 200 集的剧情视角和返工范围，不生成真实视频。准备自己的授权素材后再参考 [试拍手册](plan/02-Runbooks/S1.md)。维护者的原始试拍包、定妆图、录音和模型权重不随仓库分发。

## 项目导航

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

## 公共上游与维护者副本

| 上游 | 用途 | 参考版本 |
|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 单卡图像与视频生成 | [v0.49.3](https://github.com/Comfy-Org/ComfyUI/tree/v0.49.3) |
| [ArcReel](https://github.com/ArcReel/ArcReel) | 制片工作台 | [v0.40.0](https://github.com/ArcReel/ArcReel/tree/v0.40.0) |
| [WanGP](https://github.com/deepbeepmeep/WanGP) | 隔离对照 | [参考提交](https://github.com/deepbeepmeep/WanGP/commit/57dacc42903f0e7e7bff46c771edf6f232d5a801) |

公开用户如需下载上游源码，请在全新目录使用 `python -B scripts/clone_repositories.py --only ComfyUI --public-source --sources ../studio-public-sources`，此操作需要网络和额外空间。部署按 [锁定版本](VERSION_MATRIX.md) 核对。维护者的三个私有副本、原始素材校验和 `audit_refs.py` 属于内部复现流程，初次体验可跳过。

## 许可与署名

除另有标注外，本项目的原创代码与文档以 [Apache License 2.0](LICENSE) 发布。第三方源码、工作流中的上游内容、模型和素材依其各自条款使用。请查阅 [NOTICE](NOTICE) 和 [第三方声明](THIRD-PARTY-NOTICES.md)。

Powered by ArcReel — https://github.com/ArcReel/ArcReel
