# 工程自检

在根目录执行 `python -B -m unittest discover -s tests -v`。测试使用临时 Git 仓和假版本，覆盖克隆、摘要、备份、恢复、拒绝损坏内容和文档引用。执行 `python -B plan/08-Tools/scenarios.py` 检查合成场景。真实上游基线需另用 `scripts/verify_sources.py` 验证。请勿把这些测试视为渲染或在线回传通过。
