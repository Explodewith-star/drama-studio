# Drama Studio · 进度追踪 · 2026-12-24

**方案 v1.2 已编制，实际阶段仍为 S0 本机恢复待核。** [交接入口](HANDOVER.md) · [任务](plan/06-Handoff/QUEUE.md) · [真实测试范围](TEST_REPORT.md)

| 范围 | 计划与实测 |
|---|---|
| Z01 / S0 | 云端源码接管完成，Windows 全量引用和本机恢复待验 |
| S1、S1A、S2 | 待三镜、独立画质对照、离线重建、选版和回传 |
| S1B、S2B、S2C | 已提供视觉、声音剪辑和整集试播执行及开发规格，均未验收 |
| S2A、S3、S3A、S4 | 待试播评估。新增原著覆盖和编剧盲审 |
| S4A、S5 | 持续执行、质检看板、正式生产与恢复均未放行 |

## S0 历史快照

下表原 S0-01 至 08 改记为 CLOUD-01 至 08，保留原顺序。桌面用例 S0-01、02、03 分别核对 CLOUD-01/02/03、05、08。CLOUD-04/06/07 是主工程、脚本和交接记录。

**2026-12-23 建仓快照**　云端 S0 源码接管与交接已完成。4 个仓库均为 private。Windows 私仓全量复核、模型下载和试拍尚未执行。

| 工单 | 状态 | 证据或余项 |
|---|---|---|
| CLOUD-01 私有仓库 | 通过 | Explodewith-star 名下 4 库逐个回读为 private，有写入权限 |
| CLOUD-02 源码接管 | 已导入 | [版本矩阵](VERSION_MATRIX.md)，[全部来源引用](manifests/refs)，首次采集 872 分支、332 标签。导入时上游变化见下文 |
| CLOUD-03 分支策略 | 通过 | 默认分支、开发线和基线已回读，见 [GitHub 记录](docs/acceptance/github.json) |
| CLOUD-04 主工程 | 已建立 | [主入口](README.md) 和八个阶段手册 |
| CLOUD-05 依赖及许可 | 源码通过 | [清单](LICENSE-INVENTORY.md)。实际驱动、权重及安装版本由目标机补录 |
| CLOUD-06 工具 | 已编写 | [脚本](scripts/README.md)，Windows 运行待验证 |
| CLOUD-07 交接 | 已建档 | [桌面交接](HANDOVER.md) 和 [当前任务](CURRENT_TASK.md) |
| CLOUD-08 恢复 | 本地通过 | [测试](TEST_REPORT.md)，Windows 私有克隆待复核，桌面冷启动属于 S1 |

## 事件记录

- 2026-12-23　核对 v1.1 原件与 GitHub 账号。选定 ArcReel v0.40.0、ComfyUI v0.49.3，WanGP 保留 12 月 21 日提交作对照。
- 2026-12-23　分别保存原始源码、授权和依赖摘要。以分支和标签可达历史生成三个 Git bundle。在独立新目录还原，核对引用一致。没有上传剧本原件、私人录音、角色图片或模型权重。
- 2026-12-23　验证脚本复测三个上游基线和离线恢复，均通过。4 个本地单元测试通过。任务日志位于 docs/acceptance。
- 2026-12-23　云端 Codex 创建四个私有仓库，核实所有者和私有可见性，提交 GitHub Importer 导入。
- 2026-12-23　云端 Codex 推送 [主工程首批 133 个文件](https://github.com/Explodewith-star/drama-studio/commit/75ec2a8628ff6dc0322df1e41c7fc3f5febb3e4d)，本地与 GitHub 文件树一致。
- 2026-12-23　三个 GitHub 导入任务完成。恢复 ArcReel 和 ComfyUI 的默认入口。核对三套 develop、upstream-main 和候选基线。ArcReel 补回一个原分支并保存两条旧发布分支的 [增量备份](docs/acceptance/README.md)。
- 2026-12-23　CLOUD-01 至 CLOUD-08 云端收尾。标准库测试增至 5 项。桌面端先运行只读 audit_refs.py，再按 [交接单](HANDOVER.md) 完成 Windows 复核。最新交接版本由 [本文件提交历史](https://github.com/Explodewith-star/drama-studio/commits/main/PROJECT_STATUS.md) 定位。

- 2026-12-24　云端 Codex 在 [S0 基准](https://github.com/Explodewith-star/drama-studio/commit/5a58368b139f95776d36dc60b53da5fa02c3042e) 上编制 v1.2。加入五组执行与开发文档、运行环境恢复、13 阶段架构图、任务与验收映射。修正 B01/B02 和源码安装路线。当前为文档和离线回归，不改变实机签收。提交号见 [当前版本历史](https://github.com/Explodewith-star/drama-studio/commits/main/PROJECT_STATUS.md)。

- 2026-12-24　主仓开源准备。新增 Apache-2.0、NOTICE、第三方范围说明和公开试用步骤。三份上游副本保持私有。后续仅同步脱敏的项目记录。

## 同步约定

每次交接在此追加日期、执行方、工单、提交号、实际测试与待办。同步 manifests/status.json，变更权限或关键风险写入 KNOWN_ISSUES.md。无需凭会话记忆恢复进度。
