# S2A 开发规格｜组件适配与替换

组件边界均采用纯数据输入输出。增加实现时保持同一契约，使用副本做回归。单独保留每个上游的许可证、版本和修改。

| 适配器 | 输入与实现 | 输出及失败策略 |
|---|---|---|
| [Character Knowledge Matrix](https://github.com/loganpendragonmultiverse/character-knowledge-matrix) | Python，核对 1.3.2 后调用 build_matrix。使用 scenes、characters、revelations、knowledge、uses，以 through 截断。每集可多场，场内 event_order 必须完整且唯一 | 编辑证据表和冲突，仅给编辑。角色端按批准条目重新构造允许字段。false-belief 单独保存角色信念值，不用真值填充。缺证据返回未知 |
| [NetworkX](https://github.com/networkx/networkx) | 有向边为输入 → 产物，检查 is_directed_acyclic_graph，按 descendants 取下游，对诱导子图拓扑排序。多依赖类型另存证据集合 | 受影响节点、路径及依赖类型。环、孤立节点或缺边进入复核，不自动删除素材 |
| [CanonTracker](https://github.com/tektikas/canontracker) | 先用虚构文本评估可否以只读 MCP 和提案入口交换证据。检查自身数据库、审批和离线能力 | 仅允许一个审批权威。无法无损导出、强依赖云端或许可不适用就保留内部流程 |
| [Graphiti](https://github.com/getzep/graphiti) | 只接收已准入、已隔离的事实副本。按作品、修订、角色和场内边界限制查询，再检查返回的引用 | 返回候选事实 ID，正式信息从已审事实表重读。无权限、超时或不可追溯时退回结构化查询 |

开发交付以三个函数为准。`project_view(snapshot, viewer, position)` 只返回许可内容。`check_uses(snapshot, usages)` 输出冲突与证据。`impact(graph, changed, mode)` 输出可解释的检查和重做列表。原报告、导演计划、未来信息不得写入角色缓存、日志或越权报错。

测试先用 08-Tools/scenarios.py 的预期值，再对组件实际输出做差异比较。第 152 集台词在旧版通过，新版报提前知情。第 140 集即便观众已知也不能透出真实用途。候选评估用调试集，保留 S3 盲测集。记录峰值、P95、配置及数据删除和恢复方案。不得以样例演示代替真实组件测试。
