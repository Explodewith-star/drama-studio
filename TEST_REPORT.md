# S0 验收记录｜2026-12-23

云端 Linux。只验证源代码和辅助工具，不代表 GPU 端到端验证。采集可见分支及标签，GitHub PR 内部引用、CI 密钥、发布页附件和模型不属于源码备份。

| 仓库 | 分支 / 标签 | 分支与标签可达提交数 | 离线恢复 |
|---|---|---|---|
| ArcReel | 78 / 70 | 3,488 | 通过 |
| ComfyUI | 787 / 245 | 11,838 | 通过 |
| WanGP | 7 / 17 | 2,031 | 通过 |

各源运行 git fsck --full 和 git lfs ls-files --all，基线树检查 gitlink。未发现需另行获取的 LFS 记录或锁定树子模块。备份使用 git bundle create 加 --branches --tags HEAD；验证 bundle 后在新目录 git clone --mirror，还原库再做 fsck，逐行对比 git show-ref --heads --tags。1,204 条引用一致。

- [恢复包 SHA-256](manifests/backup.sha256) 以包内 .bundle 为单位，镜像含完整可达历史，原始分支与标签清单见 [refs](manifests/refs)。
- 纯 Python 本地测试见 [测试入口](tests/README.md)。未对真实生产仓执行变更测试。
- 待验项目包括从私有 Git 完整克隆、逐引用复核、Windows 启动脚本、环境兼容、媒体生产与等质盲评。

## 复测记录

首轮标准库 4 项用例全部通过，包括损坏备份和重复目标的拒绝测试。三镜及端点的四个 JSON 摘要通过。合成 200 集三种视角与第 17 镜两类返工路径通过。实际三个仓库均由 verify_sources.py、verify_backup.py 再次校验，详见 [源副本结果](docs/acceptance/verification.json) 和 [独立恢复结果](docs/acceptance/restored.json)。上述操作不产生实际视频。

## 云端交付复核

- GitHub Importer 对三个源码库均显示完成。四个仓库逐个核对所有者和 private 可见性。默认分支为主仓 main、ArcReel main、ComfyUI master、WanGP main。GitHub 分页列举分支名，与首次采集逐项比对，无遗漏。标签按仓库页面计数，ArcReel 71、ComfyUI 245、WanGP 17。ArcReel 较首次多一个新标签。
- 分支、版本标签和八个源文件的抽检见 [远端回读](docs/acceptance/github.json)。ArcReel 导入时 main 比采集时多一个提交。保留两条旧发布线的四个提交，在独立裸库中只依赖初始主线重新导入增量包，fsck 通过，两个分支头符合预期。详见 [补档说明](docs/acceptance/README.md)。
- 新增引用对比测试后，运行 python -B -m unittest discover -s tests -v，5 项通过。audit_refs.py 对本地 ComfyUI 的 1,032 条和 WanGP 的 24 条全部符合。ArcReel 在另一个目录从上游补齐导入差异后，151 条符合，额外两个本地归档引用按设计报告。
- 云端命令行没有私有 Git 凭据，未以私库为来源完成全量重克隆，也未逐个比对远端全部引用的 ID。桌面端按 HANDOVER.md 补测。GitHub 自动运行的 [ComfyUI Python Linting](https://github.com/Explodewith-star/drama-comfyui/actions) 属于上游工作流，状态在 Actions 页查看，独立于本项目测试。

## 2026-12-24 · v1.2 计划回归

在 Linux 工作副本以 S0 文件树 d8c98bdb01402baf2ef6eed76749631d24355066 为基准，运行以下检查。

| 命令或方法 | 结果 | 范围 |
|---|---|---|
| `python -B -m unittest discover -s tests -v` | 11 项通过 | 5 项基线，6 项方案检查。含前置、重复任务、循环与缺失引用、任务和用例对应、Markdown 链接、图示格式、版本和入口 |
| `python -B plan/08-Tools/scenarios.py` | 通过 | 200 集三视角和两类返工，均为合成数据 |
| `python -B scripts/check_dependencies.py` | 4 份工作流及端点摘要通过 | 真实源依赖与权重待本机检查 |
| 对照派工表、验收表与任务 JSON | 13 阶段、33 工单、54 项用例 | 每个用例恰有一项归属。新增 21 项阶段用例及 1 项环境恢复。所有验收模板初始值为 NOT RUN |

交接约束仍是 Z01 本机复核后再做 A01 和 A02。未实测 PowerShell、Windows GPU、离线安装、口型、试播、真实创作与 Worker。架构 PNG 由 SVG 渲染复核，Mermaid 为业务关系源码。新增接口均为开发规格。
