# Seedance 2.0 Official Routing

Use this reference for Seedance 2.0 tasks. It summarizes the official guide and launch material available in February 2026. Platform limits can change; verify the current UI when a later version is visible.

Official sources:

- https://bytedance.larkoffice.com/wiki/A5RHwWhoBiOnjukIIw6cu5ybnXQ
- https://seed.bytedance.com/zh/seedance2_0
- https://seed.bytedance.com/blog/seedance-2-0-official-launch

## Current Input And Duration Limits

- Image input: no more than 9 images.
- Video input: no more than 3 videos, with combined duration no more than 15 seconds.
- Audio input: no more than 3 audio files, with combined duration no more than 15 seconds.
- Mixed attachments: no more than 12 files in total.
- Generation duration: integer 4-15 seconds.
- Use visible `@素材名` references to state the job of each image, video, or audio file.

## Entry Selection

- Use **首尾帧** when the task uses only a first-frame image, or a first/tail-frame pair, plus text.
- Use **全能参考** when combining images, video, audio, or several multimodal references.
- Do not describe multimodal references in text and then choose an entry that cannot access them.

## Operation Classification

Classify the task before writing the prompt:

| Operation | Required instruction |
|---|---|
| New generation | State desired output and map every reference job. |
| Storyboard performance | State which image controls shot order, framing, copy, character, or scene. |
| Motion/camera reproduction | State exactly which action path, expression rhythm, camera move, transition, or effect to inherit and what not to inherit. |
| Video extension | State forward/backward extension and select generation duration equal to the newly added duration. |
| Bridge between videos | State the inserted event and separate the ending state of video A from the opening state of video B. |
| Targeted edit | State the edit object, time range, changed variable, preserved variables, and forbidden spillover. |
| Character replacement | Lock motion, camera, timing, and scene while replacing only the named identity dimensions. |
| Music beat | Map beat points to cuts, action impacts, transitions, and tail beat. |

## Material Manifest

Create this table internally before the copyable prompt:

| Material | Modality | Role | Inherit | Reject | Priority | Edit object? |
|---|---|---|---|---|---:|---|
| `@图片1` | image | character / scene / first frame / storyboard | exact dimensions | unwanted dimensions | 1 | yes/no |

Use one primary reference per control dimension:

- identity and body
- wardrobe or styling when the project allows it
- scene layout and light
- prop form
- action path and rhythm
- camera language
- transition/effect
- voice, room tone, or music rhythm
- first frame
- tail frame

When references conflict, choose the primary one and explicitly reject the competing dimensions from secondary materials.

## Reference Versus Edit

Always state whether an uploaded item is:

- a **reference object**, whose selected attributes should be inherited, or
- an **edit object**, whose existing content should be changed.

For targeted editing, write a preservation contract:

```text
修改区：time range and named variable.
保留区：identity, composition, camera, light, timing, sound, and other variables that must remain.
禁止波及区：elements outside the selected range or object.
```

Change one main variable at a time when precision matters.

## Audio Routing

- Seedance 2.0 can generate dialogue, environmental sound, effects, and music; it can also reference sound from an uploaded video when no separate audio file is provided.
- If lip-sync is critical, keep the speaking face readable and reduce simultaneous camera/action complexity.
- If the project will replace dialogue or BGM in post, generate clean picture and only retain useful diegetic sound.
- Do not write "no sound" when the real requirement is only no BGM, no subtitle, or no exaggerated effect.

## Known Risk Reduction

The official material still acknowledges imperfect multi-subject consistency, important-text rendering, complex targeted editing, fine-detail stability, audio fidelity, and multi-person lip-sync. Reduce risk deliberately:

- split multi-person dialogue when identity or lip-sync is critical
- create important UI, signs, and subtitles in post
- keep targeted edits to one main changed variable
- use fewer simultaneous actions and references
- provide a post-replacement plan for critical dialogue
- prefer a literal opening/tail state over an internal clip name

## Final Preflight

Before delivery, verify:

1. correct entry: 首尾帧 or 全能参考
2. duration is an integer from 4 to 15 seconds
3. image, video, audio, and total attachment counts are within limits
4. each `@素材` has one explicit job
5. reference and edit objects are not confused
6. dialogue, beats, shots, and reaction time fit the duration
7. the final state can connect to the next edit

Run `../scripts/validate_seedance_node.py` for deterministic budget checks.
