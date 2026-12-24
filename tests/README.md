# 工程自检

在根目录执行 `python -B -m unittest discover -s tests -v`。测试使用临时 Git 仓和假版本，覆盖克隆、摘要、备份、恢复、拒绝损坏内容和文档引用。执行 `python -B plan/08-Tools/scenarios.py` 检查合成场景。真实上游基线需另用 `scripts/verify_sources.py` 验证。请勿把这些测试视为渲染或在线回传通过。

v1.2 增加 test_plan.py。修订阶段时同步更新 manifests/plan.json、QUEUE.md、cases.csv、路线图、总方案、START.md 和交接文档，再运行上述命令。状态表只写实测，验收模板保留空白基线。
