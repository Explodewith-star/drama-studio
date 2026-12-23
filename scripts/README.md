# 运维入口

从主仓根目录运行，需 Git 和 Python 3.10+。所有路径为示例，优先使用已经有权限的独立目录。脚本只用标准库。认证由 Git 凭据管理器提供，脚本不接受明文 Token。

```powershell
$Work = 'D:\DramaWork'
.\scripts\bootstrap.ps1 -Work $Work
python -B scripts/project_status.py
python -B scripts/check_environment.py
python -B scripts/check_dependencies.py
python -B scripts/clone_repositories.py --sources "$Work\sources" --only ComfyUI
python -B scripts/verify_sources.py --sources "$Work\sources" --only ComfyUI
```

- 默认克隆私有仓到独立裸库，先核对 PROJECT_STATUS。去掉 --only 将处理三个源。--only 可选 ArcReel、ComfyUI、WanGP。需明确重新从官方抓取时才用 --public-source，使用不同目录。现有来源不符时先检查，不能覆盖。
- check_dependencies 复核随库工作流，模型和安装依赖待实机核验。仓库锁记录原始依赖描述文件的散列，尚未安装时不是环境冻结清单。verify_sources 校验基线、Git 完整性、许可证与依赖描述文件。历史分支和标签在 manifests/refs 存档。
- 新备份必须使用空目录。Git bundle 保存本地分支、标签及 HEAD 可达历史，不能替代 LFS 实体、子模块、未提交文件或模型目录。发现基线含 LFS 或子模块时脚本停下，单独归档后复审。

```powershell
$Backup = Join-Path $Work ('backup\' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
python -B scripts/backup_sources.py --sources "$Work\sources" --backup "$Backup"
python -B scripts/verify_backup.py --backup "$Backup"
git clone --bare "$Backup\ComfyUI.bundle" "$Work\recovery\ComfyUI.git"
```

verify_backup 在临时目录重新克隆并检查，操作后不保留恢复工作树。恢复前先核对第二份可信校验记录。主仓本身另外运行 `git bundle create <新文件路径> --all`，从独立介质复核。

```powershell
python -B scripts/sync_upstream.py --sources "$Work\sources" --only ComfyUI
python -B scripts/sync_upstream.py --sources "$Work\sources" --only ComfyUI --fetch-review
python -B scripts/check_license_changes.py --sources "$Work\sources" --only ComfyUI
```

默认 sync_upstream 仅查 HEAD。--fetch-review 只取到 refs/remotes/source-review 下，不推进主线。check_license_changes 对比该引用和基线，显示需人工核查的许可文件，不能保证发现所有文件头或外部条款。评估后才创建 upgrade 试验分支，记录许可、冒烟、内存和画质结果。
