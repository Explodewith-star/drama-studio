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
- 待验项目包括私有仓回读、Windows 启动脚本、环境兼容、媒体生产与等质盲评。

## 复测记录

标准库 4 项用例全部通过，包括损坏备份和重复目标的拒绝测试。三镜及端点的四个 JSON 摘要通过。合成 200 集三种视角与第 17 镜两类返工路径通过。实际三个仓库均由 verify_sources.py、verify_backup.py 再次校验，详见 [源副本结果](docs/acceptance/verification.json) 和 [独立恢复结果](docs/acceptance/restored.json)。上述操作不产生实际视频。
