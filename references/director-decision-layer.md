# Director Decision Layer

Use this reference before writing blocking, camera moves, or action details. Its job is to turn story intention into an audience-information plan. It is not a second verbose prompt.

## Five-Question Card

Write one short answer for each item:

```text
【导演决策卡】
戏剧转折：开场的关系/判断/目标 -> 段尾的关系/判断/目标。
观众知情节奏：0-X 秒知道什么；X-Y 秒仍不知道什么；Y 秒因何重新理解。
优先反应：谁的哪一个反应比动作本身更重要；为什么必须看见。
镜头信息功能：主要是揭示 / 隐藏 / 误导 / 压迫 / 对照 / 释放；次要功能可选一个。
段尾接口：留下的新关系、选择、后果或问题；下一段从什么状态接。
```

If the dramatic turn cannot be written as a before-and-after change, the node probably lacks a story job. Merge it with an adjacent node or return to the script.

## Reveal Ledger

Plan audience knowledge instead of merely listing events:

| Point | Decide |
|---|---|
| Opening | What does the audience immediately see and therefore believe? |
| Withheld information | What true information remains outside the frame, obscured, unheard, or unexplained? |
| Reveal point | Which action, sound, object, reaction, or camera change releases it? |
| Reinterpretation | Which earlier image or line acquires a new meaning? |
| Tail | What does the audience now want answered or see happen next? |

Do not mislead by showing false facts. Mislead with incomplete but truthful context, framing, timing, eyeline, offscreen sound, or a plausible interpretation.

## Reaction Priority

Ask which image carries the consequence:

- Show the action when physical causality, skill, danger, or a prop state must be understood.
- Show the reaction when the action is already legible but its emotional or relational cost is the point.
- Use offscreen action plus reaction when omission increases tension and does not hide essential continuity.
- Hold the reaction long enough to register; do not cut away the instant it begins.

A reaction is not generic surprise. Define the visible change: the reply stops, the hand fails to complete an action, the eyeline moves to a new target, posture closes, distance changes, or a character chooses not to respond.

## Camera Information Functions

Choose one primary function per node:

- **Reveal**: widen, reframe, change depth, expose a prop, reveal an offscreen speaker, or connect two previously separate facts.
- **Hide**: crop, block, keep an event offscreen, delay the reverse angle, or let sound arrive before its source.
- **Mislead**: present truthful but incomplete context, then add the missing spatial or causal fact.
- **Pressure**: reduce breathing room, hold longer than comfortable, compress foreground/background, deny a reaction, or let a threat enter frame without relief.
- **Contrast**: cut or reframe between incompatible states, status levels, tones, scales, or expectations.
- **Release**: widen, restore space, complete an interrupted action, resolve sound tension, or let the body settle.

Do not select a technique first and invent a reason later. A dolly zoom, orbit, crash zoom, handheld move, or static hold is valid only when it performs the chosen information function.

## Information Budget

Treat duration as a limited information channel:

| Duration | Default dramatic load | Beat budget | Internal-shot budget |
|---|---|---:|---:|
| 4-8 s | One visible event or one reaction | 1-2 | 1-2 |
| 9-12 s | One cause-effect chain | 2-3 | up to 3 |
| 13-15 s | One dramatic turn | 3-5 | up to 3 |

A fourth internal shot is acceptable only for deliberate montage, match-action contrast, or music-beat structure with sparse or no dialogue. Split instead of forcing two dramatic turns into one generation.

Within each timed beat, retain only the decisive anchor:

- the action that changes information
- the reaction that changes meaning
- the prop state that continuity depends on
- the spatial move that changes power or access
- the sound that reveals an unseen cause
- the tail state required by the next edit

## Action Granularity

Write ordinary movement briefly:

```text
He crosses from the doorway to the table and stops opposite her.
```

Write high-risk interaction in executable cause-effect form:

```text
She extends the folder with her right hand; he does not take it. Her arm remains suspended between them, and the camera holds on his lack of response.
```

For explosive motion, preserve only:

1. starting direction and speed
2. decisive contact or near-contact
3. physical result
4. continuity state at the end

Do not turn action into choreography-by-anatomy unless identity, safety, or a difficult contact depends on it.

## Compilation Rule

The card is the planning layer. Compile it into the generation prompt:

- dramatic turn -> `【本段戏剧目标】`
- reveal ledger -> opening composition and timed camera/action beats
- priority reaction -> shot duration, framing, and cut placement
- camera function -> literal framing, movement, occlusion, or hold
- tail interface -> exact final body, prop, eyeline, sound, and motion state

Do not paste abstract statements such as "create pressure" or "use montage for cinematic feeling" without translating them into visible and audible instructions.

## Rejection Gate

Revise or split the node when any answer is true:

- Two unrelated dramatic changes compete for the ending.
- The audience must learn more than one major new fact in the same instant.
- The important reaction has no screen time.
- The camera move is decorative and changes no information.
- The timed beats describe micro-actions but omit the cause, reveal, or result.
- The tail frame closes the event without leaving a usable consequence or next-state interface.
