# A05 · Windows 单机离线恢复

**进入条件**　A03 成功，保存可工作的 ComfyUI 提交、Python 解释器、系统与驱动版本、模型哈希及 WF-005 导出。由桌面端制作，Leo 复核授权及可用介质。软件、素材、权重分开保存，按许可限制访问，凭据另行配置。S0 Git bundle 不包含运行时依赖。

## 制作封存

1. 在工作盘外或独立介质新建有版本号的目录，先核算可用盘和临时峰值。复制源代码 bundle、Git 与 Python 安装介质、FFmpeg、可用驱动的版本及合规离线安装源、节点和前端资源、权重、工作流、已审输入和参考输出。登记 [封存表](../06-Handoff/offline.csv)。禁止复制凭据、浏览器会话和未脱敏配置。
2. 按已验证解释器生成冻结依赖，核对本地路径、可编辑源码和 CUDA 特定构建。以下在有网制作端运行，变量指向外部新目录及 S1 解释器。按版本分别准备与官方来源匹配的 PyTorch 轮包，先放入 wheels。不可自动改用不同构建。缺轮包时在受控构建机制作、登记编译工具及来源并复测。

```powershell
& $Py -m pip freeze | Set-Content "$Archive\requirements.lock" -Encoding utf8
if ($LASTEXITCODE) { throw 'Freeze failed' }
& $Py -m pip download --only-binary=:all: --find-links "$Archive\wheels" --dest "$Archive\wheels" -r "$Archive\requirements.lock"
if ($LASTEXITCODE) { throw 'Resolve missing artifacts before sealing' }
```

3. 逐项记录来源、许可、平台、文件大小、相对路径和 SHA-256。用 Get-FileHash 检查复制后的每个文件，将签收清单保存在另一可信位置。遇到禁止归档项记录限制并标 BLOCKED。安装 ArcReel 后增补已验证镜像、Compose 模板、数据库版本和数据恢复说明。每个新模型或节点采用后重做相关增量封存。

## 干净恢复与退出

只在断开外部访问、保留本机回环的测试副本操作，禁止改变宿主机全局网络设置。重新校验清单，用匹配解释器创建空 venv。不能用原环境的缓存补缺，拒绝含远程 URL 或未归档绝对路径的依赖项。

```powershell
& $FreshPython -m pip install --no-index --no-cache-dir --find-links "$Archive\wheels" -r "$Archive\requirements.lock"
if ($LASTEXITCODE) { throw 'Offline install failed' }
& $FreshPython -m pip check
if ($LASTEXITCODE) { throw 'Dependency conflict' }
```

在新目录从 bundle 检出锁定提交、复位节点和模型、重新校验输入，确认没有旧 Worker。按 S1 重新跑第 14 镜，明确新 run_id 和 take。比对参数、模型、媒体解码、动作与角色，不要求扩散输出逐字节一致。记录冷启动、恢复总时长和缺件。缺件、联网依赖或不能出片均不得通过 S1-05。失败停测试实例，保留原环境。S5 再做 [联合恢复](OPERATIONS.md)。
