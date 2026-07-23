# Director Contract Template

Use this reference when writing or rewriting copyable video-generation prompts. Complete `director-decision-layer.md` first. The decision card sits outside the copyable prompt unless the user requests a full breakdown.

## Pre-Prompt Decision Card

```text
【导演决策卡】
戏剧转折：[opening state] -> [ending state]
观众知情节奏：[what is known / withheld / revealed and when]
优先反应：[whose reaction carries the consequence]
镜头信息功能：[reveal / hide / mislead / pressure / contrast / release]
段尾接口：[new relation, choice, consequence, or question]
```

## Full Template

```text
[STYLE LOCK]
[aspect ratio] [format] [duration], [genre / realism level]. Shot on [lens / camera language] + [lighting] + [texture/material lock]. [main location]. [global style]. Do not generate [major forbidden styles].

【参考素材锚定】
@[角色A] 作为角色A锚定：继承[face/body/age/wardrobe/prop/status]；不要继承[unwanted part].
@[场景A] 作为场景锚定：继承[layout/light/material/background]; 不要变成[wrong genre].
@[动作参考] 只作为动作节奏锚定：参考[action path/rhythm/weight shift]；不要复制人物、服装、背景、音乐、字幕、首帧或尾帧。
@[色卡] 作为色彩和材质锚定：[palette/highlight/shadow/skin/material].
@[音色] 作为声音锚定：[voice/tone/speed/emotion/room position].

【本段戏剧目标】
[One sentence: what this clip must do in the story.]

【开场状态 / 首帧策略】
[Literal first frame or opening state. Say whether no first-frame image is used, and why.]

【场景物理设置】
[Who is where, who is offscreen, distance, direction, object placement, light boundary, background activity.]

【镜头策略】
[Single continuous shot / fixed medium-wide / internal shots 1-3 / hard cut rules. State what transitions are allowed.]

【镜头时间轴】
0-[x] 秒：[beat with physical action and camera behavior].
[x]-[y] 秒：[beat].
[y]-[end] 秒：[beat and tail preparation].

【表演 / 动作因果】
[Posture, breathing, hesitation, eyeline, hand position, weight shift, emotional restraint, physical cause and effect.]

【对白 / 口型 / 音色】
[Exact dialogue only when needed. State visible mouth, tone, speed. Or state no dialogue.]

【画内声音 / 同期声】
[Diegetic sound only: object sounds, room tone, footsteps, breath, phone vibration, metal hit. State no BGM if needed.]

【尾帧】
[Final composition, body position, prop position, eyeline, motion direction, next-edit interface.]

【关键约束】
身份铁律：[identity constraints].
空间铁律：[spatial relation constraints].
动作因果铁律：[what causes what; what must not look intentional].
镜头铁律：[camera and transition constraints].
色彩/材质铁律：[palette, skin, light, texture].
后期铁律：[subtitles, filters, BGM, logos, UI].

【绝对禁止 NOT】
NOT [wrong identity], NOT [wrong genre], NOT [wrong camera behavior], NOT [wrong transition], NOT [wrong asset inheritance], NOT [unwanted text/logo/audio].
```

## Fixed-Camera Dialogue Variant

Use for simple dialogue, one location, two or three characters, and lip-sync priority.

```text
【镜头策略】
本段采用 single continuous shot，固定机位中景或中宽景，不做访谈式对切。人物空间关系从开场到尾帧不变，只允许轻微呼吸晃动或很小幅度 pan。台词口型优先，不要为了移动镜头压缩台词。

【镜头时间轴】
0-2 秒：[establish action; no exposition if unnecessary].
2-6 秒：[speaker A line; mouth visible].
6-10 秒：[reaction and speaker B line; mouth visible].
10-15 秒：[silence or final line; tail frame lock].
```

## Montage / Action Variant

Use when contrast, transformation, or pressure must be visible through several beats. A 15-second node defaults to no more than 3 internal shots. Use a fourth only for a deliberate sparse-dialogue montage.

```text
【镜头策略】
本段由 [2-3, or justified 4] 个内部镜头组成，全部是 HARD CUT。每个硬切必须改变信息、压力、关系、节奏或空间理解：[match action / reveal / contrast / pressure escalation]. 不要丝滑变形、魔法变装或无理由跳切。

【镜头时间轴】
0-2 秒：镜头1，[composition + action + sound].
2-6 秒：镜头2，HARD CUT 到 [new situation]，保持 [match position / body direction / prop line]。
6-12 秒：镜头3，[main action long enough to read].
12-15 秒：镜头4，[tail frame preparation].
```

If the node contains substantial dialogue, remove the fourth shot and give the speaking face and decisive reaction enough time.

## Continuity Patch Variant

Use when adding a short bridge between two existing clips. Do not use internal names in the copyable prompt.

```text
【开场状态】
开场不是首帧图片，而是文字锁定：人物位于[location]，[body position]，[prop]在[place]，动作刚刚完成[previous visible state]。

【本段戏剧目标】
用 [duration] 秒补足从 [state A] 到 [state B] 的自然动作，不新增剧情解释。

【镜头时间轴】
0-1 秒：[recover from previous state].
1-4 秒：[single continuous transition action].
4-5 秒：[arrive at next usable opening pose].

【尾帧】
最后一帧停在：[next clip opening state]. 不出现任何上一段/下一段/SD编号文字。
```

## Prompt Versus Editing Notes

Put these inside the generation prompt:

- what the camera sees
- what the actor does
- what sound exists inside the scene
- what references to inherit or reject
- final frame composition

Keep these outside the generation prompt:

- local file names
- node names like SD06 or SD07
- social caption copy
- final剪辑 order
- platform upload strategy
- "use previous generated video" when the model cannot see that video

## Information-Budget Reminder

- Keep one dramatic turn and one cause-effect chain per generated node.
- Write only decisive action anchors. Detail handoffs, collisions, crossings, prop continuity, and exact lip-sync; compress routine walking and micro-gestures.
- Show a reaction instead of fully covering an action when the reaction changes its meaning.
- A fixed hold is valid. Do not add camera movement just to fill a prompt field.
