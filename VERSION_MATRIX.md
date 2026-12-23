# 基线版本与适配记录

| 组件 | 锁定版本 | 部署提交 | 采集时默认分支 | 分支 / 标签 | 适配结果 |
|---|---|---|---|---|---|
| ArcReel | v0.40.0 | `199a2831a976dd4f3d98f0ecb459f532adbfb6ae` | `main` | 78 / 70 | Windows 待测 |
| WanGP | snapshot 2026-12-23 | `57dacc42903f0e7e7bff46c771edf6f232d5a801` | `main` | 7 / 17 | Windows 待测 |
| ComfyUI | v0.49.3 | `a75193d3fb7218b5bc53d8be6f2542a6cbcc5def` | `master` | 787 / 245 | Windows 待测 |

[完整仓库清单](manifests/repositories.lock.json) 中 captured_head 为上游抓取时的提交。安装使用 commit。ComfyUI 版本是首轮候选，须以目标机驱动、节点与首镜实测再签收。WanGP 为对照快照，无生产放行。
