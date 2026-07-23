#!/usr/bin/env python3
"""Validate a Seedance 2.0 node's duration, dialogue, shot, and asset budgets."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import asdict, dataclass


CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
LATIN_OR_NUMBER_RE = re.compile(r"[A-Za-z]+(?:[-'][A-Za-z]+)*|\d+(?:\.\d+)?%?")
SPEAKER_PREFIX_RE = re.compile(r"^\s*[^：:\n]{1,12}[：:]\s*")


@dataclass
class Finding:
    level: str
    code: str
    message: str


def effective_units(text: str) -> tuple[float, bool]:
    text = SPEAKER_PREFIX_RE.sub("", text.strip())
    cjk_units = len(CJK_RE.findall(text))
    tokens = LATIN_OR_NUMBER_RE.findall(text)
    token_units = sum(max(1.0, len(token) / 2.0) for token in tokens)
    return cjk_units + token_units, bool(tokens)


def add(findings: list[Finding], level: str, code: str, message: str) -> None:
    findings.append(Finding(level, code, message))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", type=int, required=True, help="Generated duration in seconds.")
    parser.add_argument(
        "--dialogue",
        action="append",
        default=[],
        help="A spoken line. Repeat for multiple lines or speakers.",
    )
    parser.add_argument("--speech-rate", type=float, default=3.5, help="Effective Chinese characters per second.")
    parser.add_argument("--pause-seconds", type=float, default=0.0, help="Additional planned pause time.")
    parser.add_argument("--reaction-reserve", type=float, default=2.0, help="Seconds reserved for a decisive reaction.")
    parser.add_argument("--beats", type=int, help="Number of timed visual/action beats.")
    parser.add_argument("--shots", type=int, help="Number of internal shots.")
    parser.add_argument("--montage", action="store_true", help="Allow a justified fourth shot in a sparse-dialogue montage.")
    parser.add_argument("--images", type=int, default=0)
    parser.add_argument("--videos", type=int, default=0)
    parser.add_argument("--video-seconds", type=float, default=0.0)
    parser.add_argument("--audios", type=int, default=0)
    parser.add_argument("--audio-seconds", type=float, default=0.0)
    parser.add_argument("--other-files", type=int, default=0)
    parser.add_argument("--mode", choices=("first-last", "all-reference"), default="all-reference")
    parser.add_argument("--format", choices=("human", "json"), default="human")
    return parser.parse_args()


def validate(args: argparse.Namespace) -> tuple[list[Finding], dict[str, float | int | str]]:
    findings: list[Finding] = []

    if not 4 <= args.duration <= 15:
        add(findings, "ERROR", "duration", "Generation duration must be an integer from 4 to 15 seconds.")

    if args.speech_rate <= 0:
        add(findings, "ERROR", "speech-rate", "Speech rate must be greater than zero.")
        speech_rate = 3.5
    else:
        speech_rate = args.speech_rate

    if args.pause_seconds < 0 or args.reaction_reserve < 0:
        add(findings, "ERROR", "negative-reserve", "Pause and reaction reserves cannot be negative.")

    unit_total = 0.0
    has_non_cjk = False
    for line in args.dialogue:
        units, has_tokens = effective_units(line)
        unit_total += units
        has_non_cjk = has_non_cjk or has_tokens

    speaker_change_pause = max(0, len(args.dialogue) - 1) * 0.35
    spoken_seconds = math.ceil(unit_total / speech_rate + speaker_change_pause + max(0.0, args.pause_seconds)) if unit_total else 0
    usable_after_speech = args.duration - spoken_seconds

    if spoken_seconds > args.duration:
        add(
            findings,
            "ERROR",
            "dialogue-overflow",
            f"Estimated speech needs {spoken_seconds}s before action/reaction, exceeding the {args.duration}s node.",
        )
    elif spoken_seconds + args.reaction_reserve > args.duration:
        add(
            findings,
            "ERROR",
            "reaction-overflow",
            f"Speech plus the {args.reaction_reserve:g}s reaction reserve needs {spoken_seconds + args.reaction_reserve:g}s.",
        )
    elif unit_total:
        add(
            findings,
            "PASS",
            "dialogue-budget",
            f"Estimated speech is {spoken_seconds}s, leaving {usable_after_speech}s for action, reaction, and tail state.",
        )

    if has_non_cjk:
        add(
            findings,
            "WARN",
            "read-aloud",
            "Dialogue contains English or numbers; confirm timing with an actual read-aloud.",
        )

    if args.duration <= 8:
        max_beats, max_shots = 2, 2
    elif args.duration <= 12:
        max_beats, max_shots = 3, 3
    else:
        max_beats, max_shots = 5, 4 if args.montage else 3

    if args.beats is not None:
        if args.beats < 1:
            add(findings, "ERROR", "beats", "A node must contain at least one decisive beat.")
        elif args.beats > max_beats:
            add(findings, "ERROR", "beat-overflow", f"{args.duration}s allows at most {max_beats} beats by default; got {args.beats}.")
        else:
            add(findings, "PASS", "beat-budget", f"Beat count {args.beats}/{max_beats} is within budget.")

    if args.shots is not None:
        if args.shots < 1:
            add(findings, "ERROR", "shots", "A node must contain at least one shot.")
        elif args.shots > max_shots:
            add(findings, "ERROR", "shot-overflow", f"{args.duration}s allows at most {max_shots} internal shots for this mode; got {args.shots}.")
        else:
            add(findings, "PASS", "shot-budget", f"Shot count {args.shots}/{max_shots} is within budget.")

    if args.montage and unit_total > 20:
        add(findings, "WARN", "montage-dialogue", "A four-shot montage is safest with sparse or no dialogue; this node exceeds 20 effective units.")

    counts = (args.images, args.videos, args.audios, args.other_files)
    if any(value < 0 for value in counts) or args.video_seconds < 0 or args.audio_seconds < 0:
        add(findings, "ERROR", "negative-assets", "Asset counts and durations cannot be negative.")

    if args.images > 9:
        add(findings, "ERROR", "image-limit", f"Image limit is 9; got {args.images}.")
    if args.videos > 3 or args.video_seconds > 15:
        add(findings, "ERROR", "video-limit", f"Video limit is 3 files and 15s combined; got {args.videos} files and {args.video_seconds:g}s.")
    if args.audios > 3 or args.audio_seconds > 15:
        add(findings, "ERROR", "audio-limit", f"Audio limit is 3 files and 15s combined; got {args.audios} files and {args.audio_seconds:g}s.")

    total_files = sum(counts)
    if total_files > 12:
        add(findings, "ERROR", "attachment-limit", f"Mixed attachment limit is 12; got {total_files}.")

    if args.mode == "first-last":
        if args.videos or args.audios or args.other_files:
            add(findings, "ERROR", "entry-mode", "Multimodal video/audio inputs require all-reference mode.")
        if args.images > 2:
            add(findings, "ERROR", "frame-count", "First/last-frame mode should use no more than a first/tail image pair.")

    if not any(f.level == "ERROR" for f in findings):
        add(findings, "PASS", "official-limits", f"Mode and attachment counts pass the configured Seedance 2.0 limits ({total_files}/12 files).")

    summary: dict[str, float | int | str] = {
        "duration_seconds": args.duration,
        "effective_dialogue_units": round(unit_total, 2),
        "estimated_spoken_seconds": spoken_seconds,
        "seconds_after_speech": usable_after_speech,
        "reaction_reserve_seconds": args.reaction_reserve,
        "beats": args.beats if args.beats is not None else "not-provided",
        "shots": args.shots if args.shots is not None else "not-provided",
        "total_attachments": total_files,
        "mode": args.mode,
    }
    return findings, summary


def main() -> int:
    args = parse_args()
    findings, summary = validate(args)
    failed = any(f.level == "ERROR" for f in findings)

    if args.format == "json":
        print(json.dumps({"ok": not failed, "summary": summary, "findings": [asdict(f) for f in findings]}, ensure_ascii=False, indent=2))
    else:
        print("Seedance 2.0 node budget")
        for key, value in summary.items():
            print(f"  {key}: {value}")
        print("Findings")
        for finding in findings:
            print(f"  [{finding.level}] {finding.code}: {finding.message}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
