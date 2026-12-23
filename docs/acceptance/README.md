# S0 复核与补档

[质量与故障矩阵](../../plan/05-QA/ACCEPTANCE.md) · [本次报告](../../TEST_REPORT.md) · [原始清单](../../manifests/refs)

## 三个时间点

1. 首次采集使用 manifests/refs 中的三个项目同名 TXT，合计 1,204 条。三个离线包对应这一时间点。
2. 导入时 ArcReel 上游前进一个主线提交。新增两条分支与一个标签，更新 main 和两条 release-please 分支，移除 feat/skill-submission-client-capabilities。在私仓补回原分支，按 [导入变化](../../manifests/refs/ArcReel.import.txt) 覆盖原清单同名项后，总计 1,207 条。标签字段保存原始对象 ID，附注标签与解引用提交可不同。
3. 私有副本还包括自主维护分支。依赖机器人或后续开发创建的额外分支不参与历史源校验。运行 [只读核验](../../scripts/README.md) 发现变化，先对照版本、日期和提交，不能用镜像强推消除差异。

## 恢复 ArcReel 的两条旧发布分支

这两条分支在两次采集间被上游改写。旧提交已经保存在完整离线包。仅有新版私库时，可在含有前置提交 `ffa0892b74a5ee6e5626a779e7efd31467a85a53` 的新裸库中，使用 [增量包](ArcReel-s0-delta.bundle) 恢复四个旧提交。文件 SHA-256 为 `f7decb2cc5023a9f5a85aef3d2379f607ea927f5b5e5d70dc73f8f6afc879c3e`。示例在主仓执行，只导入本地 archive 命名空间。既有引用先停下核对。

```powershell
$Bare = 'D:\DramaWork\recovery\ArcReel.git'
$File = (Resolve-Path '.\docs\acceptance\ArcReel-s0-delta.bundle').Path
if ((Get-FileHash $File -Algorithm SHA256).Hash -ne 'f7decb2cc5023a9f5a85aef3d2379f607ea927f5b5e5d70dc73f8f6afc879c3e') { throw 'Hash mismatch' }
git -C $Bare bundle verify $File
if ($LASTEXITCODE) { throw 'Missing prerequisite' }
if (git -C $Bare for-each-ref refs/heads/archive/s0/) { throw 'Existing archive' }
git -C $Bare fetch $File 'refs/heads/*:refs/heads/archive/s0/*'
if ($LASTEXITCODE) { throw 'Review archive import' }
git -C $Bare fsck --full
git -C $Bare for-each-ref --format='%(objectname) %(refname)' refs/heads/archive/s0/
```

恢复目标为 `c5d603bb94880cdeccdd1e6fbdf0b4401ffb7722` 和 `7580e51773cdb1660785c1590b891bcc5f8bb33b`。常规试拍无需恢复这两条历史发布分支。
