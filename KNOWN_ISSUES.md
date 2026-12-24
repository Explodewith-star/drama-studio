# 已知限制与恢复

- GPU 与 Windows 环境尚未验证。PowerShell 启动脚本在目标系统运行前先审阅。锁定提交通过不代表驱动、Torch 与节点兼容。
- 机密素材与权重不在 Git 中。源代码备份不包含 Python 轮包、Docker 镜像、GitHub 账号权限、Issues、PR 讨论或发布附件。按 v1.1 包恢复试拍输入，先核对摘要。
- 生产版的稳定签收与源码副本分离。上游默认分支可能领先于锁定版本。仅以 manifests/repositories.lock.json 的 commit 部署。上游更新在隔离分支复核。
- 远端状态、分支差异与下一项操作见 [进度](PROJECT_STATUS.md)。远端验收记录见 docs/acceptance/github.json。
- Win10 上 Docker Desktop 与 GPU 驱动兼容性需实机确认。ComfyUI 只开本机回环。S1A 容器若无法连回宿主，先做隔离验证，不要公开推理端口。
- GitHub 网页与连接器认证独立于桌面 Git。云端命令行没有私仓凭证，尚未从 GitHub 私库整库重克隆。原版备份恢复、远端抽检、桌面完整复核的范围见 TEST_REPORT.md。
- 三个私有源码副本保留上游的 .github/workflows。停用 Actions 的设置保存被自动审批拒绝，未获这项单独授权。未来推送可能触发 CI、发布任务或产生用量，需在开发前审阅。检查默认分支及机器人分支，不自动合并依赖更新。

- v1.2 视觉、TTS、口型、自动审核的候选模型与节点尚未在本机选定。Dot 自动接口、常驻方式和 ArcReel 的完整剪辑能力仍待实测。S1-05 尚无离线运行介质验收。不得用占位样本填报完成。
