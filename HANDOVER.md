# 给 Windows 桌面端 Codex 的交接单

**起点**　先查 [项目进度](PROJECT_STATUS.md)、[未决事项](KNOWN_ISSUES.md) 与 [当前任务](CURRENT_TASK.md)。执行范围为 Leo 指定的 S0 本机恢复与 S1 首镜。不要凭云端源码验收自动部署。Windows 10 Pro 22H2、i7-13700KF、RTX 4080 16GB、32GB RAM，供电约 850W 未核实。

## 1　恢复前核对

1. 在本机授权目录打开本仓，记录当前提交、分支与工作树。准备 Python 3.10+ 和 Git。独立工作根示例 D:\DramaWork，改成真实可写盘。检查磁盘、驱动和电源，关闭其他确认可停的占卡应用。不要清理现有项目。
2. 从 [版本表](VERSION_MATRIX.md) 和 manifests/repositories.lock.json 读取安装提交。核对远端状态后只从已验证私有副本拉取。已有目录先核对来源，不能覆盖。若改用离线恢复，在新目录用以下命令核验。部署前需满足 S0 目标提交与文件树一致。
3. 找到 Leo 的 AI短剧生产系统-完整项目执行包-v1.1.zip。完整解压到包外，用内含 08-Tools/verify.py 与 07-Evidence/Pilot/tools/check.py verify 校验。比对本仓 manifests/original-plan.sha256 与解压包 SHA256SUMS.txt。不要将素材传入远端。若缺失只完成环境预检。

## 2　Windows 执行示例

```powershell
$Work = 'D:\DramaWork'
.\scripts\bootstrap.ps1 -Work $Work
python -B -m unittest discover -s tests -v
python -B scripts/clone_repositories.py --sources "$Work\sources" --only ComfyUI
if ($LASTEXITCODE) { throw 'Check GitHub access or use the verified offline recovery' }
python -B scripts/verify_sources.py --sources "$Work\sources" --only ComfyUI
if ($LASTEXITCODE) { throw 'Source mismatch' }
$Lock = Get-Content -Encoding UTF8 -Raw .\manifests\repositories.lock.json | ConvertFrom-Json
$Sha = ($Lock.repositories | Where-Object name -eq 'ComfyUI').commit
Write-Output $Sha
```

脚本默认使用系统 Git 已有认证。私有 Git 操作不可用时不向第三方发送凭证。离线备份在本地新目录核对 manifests/backup.sha256，随后 `git clone --bare <路径>\ComfyUI.bundle <工作目录>\sources\ComfyUI.git`，执行同一个 verify_sources 命令。使用此路径时跳过 clone_repositories。ArcReel 到 S1A 前准备，WanGP 到等质对照时准备。

## 3　只生成首镜

首选 [S1 源码路径 B](plan/02-Runbooks/S1.md) 使用指定提交，依完整解压包运行。若用官方便携版，需另记实际版本、来源与 SHA，不能将其自动视为同一源码版。模型名参考 manifests/models.lock.json。S0 云端未安装模型。确认首帧 14.png 已激活，WF-005，1024×576、121 帧、24 fps、种子 4217、20 步、batch 1。检查本地队列为空才提交一次，超时先查原 prompt_id 和输出。

## 4　交还 Leo

先交 14.mp4 原片、眼神和发饰观察、实际参数、显存与系统内存峰值、耗时、缺陷、复现与停机步骤。更新 [试拍单](plan/06-Handoff/PILOT.md) 副本和根目录进度，仅同步脱敏证据。收到首镜反馈后再扩展 16 和 17。更晚阶段见 [路线图](ROADMAP.md)。
