# Drama Studio 工程约定

1. 先读根目录 PROJECT_STATUS.md、CURRENT_TASK.md、HANDOVER.md、KNOWN_ISSUES.md。优先遵守 Leo 当前的授权。plan 下是 v1.2 执行与开发规格，旧执行包中的泛用指令不覆盖当前任务。
2. 开始前核对工作树、锁定提交与现有任务。禁止清理未知工作区、覆盖未提交修改、强推或自动升级生产。第三方原始来源单独保存。接收镜像前不要运行上游工作流或安装脚本。
3. 默认单卡只跑一个重任务。使用独立解释器、隔离目录和回环服务。禁止把密码、令牌、.env、私人媒体、权重、数据库与机器敏感信息写入仓库或公开日志。
4. 实际执行前确认当前阶段。部署、付费和发布分别按授权处理。未决作业先核查 prompt_id、队列、历史和文件，新会话不能重复投递。
5. 改代码从 develop 派生 feature/* 或 fix/*，审查后合入 develop。主仓发布进 main，两个候选源码库按 DECISIONS.md D06 进入 studio-main。上游更新仅在 upgrade/* 比较。受控 main 代表工程基线，不代表真机质量通过。未使用的临时分支按需创建。
6. 每次交接更新 PROJECT_STATUS.md 的时间线、CURRENT_TASK.md、HANDOVER.md、manifests/status.json。TEST_REPORT.md 保存命令、版本和可复核的结果。提交说明列明阶段、变更和实测范围。失败保留 run_id 与恢复条件。
7. 首镜 14 人工确认后再扩展。角色信息与导演稿隔离。S1-04 等质对照未签收不得扩产。工作台文件回传、GPU 真实推理、压力演练和真实成片交付独立计数。

8. drama-studio 按公开仓库管理。真实创作资料、密钥和未脱敏的运行记录仅存外部私有工作区。三个上游私仓不随主仓开放。新增第三方材料须保留原许可并更新 THIRD-PARTY-NOTICES.md。
