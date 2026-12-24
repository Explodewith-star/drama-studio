# Windows 桌面端 Codex 交接单 · v1.2 · 2026-12-24

**本轮只接 Z01 → A01 → A02，止于第 14 镜人工确认。** 计划版本与素材基准分开。请用本仓 [路线图](ROADMAP.md)、[任务依赖](plan/06-Handoff/QUEUE.md) 和 [验收表](plan/05-QA/cases.csv)。本机 v1.1 原包只提供试拍媒体、基准工作流、素材校验与配套脚本。旧包的推荐安装路线和排期已被替代。新增阶段的文档不代表可运行模块。

**起点**　先查 [项目进度](PROJECT_STATUS.md)、[未决事项](KNOWN_ISSUES.md) 与 [当前任务](CURRENT_TASK.md)。主仓与三个私有源码副本分开管理。以下私仓步骤供维护者使用，普通读者请从 [快速体验](README.md) 开始。收到 Leo 的本机部署任务后，先完成 S0 本机恢复，再做 S1 首镜。Windows 10 Pro 22H2、i7-13700KF、RTX 4080 16GB、32GB RAM，供电约 850W 未核实。

## 0　进入正确的仓库

已有克隆先核对 git remote -v、git status 和分支，保留未提交内容。首次接手时在授权的空父目录执行下面命令。GitHub 网页与 Windows Git 凭据分开，使用本机 Git 凭据管理器。不要把密钥粘贴进脚本或对话。

```powershell
git clone --branch main https://github.com/Explodewith-star/drama-studio.git
if ($LASTEXITCODE) { throw 'Check GitHub account access' }
Set-Location .\drama-studio
git rev-parse HEAD
git status --short --branch
python -B scripts/project_status.py
if ($LASTEXITCODE) { throw 'Check Python and repository version' }
python -B scripts/audit_refs.py
if ($LASTEXITCODE) { throw 'Record ref differences before using private copies' }
```

该命令会比对三个私库的 1,207 条来源引用，新增分支单列。云端已核对全部原始分支名称、标签数量和关键提交。目标机需要补全每个引用的 ID 比对。ArcReel 的 main 已领先锁定版本，ComfyUI 默认分支为 master，两个候选版本均有 studio-main。请用锁定 SHA。三份完整离线备份由 Leo 保管，适用独立恢复路径。历史差异见 [复核说明](docs/acceptance/README.md)。

## 1　恢复前核对

1. 在本机授权目录打开本仓，记录当前提交、分支与工作树。准备 Python 3.10+ 和 Git。独立工作根示例 D:\DramaWork，改成真实可写盘。检查磁盘、驱动和电源，关闭其他确认可停的占卡应用。不要清理现有项目。
2. 从 [版本表](VERSION_MATRIX.md) 和 manifests/repositories.lock.json 读取安装提交。核对远端状态后只从已验证私有副本拉取。已有目录先核对来源，不能覆盖。若改用离线恢复，在新目录用以下命令核验。部署前需满足 S0 目标提交与文件树一致。
3. 找到 Leo 的 AI短剧生产系统-完整项目执行包-v1.1.zip。完整解压到包外，用内含 08-Tools/verify.py 与 07-Evidence/Pilot/tools/check.py verify 校验。比对本仓 manifests/original-plan.sha256 与解压包 SHA256SUMS.txt。不要将素材传入远端。若缺失只完成环境预检。

## 2　Windows 执行示例

```powershell
$Work = 'D:\DramaWork'
.\scripts\bootstrap.ps1 -Work $Work
python -B -m unittest discover -s tests -v
if ($LASTEXITCODE) { throw 'Review failed checks before setup' }
python -B scripts/clone_repositories.py --sources "$Work\sources" --only ComfyUI
if ($LASTEXITCODE) { throw 'Check GitHub access or use the verified offline recovery' }
python -B scripts/verify_sources.py --sources "$Work\sources" --only ComfyUI
if ($LASTEXITCODE) { throw 'Source mismatch' }
$Lock = Get-Content -Encoding UTF8 -Raw .\manifests\repositories.lock.json | ConvertFrom-Json
$Sha = ($Lock.repositories | Where-Object name -eq 'ComfyUI').commit
Write-Output $Sha
```

脚本默认使用系统 Git 已有认证。私有 Git 操作不可用时不向第三方发送凭证。离线备份在本地新目录核对 manifests/backup.sha256，随后 `git clone --bare <路径>\ComfyUI.bundle <工作目录>\sources\ComfyUI.git`，执行同一个 verify_sources 命令。使用此路径时跳过 clone_repositories。ArcReel 到 S1A 前准备，WanGP 到等质对照时准备。

完成 [Z01 恢复](plan/02-Runbooks/S0.md) 后记录未实测组件。新建独立工作分支，变更先合入 develop。下列目录务必区分清楚。

| 操作 | 工作目录 | 成功证据 |
|---|---|---|
| 仓库脚本与测试 | drama-studio 根 | 计划 1.2、主仓 SHA、引用及用例结果 |
| 原件校验、固定三镜脚本 | 完整 v1.1 解压包根 | 原始清单与媒体校验结果 |
| 安装与启动 | 独立工作盘的 lab 和 venv | 锁定源码、CUDA 和节点信息 |
| 记录与媒体 | 外部工作盘 records 和 media | 新 run_id、输出摘要、可回退点 |

## 3　只生成首镜

首选 [S1 源码路径 B](plan/02-Runbooks/S1.md) 使用指定提交，依完整解压包运行。若用官方便携版，需另记实际版本、来源与 SHA，不能将其自动视为同一源码版。模型名参考 manifests/models.lock.json。S0 云端未安装模型。确认首帧 14.png 已激活，WF-005，1024×576、121 帧、24 fps、种子 4217、20 步、batch 1。检查本地队列为空才提交一次，超时先查原 prompt_id 和输出。

## 4　交还 Leo

本机复核先记录主仓 HEAD、引用检查输出、源提交、工作流校验、驱动与可用磁盘，未生成镜头时按实际状态交接。试拍完成后先交 14.mp4 原片、眼神和发饰观察、实际参数、显存与系统内存峰值、耗时、缺陷、复现与停机步骤。更新 [试拍单](plan/06-Handoff/PILOT.md) 副本和根目录进度，仅同步脱敏证据。收到首镜反馈后再扩展 16 和 17。更晚阶段见 [路线图](ROADMAP.md)。


## 5　每次同步

在 develop 派生的任务分支提交脱敏记录。更新 PROJECT_STATUS.md、CURRENT_TASK.md、HANDOVER.md、TEST_REPORT.md 及 manifests/status.json。记录日期、执行人、工单、分支和提交、实际命令与退出码、产物摘要、已知问题及下一步。若遇到错误，保留原日志于外部 records 目录，仓库只收录脱敏摘要。已有任务先恢复状态，不重复提交推理。主仓按公开范围管理，提交前确认暂存区没有私有素材、个人路径、原始日志、令牌或模型，审核后合入 main。

## 6　后续任务切换

1. 收到 Leo 首镜认可才做 A03。通过后分别排 A04 盲评、[A05 离线恢复](plan/05-QA/OFFLINE.md)、B01 工作台与 [V01 视觉](plan/02-Runbooks/S1B.md)，重任务不得同时运行。
2. 仅工作台签收后运行 C01–C04。C04 和 V02 汇合做 [M01–M02](plan/02-Runbooks/S2B.md)。M02、A04、A05 都通过且获试播授权后做 [T01–T03](plan/02-Runbooks/S2C.md)。先交新剧本 60–90 秒试播与一次局部返工。
3. T03 签收后进入 S2A、S3、[S3A](plan/02-Runbooks/S3A.md)、S4、[S4A](plan/02-Runbooks/S4A.md)、S5。按 [任务 JSON](manifests/plan.json) 检查前置和签收，不单按字母排序。旧会话如果已产出有效成果，先补证和映射，不重复出片。
