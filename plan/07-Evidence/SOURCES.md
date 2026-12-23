# 版本与依据｜2026-12-23

[ComfyUI 源码](https://github.com/Comfy-Org/ComfyUI) · [Windows 便携版](https://docs.comfy.org/installation/comfyui_portable_windows) · [独立安装](https://docs.comfy.org/installation/manual_install) · [HTTP 路由](https://docs.comfy.org/development/comfyui-server/comms_routes)

[Wan 2.2 官方工作流说明](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [原始节点示例](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_ti2v.json) · [模型文件](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files) · [H3 可选](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native)

[ArcReel 固定版接入说明](https://github.com/ArcReel/ArcReel/blob/199a2831a976dd4f3d98f0ecb459f532adbfb6ae/website/docs/guide/comfyui.md)。本包按官方模板的节点与连线构造 API 示例，启用 56 号输入，固定 1024×576、前缀、提示词与种子，显式要求 MP4。源模板是画布 JSON。上线前按实际版本重导出并记录摘要。

| 物料 | 使用方式 | 证据等级 |
|---|---|---|
| [新试拍清单](Pilot/pilot/production.json) | 三镜原图与原声 | 输入已校验，成片未生成 |
| [WanGP 对照附件](../../integrations/wangp/README.md) | 原始试拍包，仅供同条件对照或已授权回退 | 只读其中的安装、生成与排障，忽略旧阶段安排和工程指令 |
| [原版发布记录](https://github.com/ArcReel/ArcReel/releases/tag/v0.40.0) | 固定 SHA 199a2831a976dd4f3d98f0ecb459f532adbfb6ae | 不按 latest 自动升级 |
| [供应商说明](https://github.com/ArcReel/ArcReel/blob/v0.40.0/website/docs/guide/providers.md) 与 [部署说明](https://github.com/ArcReel/ArcReel/blob/v0.40.0/website/docs/ops/deployment.md) | 对照端点配置、单进程运行、备份边界 | 按固定版使用 |
| [WanGP](https://github.com/deepbeepmeep/WanGP) · [API](https://github.com/deepbeepmeep/WanGP/blob/main/docs/API.md) · [Showrunner](https://github.com/deepbeepmeep/WanGP/blob/main/docs/SHOWRUNNER.md) | 实机固定可工作的提交并导出设置，禁止假定 main 不变 | 实测留证 |
| [ArcReel NOTICE](https://github.com/ArcReel/ArcReel/blob/v0.40.0/NOTICE) · [WanGP LICENSE](https://github.com/deepbeepmeep/WanGP/blob/main/LICENSE.txt) | 对外分发、服务化、售卖输出前按实际版本复核软件、模型及素材许可 | 不包含发布许可或授权证明 |

本包以当前规划替代旧版“第二阶段全面自建平台”设想。原有版本追踪、审核、可靠恢复与局部返工要求分别纳入 S1A、S2、S4、S5。历史文档里的可选工具不自动纳入采购或开发范围。纯 Python 长期记忆实验、独立通用平台重写均未纳入生产主线。

测试素材只供原项目授权范围内验证。分发资料前核对原著、角色、参考图、音乐与声音许可，向外部开发团队移交时另做脱敏副本。本包没有将上游平台、模型或登录配置再分发。
