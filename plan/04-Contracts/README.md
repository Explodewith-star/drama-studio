# 接口与数据清单

| 文件 | 用途 | 约束 |
|---|---|---|
| [14](ComfyUI/14.api.json) · [16](ComfyUI/16.api.json) · [17](ComfyUI/17.api.json) | ComfyUI API 节点表 | 预置首帧与中文提示词，三选一。调用 /prompt 需外包 prompt 字段 |
| [ArcReel 端点](ComfyUI/arcreel.endpoint.json) | S2 对照绑定，完整定义 | 与导入 API 节点表是两种格式。界面仅支持工作流时按 S2 手动绑定 |
| [核对记录](operations.sql) | 可选 SQLite 表 | 记录回执与冲突，不负责推理 |
| [settings.example.json](settings.example.json) | 内部工具参数示例，不能作为 ComfyUI 配置导入 | 运行参数建议，无真实凭据 |
| [proposal.example.json](proposal.example.json) | S3 记忆提案 | 虚构证据，提交前替换为已核准正文及真实摘要 |
| [jade.json](jade.json) | S3 边界测试 | 数字是整集，服务接入前转换成场内位置 |
| [impact.json](impact.json) | S4 传递依赖测试 | 仅模拟三镜后配音与口型两种模式 |
| [capacity.example.json](capacity.example.json) | S5 估算工具 | 假设参数，全部替换后才能用于决策 |
| [delivery.example.json](delivery.example.json) | 封存与复核人员 | 非真实交付。摘要、签收与审批值未填时不可封存 |

提案一次审批只增一个 revision。JSON 中 series 对应 series.id，operation_id 对应 proposal.id，view、field、position、value 分别映射 view_id、field_name、pos、val。expected 和 evidence 在应用层校验。样例基线为 0 且使用新键。写入顺序为锁定 series、检查 head、处理 proposal、同事务写 transition 和 outbox、更新 head。读取顺序如下。参数由可信服务绑定，禁止交给角色任意指定。

```sql
WITH last_edit AS (
 SELECT DISTINCT ON (subject,field_name,pos) *
 FROM drama.transition
 WHERE series_id=:series AND view_id=:view AND revision<=:rev AND pos<=:at
 ORDER BY subject,field_name,pos,revision DESC
), active AS (
 SELECT DISTINCT ON (subject,field_name) *
 FROM last_edit WHERE op<>'withdraw'
 ORDER BY subject,field_name,pos DESC
)
SELECT subject,field_name,val,attitude FROM active
WHERE op='set' ORDER BY subject,field_name;
```

落地还需补充角色与文档引用验证、状态转换审计、事务时审批版本复查、权限、过期策略和数据迁移脚本。主线不复制或更新 ArcReel 内部表。

[v1.2 新阶段数据接口与样例](V12.md) · [任务依赖 JSON](../../manifests/plan.json)
