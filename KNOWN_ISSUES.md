# 已知限制与恢复

- GPU 与 Windows 环境尚未验证。PowerShell 启动脚本在目标系统运行前先审阅。锁定提交通过不代表驱动、Torch 与节点兼容。
- 机密素材与权重不在 Git 中。源代码备份不包含 Python 轮包、Docker 镜像、GitHub 账号权限、Issues、PR 讨论或发布附件。按 v1.1 包恢复试拍输入，先核对摘要。
- 生产版的稳定签收与源码副本分离。上游默认分支可能领先于锁定版本。仅以 manifests/repositories.lock.json 的 commit 部署。上游更新在隔离分支复核。
- 远端状态、分支差异与下一项操作见 [进度](PROJECT_STATUS.md)。远端未证实前不可据本地 URL 或链接推定私有仓已就绪。
- Win10 上 Docker Desktop 与 GPU 驱动兼容性需实机确认。ComfyUI 只开本机回环。S1A 容器若无法连回宿主，先做隔离验证，不要公开推理端口。
