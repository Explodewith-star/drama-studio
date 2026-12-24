# S2B｜配音、口型与动态剪辑 · 开发规格

[执行手册](../02-Runbooks/S2B.md) · [工程总则](BASE.md) · [共用契约及样例](../04-Contracts/V12.md)

## 模块与时间基

`src/audio` 管理 VoiceProfile、LineTake、Pronunciation 和 Alignment。`src/edit` 管理 Clip、Transition、SubtitleCue、Timeline 和 ExportProfile。适配层先读 ArcReel 导出能力，仅为缺口生成 FFmpeg 参数数组。外部文件按相对路径和 SHA 入库，拒绝越界。每条对白保留 text_rev、speaker、voice_rev、emotion、授权引用、采样数、采样率、发音词典版、有效区间和 lip_mode。

时间线锁定有理帧率 N/D，区间左闭右开。48 kHz 音频的镜头最短帧数为 ceil((前留白样本 + 有效样本 + 后留白样本) × N / (48000 × D))。以绝对帧号换算音频边界，禁止逐段截短再相加。例，24 fps 下 2.4 秒对白加首尾各 0.3 秒需 72 帧。生成图要求额外帧时保留原片，剪辑只取时间线需要的区间。

## 函数及状态

| 函数 | 返回与校验 |
|---|---|
| synthesize(line, voice_rev, take) | 候选音轨与样本数。无授权报 VOICE_DENIED，禁自动切云 |
| align(take, script_rev) | 字词或句级样本边界、置信度。低置信请人工校时 |
| plan_sync(shot, take, region) | post、driven 或 silent。driven 缺主体区域报 SPEAKER_AMBIGUOUS |
| compile_timeline(timeline, profile) | 媒体映射、滤镜图、字幕、预计总帧。缺源、非正区间及越界返回 INVALID_RANGE |
| render(plan, expected_digest) | 新目录母版和分轨摘要。版本变化报 STALE_PLAN |

V1 主轨要求连续，V2 用于叠加。A1 至 A4 分别为对白、环境、音效和音乐。S1/S2 为语言轨，轨名与阶段号分开存储。同一字幕轨禁止重叠，转场必须登记两侧可用素材和重叠长度。主轨总帧为源段长度之和减已登记重叠。按有效发声点生成字幕，精确到毫秒，避免舍入后负时长。先 trim 与重置时间戳，再拼接、混音、规范响度、编码。校验实际总帧、音画尾差及字幕末点。默认尾差不超过一帧，编码器填充单独解释。

## 交付与测试

状态从原声到已审音轨、锁定剪辑、候选母版和批准导出。替换录音使字幕和混音失效，驱动模式额外使对应嘴形片段失效，镜长变化再重排后续入点。测试变长、分数帧率、双人错嘴、缺音乐授权、长片累计误差与中断导出。先实现纯时间计算，再接模拟语音和实际媒体。输出版本化时间线、适配器、回归夹具与四项验收证据。旧三镜用独立导入器转换，原文件只读。失败保留临时件，恢复上次选中序列，禁止就地覆盖。
