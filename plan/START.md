# AI 短剧生产系统｜v1.1 · ComfyUI 版

**Leo /《AI 公寓》　2026-12-23**　完整解压到 Windows 短路径。不要从压缩软件内直接启动。运行记录和工程保存在包外。v1.0 原版独立留存。

[当前交接与仓库说明](../HANDOVER.md)　·　[总方案与架构图](01-Plan/PLAN.md)　·　[源码与执行约定](AGENTS.md)

## 版本提醒

仓库版请先读 [根目录交接](../HANDOVER.md)。本文件保留原执行包说明，当前进度以仓库根文档为准。隐私媒体、旧环境附件、离线 HTML 与 PDF 在 Leo 的 v1.1 ZIP 中。下列原始命令在本机完整解压包目录执行。

## 首轮指令模板

> 以本包 START.md 为入口，先读 AGENTS.md、01-Plan/PLAN.md 和 02-Runbooks/S0.md。首次只做 S0 本地基线与 S1 的 ComfyUI 单镜预检和试拍。先检查已有环境和原件，在包外建立工作区。用第 14 镜生成约 5 秒新视频，给我看原片、峰值与报告，等我确认再扩展 16、17。授权范围内可准备本地源码副本，不向任何远程仓库推送，不付费，不发布，不并行启动重模型。未完成对照时明确写“等质未验”。记录阻塞和下一步，不能编造签收或重复投递未知任务。

## 执行顺序

| 单元 | 操作手册 | 详细依据 |
|---|---|---|
| S0 | [源码与环境基线](02-Runbooks/S0.md) | [工程总则](03-Engineering/BASE.md) |
| S1 | [ComfyUI 试拍](02-Runbooks/S1.md) | [质量对照](05-QA/BLIND.md) · [试拍单](06-Handoff/PILOT.md) |
| S1A | [ArcReel 隔离验证](02-Runbooks/S1A.md) | [上游与许可](07-Evidence/SOURCES.md) |
| S2 | [原生工作流联调](02-Runbooks/S2.md) | [绑定和对账规格](03-Engineering/S2.md) |
| S2A | [开源组件选型](02-Runbooks/S2A.md) | [组件适配规格](03-Engineering/S2A.md) |
| S3 | [剧情记忆](02-Runbooks/S3.md) | [开发文档](03-Engineering/S3.md) |
| S4 | [局部返工](02-Runbooks/S4.md) | [开发文档](03-Engineering/S4.md) |
| S5 | [批量交付](02-Runbooks/S5.md) | [开发文档](03-Engineering/S5.md) |

[验收矩阵](05-QA/cases.csv)　·　[工作拆分](06-Handoff/QUEUE.md)　·　[交接单](06-Handoff/HANDOFF.md)　·　[接口文件](04-Contracts/README.md)　·　[恢复演练](05-QA/OPERATIONS.md)

包根目录可用 Python 3.10+ 标准库执行以下离线校验。

```powershell
python -B 08-Tools/verify.py
python -B 08-Tools/scenarios.py
python -B 07-Evidence/Pilot/tools/check.py verify
```

首轮无需打开 WanGP 对照压缩包。交付物含设计、工作流样例、素材与工具，不含模型、平台安装包、凭据或实际 MP4。接口定义通过与真机验收分开记录。

[本次验证记录及复查入口](07-Evidence/VALIDATION.md)
