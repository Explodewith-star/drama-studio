# S1B｜角色、空间与首帧 · 开发规格

[执行手册](../02-Runbooks/S1B.md) · [工程总则](BASE.md) · [共用契约及样例](../04-Contracts/V12.md)

## 边界和数据

在 `src/visual` 编写可独立测试的纯函数，复用工作台资产 ID 和 ComfyUI 图像工作流。先存版本化 JSON，正式库接入后仅迁移索引。Asset 以 project、asset_id、rev 组合唯一，保存 kind、identity、fixed、variants、refs[]、rights_ref、valid_interval 和 approval。Scene 存 layout_rev、坐标系、道具的可变状态和 camera_id 对应的朝向。ShotLook 存镜头三元组、脚本修订、各角色服装版本、scene_rev、机位、灯光、输入输出帧及来源。图像在外部目录按摘要寻址。

## 接口与实现顺序

| 函数 | 输出 | 拒绝条件 |
|---|---|---|
| resolve_look(shot, registry, position) | 有序资产清单及不可变项 | 缺版本 ASSET_MISSING、越期 RIGHTS_EXPIRED |
| plan_frame(look, graph, seed, take) | 参考节点映射、参数、请求摘要 | 工作流无要求的参考能力 UNSUPPORTED_BINDING |
| select_frame(candidate, expected_rev, review) | 新 selection_rev 与内容摘要 | 草稿、过期、错角色或基线冲突 |
| derive_link(source, frame_no, transform) | 真实取帧记录及有向依赖 | 帧越界、未解码、循环引用 |

先定义只读 Registry 与假图像引擎。按角色 ID 绑定具体区域和参考图，双人时不能按数组次序猜身份。能力探测后才使用区域控制。无法分区时走逐人编辑和人工验收。每一步记录输入、遮罩、裁剪、模型与流程哈希。专属 LoRA 另存训练授权、适配底模、版本、强度和留出测试集。

状态依次为草案、候选、选定、锁定，撤权后禁止新使用。选择采用比较并交换，写出选择事件和旧指针。实际首帧、采用的尾帧、角色版本及场景状态写入 S4 边表，纯审片参考不触发重渲染。S4 尚未实现时保留同字段 JSONL。

## 开发交付与回滚

测试集中覆盖同名不同人、双人左右互换、反打坐标、夜景、撤权、重复选择和旧帧替换。模拟两个编辑同时选图，预期仅一个推进版本。用两个环境比较输出时逐项审片，不要求扩散采样结果字节相同。提交适配器、固定样例、资产索引、图像工作流及 S1B-01 至 04 报告。升级先在新目录重建索引，对比选中摘要后切换。回退恢复旧索引及工作流，重新检查授权。
