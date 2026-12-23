# S1A｜ArcReel 独立工作台验证

**决策问题** 能否在不被迫调用额外收费模型的前提下，用现有一镜完成回传、预览、二次选版、导出与恢复？本单元不开发新服务。依赖 S1 实际 14.mp4、原始 14.png、脚本与已签收的运行记录。

## 1　准备独立环境

读 [版本依据](../07-Evidence/SOURCES.md)。若本机可用的 Docker、Compose、Git 或 Linux 容器运行条件缺失，先记录实际版本与阻塞。不得为了过关静默更新 Windows 或改变虚拟化配置。可改在获准的独立测试机上用非敏感素材验证，标记原机未测。

以下操作只针对新建的受控副本。先检查端口 1241 无占用、磁盘足够。在 PowerShell 执行，每次新开终端恢复变量。依赖镜像构建需要访问上游网络。

```powershell
$Work = 'D:\DramaWork'
$Repo = Join-Path $Work 'lab\arcreel040'
if (Test-Path $Repo) { throw 'Choose a new sandbox directory' }
docker compose version
if ($LASTEXITCODE) { throw 'Compose unavailable' }
git clone --branch v0.40.0 (Join-Path $Work 'sources\ArcReel.git') $Repo
if ($LASTEXITCODE) { throw 'Clone failed' }
$Sha = git -C $Repo rev-parse HEAD
if ($Sha -ne '199a2831a976dd4f3d98f0ecb459f532adbfb6ae') { throw 'Revision mismatch' }
Set-Location (Join-Path $Repo 'deploy')
Copy-Item .env.example .env -ErrorAction Stop
Copy-Item docker-compose.yml compose.pilot.yml -ErrorAction Stop
```

只在本机填 .env 的 AUTH_USERNAME、AUTH_PASSWORD、AUTH_TOKEN_SECRET，使用独立长随机凭据，保留身份认证，禁止把值粘贴到任务记录。检查 compose.pilot.yml 中的挂载、网络和运行权限。按原文件注释使用 build: ../ 从固定提交构建，去掉 image: arcreel/arcreel:latest，经核准也可用已验证匹配的镜像摘要。将端口发布缩到 127.0.0.1:1241:1241。构建未固定的上游基础镜像仍可能变化，保留最终镜像标识。若环境不接受运行权限，停止该部署路径，不放宽宿主机全局设置。

```powershell
docker compose -p apartmenttest -f compose.pilot.yml config --quiet
if ($LASTEXITCODE) { throw 'Invalid configuration' }
docker compose -p apartmenttest -f compose.pilot.yml up --build -d
if ($LASTEXITCODE) { throw 'Startup failed' }
docker compose -p apartmenttest -f compose.pilot.yml ps
Invoke-RestMethod -Uri 'http://127.0.0.1:1241/health'
```

服务就绪后再查健康和登录，确认本机以外不可访问。仅用 SQLite 测试实例。不要指向生产目录或同时运行另一份同名 Compose 工程。

## 2　导入一镜与两次选版

1. 从空项目开始，项目名用 `Apartment-Pilot-v01`。选择使用首帧的分镜视频流程。人工创建一集和一个有效镜头，核实是否必须配置文本模型。若被强制要求真实调用，记录阻塞点，停止收费动作。
2. 记录本地镜号 14、工作台分集 ID、script_file、实际 shot_id 和当前修订。用 [镜头映射模板](../06-Handoff/shot-map.csv)。上传 14.png、第一版 MP4，检查预览，选用并导出。可使用 UI。此步骤手工完成。自动导入工作流见 S2。
3. 上传第二份有明确差异的合法测试视频。允许用同镜头人为裁剪副本测试版本，标注“文件往返”。切到第二版，再恢复第一版，核对实际选用素材 ID 和原始文件摘要。若转码，另核对输出轨道、时长和源版本映射，不能要求重编码文件与原文件字节一致。
4. 关应用后重开，确认记录未丢失、选择正确。备份完整测试数据根与配置，在独立目录和不同端口恢复验证。确认原件未改变。
5. 可选验证 MCP。只在已批准的本机客户端使用 /mcp，先查 list_projects 和 get_episode_script。写入用副本核验 base_revision 冲突。分别记录本机 Codex、云端 Dot 和手工路径，互不代验。

## 3　签收与回退

验收 S1A-01 至 S1A-03。通过后保留版本 ID、屏幕证据、导出片和脱敏部署记录，指定后续主剪辑入口。正式自动接入前不要求额外开通 MCP。若工作台无法独立产出或无法保留版本，退回 S1，先比较适配成本。

```powershell
docker compose -p apartmenttest -f compose.pilot.yml stop
```

不要删除卷。回退使用原始试拍工程。运行 `docker compose ... start` 时沿用同一目录、项目名和文件参数。
