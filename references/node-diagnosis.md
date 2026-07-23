# Node Diagnosis

Use this reference when the user says a generated video is wrong, ugly, disconnected, too rushed, too oily, or has bad blocking.

## Symptom Table

| Symptom | Likely Cause | Prompt Fix |
|---|---|---|
| Precise but dramatically flat | Blocking was compiled before deciding the turn and audience-information change | Rebuild the Director Decision Card; keep only shots and actions that reveal, hide, pressure, contrast, or deliver the decisive reaction |
| Too many hard cuts | Timeline is written like an edit list with one-second events | Merge beats into 2-4 longer actions; say single continuous shot or only specific HARD CUT points |
| Action looks like broadcast exercise | Prompt enumerates every limb and weight shift, burying speed and consequence | Retain starting direction, speed, contact or near-contact, result, and final continuity state; remove ordinary micro-actions |
| No emotional buildup | Action starts too fast and the prompt skips physical hesitation | Add hold time, breath, swallow, hand pause, eyeline shift, delayed action, and longer shot duration |
| Character stands in the wrong relationship | Spatial setup is implied, not locked | Write foreground/midground/background, light boundary, distance, direction, who speaks to whom, and who must not face whom |
| Person talks to the wrong character | Dialogue target is ambiguous | State "A speaks to B, not to C"; C is off to the side, overhearing, not addressed |
| Clip fails to connect | Prompt references an internal node name instead of visible state | Replace "connect to SDxx" with literal opening pose, prop position, location, and emotion |
| Low-detail or oily image | Low-quality first frame or weak material lock | Avoid first-frame image unless essential; add dry matte skin, real textile/plastic/concrete, practical light, sharp focus area |
| Motion reference copies identity | Reference role is not limited | Say "motion rhythm only; do not copy person, face, clothing, background, music, subtitles, first frame, tail frame" |
| Missing important sound | "No sound" or "no post effect" was over-broad | Write "no BGM/no subtitle/no exaggerated SFX; keep diegetic synchronous sounds such as..." |
| Accident looks intentional | Character sees target clearly or stops before impact | Add no stop, no aim, no restart, blurred POV, late realization, low-speed unavoidable contact |
| Tail frame unusable | Ending is emotional but not framed for next edit | Add exact final body pose, prop location, camera angle, eyeline, and motion direction |
| Dialogue lip-sync fails | Too much dialogue in too little time | Reduce lines, allocate seconds, make mouth visible, avoid camera movement during line |
| Scene becomes genre-wrong | Style lock uses broad adjectives only | Add real location details, ordinary materials, practical light, and NOT list for wrong genre |

## Repair Process

1. Name the visible failure in one sentence.
2. Check whether the Director Decision Card identifies the turn, reveal point, priority reaction, camera information function, and tail consequence.
3. Identify the prompt section that controls it: anchor, spatial setup, camera strategy, timeline, sound, tail frame, or NOT list.
4. Rewrite only that section when possible.
5. Remove phrases the model cannot see or use, such as file paths, node labels, or "the previous clip."
6. If the problem is structural, split the node or change the duration before adding more wording.

## Timing Heuristics

For 5-second bridge shots:

- 0-1 秒: recover from previous pose or register the situation
- 1-4 秒: one clean physical transition
- 4-5 秒: settle into the next usable opening pose

For 10-12 second emotional action:

- 0-3 秒: continuation and emotional pressure
- 3-7 秒: sustained action without hard cuts
- 7-10 秒: impairment, hesitation, or realization
- 10-12 秒: consequence and tail-frame lock

For 15-second narrative nodes:

- Use 3-5 beats maximum.
- Reserve at least 2 seconds for a meaningful reaction if emotion matters.
- Reserve the final 1-2 seconds for a clean tail frame when continuity matters.
