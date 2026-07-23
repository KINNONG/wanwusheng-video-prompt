---
name: wanwusheng-video-prompt
description: Create and revise director-led, high-control AI video prompts using the Wanwusheng director-contract method. Use for Seedance 2.0, NeoWOW, Kling, Runway, Hailuo, Pika, or other video models when a task needs dramatic-turn and reveal decisions, multimodal reference routing, first/tail-frame continuity, camera and performance timelines, sound design, prompt diagnosis, video extension/editing, or script-to-video-node compilation for short drama, film, ads, MV, and narrative video.
---

# Wanwusheng Video Prompt

## Overview

Use this skill to turn a script beat, rough idea, or failed generated clip into a "video node director contract": first decide what the audience should understand and feel, then compile that decision into style, assets, space, camera, performance, sound, tail frame, iron laws, and NOT rules. Keep the method general; do not assume the project is 面试鸭, 老鱼, or any fixed IP unless the user's files say so.

The core lesson is: "pure prompt" does not mean short vague text. It means moving storyboard information into explicit production language.

## Workflow

1. Read the real script, prompt document, asset list, and user feedback if provided. Do not rely on memory when current files are available.
2. Classify the operation: new generation, storyboard performance, reference reproduction, video extension, bridge generation, targeted edit, character replacement, or music-beat generation. For Seedance 2.0, read `references/seedance-2-official-routing.md`.
3. Build the five-question Director Decision Card before writing blocking or micro-actions. Read `references/director-decision-layer.md`.
4. Reduce the node to one dramatic function and one visible cause-effect chain. If it contains two turns, a major scene change, or incompatible audience-information jobs, split it.
5. Decide whether the node should be one continuous shot, an internal multi-shot prompt, or more than one generation.
6. Build an asset manifest. Assign one primary reference to each control dimension and state what to inherit and reject; do not paste a reference without explaining its job.
7. Apply the information budget. Keep only decisive action anchors; describe high-risk contact in detail and ordinary movement briefly.
8. Build the prompt in the director-contract structure below.
9. Separate generation instructions from editing instructions. Do not put app-only labels, local filenames, "SD06", "上一段", or "剪辑时..." inside copyable generation prompts unless the model will see those as literal visual constraints.
10. For Seedance 2.0, run `scripts/validate_seedance_node.py` before finalizing when duration, dialogue, beats, shots, or reference counts are known. Fix errors rather than hiding them.
11. If revising after a failed generation, diagnose the failure first, then rewrite the smallest prompt section that controls the failure.

## Director Decision Layer

Before compiling space and action, answer internally:

1. What changes in the drama from the opening state to the ending state?
2. What does the audience know at the start, at the reveal point, and at the end?
3. Whose reaction changes the meaning of the action and therefore deserves priority?
4. Is the camera's primary information job to reveal, hide, mislead, pressure, contrast, or release?
5. What new relationship, choice, consequence, or unanswered question remains at the tail frame?

Every shot, cut, sound cue, and action anchor must trace to one of these decisions. If the user asks for prompt-only output, perform the card internally. Otherwise place a compact card before the copyable prompt, not inside it.

## Director Contract Structure

Use this order unless the user's target tool requires another order. The Director Decision Card happens before this structure and is compiled into visible instructions; do not paste abstract analysis into the model prompt by default.

1. `[STYLE LOCK]`: format, duration, aspect ratio, realism level, lens, lighting, texture, and global negatives.
2. `【参考素材锚定】`: role, scene, prop, color, voice, motion, first-frame, and tail-frame anchors.
3. `【本段戏剧目标】`: one sentence defining the story job.
4. `【开场状态 / 首帧策略】`: literal opening composition, and whether a first frame is required or intentionally avoided.
5. `【场景物理设置】`: spatial layout, who is in frame, who is offscreen, direction, distance, speed, object placement.
6. `【镜头策略】`: one-take, fixed camera, limited pan, handheld, or numbered internal shots.
7. `【镜头时间轴】`: timed beats with enough duration for emotion and action to breathe.
8. `【表演 / 动作因果】`: posture, weight, eyeline, hesitation, physical cause and effect.
9. `【对白 / 口型 / 音色】`: exact lines only when needed; allocate visible mouth time.
10. `【画内声音 / 同期声】`: diegetic sound, silence, object sound, offscreen voice, and whether BGM is forbidden.
11. `【尾帧】`: final composition, posture, direction, and next-edit interface.
12. `【关键约束】` and `【绝对禁止 NOT】`: model-prone failure points as iron laws.

For copyable templates and variants, read `references/director-contract-template.md`.
For bad-generation troubleshooting, read `references/node-diagnosis.md`.

## Shot Design Rules

Use one continuous shot for simple dialogue, fixed-position comedy, observational scenes, or scenes where lip-sync and spatial relation are more important than spectacle.

Use internal multi-shot prompts for transformations, montages, action beats, hook endings, and scenes where the visual grammar itself carries the emotion.

Split into separate generations when one node tries to handle multiple dramatic functions, a major scene change, a time jump, a new emotion phase, too many characters, or action plus dialogue overload.

Avoid one-second hard-cut overload in emotional scenes. Give the actor time to absorb, breathe, hesitate, suppress, then act. Use hard cuts only when contrast, rhythm, or match action is the point.

A fixed camera is a deliberate choice, not an empty field. Do not invent camera movement merely to make a shot sound cinematic. Every cut or move must change information, pressure, identification, rhythm, or spatial understanding.

Do not mechanically cover dialogue with master shot, over-shoulder, reverse, and close-up. Show the reaction instead of the action when the reaction carries the consequence; hold or withhold the reverse angle when absence creates pressure.

## Information Budget And Hard Gates

- A 4-8 second node carries one visual event, usually 1-2 beats and no more than 2 internal shots.
- A 9-12 second node carries one cause-effect chain, usually 2-3 beats and no more than 3 internal shots.
- A 13-15 second node carries one dramatic turn, usually 3-5 beats and no more than 3 internal shots. A fourth shot is reserved for deliberate montage with sparse or no dialogue.
- Estimate normal Mandarin at about 3.5 effective Chinese characters per second, then reserve pauses and reaction time. Do not spend the full duration on words.
- For explosive motion, preserve speed, direction, contact or near-contact, and result. Do not enumerate every joint, finger, or weight shift.
- Detail high-risk interaction: object handoff, collision, fall, multi-person crossing, identity swap, prop continuity, or exact lip-sync. Compress routine walking, turning, sitting, and background business.
- Give each control dimension one primary reference. Resolve conflicting face, motion, camera, scene, and audio references before writing the prompt.
- Never claim a node is executable when dialogue, action, shot count, duration, or official input limits fail validation.

## Anchor Rules

For each reference asset, state its job:

- Character anchor: inherit face, age, body type, wardrobe, prop, fatigue, social identity.
- Scene anchor: inherit layout, light direction, material, background objects, crowd density.
- Motion anchor: inherit rhythm and action path only; explicitly do not inherit identity, wardrobe, background, music, subtitles, or final pose unless desired.
- Color card anchor: inherit palette, shadow, highlight behavior, skin texture, material finish.
- Audio anchor: inherit voice quality, tone, speed, room placement, or object sound only.
- First-frame anchor: use only when opening composition or identity continuity is more important than image-quality risk.
- Tail-frame anchor: use when the next cut must connect. If no generated next frame exists, define a text tail-frame contract instead of referencing an unknown image.

## Quality And Continuity Rules

Prefer text/asset anchoring over low-quality screenshots when image quality matters. A poor first frame can drag the whole clip toward oily, low-detail texture.

Write opening and tail states literally. Do not tell the video model "connect to SD06" or "use previous tail frame" unless the actual image/video is attached and named in the platform.

Distinguish "no BGM, no subtitle, no post-production effects" from "no sound." If key sound matters, write it as picture-internal synchronous sound.

Do not impose a universal no-BGM rule. If the project finishes music in post, keep BGM out of the generation prompt. If the user explicitly uses Seedance 2.0 audio or music reference, map that material and its beat function precisely.

When a scene must not look intentional, write causal constraints: the character does not stop, does not aim, does not restart movement, does not see the object clearly, realizes too late, and the collision happens because vision or timing fails.

## Output Style

When delivering a prompt to the user, provide:

1. A compact Director Decision Card when useful; omit it only for prompt-only requests.
2. For Seedance 2.0, a short parameter/material card stating mode, duration, attachment jobs, and any validation warning.
3. The copyable prompt body without project-internal labels that the generation model cannot understand.
4. Optional editing notes outside the prompt when the user needs cut timing, captions, or release structure.

Keep the prompt specific, physical, and filmable. Replace vague words like "高级", "震撼", "电影感", or "情绪拉满" with visible actions, light, camera distance, duration, sound, and actor behavior.
