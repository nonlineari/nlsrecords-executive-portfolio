#!/usr/bin/env python3
"""AOA latency pipeline with the built-in masterclock.

Stages share one PTS origin (asetpts=PTS-STARTPTS). The probe plants a
known delay and measures it back. Align compensates adelay on the late
stream and writes a clock-normalized mix.

See AOA_MASTERCLOCK_ANALYSIS.md §1 and §5.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import wave
from array import array
from pathlib import Path

from masterclock import FFMPEG_ORIGIN, Masterclock

ROOT = Path(__file__).resolve().parent.parent
ANALYSIS = ROOT / "analysis"
RENDERS = ROOT / "renders"
SR = 48000
PROBE_HZ = 2000
MAX_LAG_MS = 250


def _run(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        check=True,
        capture_output=capture,
        text=capture,
    )


def write_clock_wav(path: Path, seconds: float = 4.0, period: float = 1.0) -> Path:
    """Impulse every `period` seconds — the audible masterclock."""
    path.parent.mkdir(parents=True, exist_ok=True)
    n = int(seconds * SR)
    click = int(0.01 * SR)
    period_n = int(period * SR)
    buf = array("h", [0] * n)
    for start in range(0, n, period_n):
        for i in range(click):
            idx = start + i
            if idx >= n:
                break
            buf[idx] = int(32767 * math.sin(2 * math.pi * 1000 * (i / SR)))
    with wave.open(str(path), "w") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(SR)
        handle.writeframes(buf.tobytes())
    return path


def delay_copy(src: Path, dest: Path, delay_ms: float) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    _run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(src),
            "-af",
            f"{FFMPEG_ORIGIN},{Masterclock(SR).adelay_ms(delay_ms)}",
            "-c:a",
            "pcm_s16le",
            str(dest),
        ]
    )
    return dest


def _mono_f32(path: Path, seconds: float = 4.0, rate: int = PROBE_HZ) -> array:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(path),
            "-t",
            str(seconds),
            "-ac",
            "1",
            "-ar",
            str(rate),
            "-f",
            "f32le",
            "-",
        ],
        check=True,
        capture_output=True,
    )
    samples = array("f")
    samples.frombytes(proc.stdout)
    return samples


def lag_ms(reference: Path, delayed: Path, seconds: float = 4.0) -> dict:
    """Envelope cross-correlation lag of delayed vs reference, in ms."""
    a = _mono_f32(reference, seconds)
    b = _mono_f32(delayed, seconds)
    n = min(len(a), len(b))
    a = a[:n]
    b = b[:n]
    max_lag = int(MAX_LAG_MS / 1000 * PROBE_HZ)
    best_lag = 0
    best = float("-inf")
    for lag in range(-max_lag, max_lag + 1):
        score = 0.0
        if lag >= 0:
            i = 0
            while i < n - lag:
                score += a[i] * b[i + lag]
                i += 1
            count = n - lag
        else:
            i = 0
            while i < n + lag:
                score += a[i - lag] * b[i]
                i += 1
            count = n + lag
        if count:
            score /= count
        if score > best:
            best = score
            best_lag = lag
    measured = best_lag / PROBE_HZ * 1000.0
    return {
        "lag_ms": measured,
        "score": best,
        "probe_hz": PROBE_HZ,
        "max_lag_ms": MAX_LAG_MS,
        "ffmpeg_origin": FFMPEG_ORIGIN,
    }


def mix_aligned(early: Path, late: Path, dest: Path, late_lag_ms: float) -> Path:
    """If `late` starts late_lag_ms after `early`, adelay `early` so they meet."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    clock = Masterclock(SR)
    delay = clock.adelay_ms(max(late_lag_ms, 0.0))
    filt = (
        f"[0:a]{FFMPEG_ORIGIN},{delay}[a];"
        f"[1:a]{FFMPEG_ORIGIN}[b];"
        f"[a][b]amix=inputs=2:duration=longest:dropout_transition=0[out]"
    )
    _run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(early),
            "-i",
            str(late),
            "-filter_complex",
            filt,
            "-map",
            "[out]",
            "-c:a",
            "flac",
            str(dest),
        ]
    )
    return dest


def cmd_probe(args: argparse.Namespace) -> int:
    clock = Masterclock(SR)
    ANALYSIS.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    planted = args.delay_ms
    clock.mark("generate_clock")
    ref = write_clock_wav(ANALYSIS / "aoa_clock.wav", seconds=args.seconds)
    clock.mark("delay_copy")
    delayed = delay_copy(ref, ANALYSIS / "aoa_clock_delayed.wav", planted)
    clock.mark("measure")
    measured = lag_ms(ref, delayed, seconds=args.seconds)
    clock.mark("align")
    mix = mix_aligned(
        ref, delayed, RENDERS / "aoa_latency_aligned.flac", measured["lag_ms"]
    )
    clock.mark("done")
    err = abs(measured["lag_ms"] - planted)
    payload = {
        "planted_delay_ms": planted,
        "measured_lag_ms": round(measured["lag_ms"], 3),
        "abs_error_ms": round(err, 3),
        "aligned_mix": str(mix.relative_to(ROOT)),
        "masterclock": clock.report(),
        "pipeline_ms": {
            "generate_clock": round(clock.latency_ms("origin", "generate_clock"), 3),
            "delay_copy": round(clock.latency_ms("generate_clock", "delay_copy"), 3),
            "measure": round(clock.latency_ms("delay_copy", "measure"), 3),
            "align": round(clock.latency_ms("measure", "align"), 3),
            "total": round(clock.latency_ms("origin", "done"), 3),
        },
    }
    out = ANALYSIS / "aoa_latency_probe.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    if err > args.tolerance_ms:
        print(
            f"probe error {err:.2f} ms exceeds tolerance {args.tolerance_ms} ms",
            file=sys.stderr,
        )
        return 1
    return 0


def cmd_measure(args: argparse.Namespace) -> int:
    clock = Masterclock(SR)
    clock.mark("measure")
    result = lag_ms(Path(args.reference), Path(args.delayed), seconds=args.seconds)
    clock.mark("done")
    result["pipeline_ms"] = round(clock.latency_ms("measure", "done"), 3)
    result["masterclock"] = clock.report()
    print(json.dumps(result, indent=2))
    return 0


def cmd_align(args: argparse.Namespace) -> int:
    clock = Masterclock(SR)
    early = Path(args.early)
    late = Path(args.late)
    dest = Path(args.output)
    clock.mark("measure")
    measured = lag_ms(early, late, seconds=args.seconds)
    clock.mark("mix")
    mix_aligned(early, late, dest, measured["lag_ms"])
    clock.mark("done")
    print(
        json.dumps(
            {
                "lag_ms": round(measured["lag_ms"], 3),
                "output": str(dest),
                "masterclock": clock.report(),
            },
            indent=2,
        )
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="AOA latency pipeline with built-in masterclock (PTS-STARTPTS)"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    probe = sub.add_parser("probe", help="Plant a delay, measure it, write aligned mix")
    probe.add_argument("--delay-ms", type=float, default=23.0)
    probe.add_argument("--seconds", type=float, default=4.0)
    probe.add_argument("--tolerance-ms", type=float, default=3.0)
    meas = sub.add_parser("measure", help="Cross-correlation lag between two files")
    meas.add_argument("reference")
    meas.add_argument("delayed")
    meas.add_argument("--seconds", type=float, default=4.0)
    aln = sub.add_parser("align", help="Mix two files with adelay compensation")
    aln.add_argument("early")
    aln.add_argument("late")
    aln.add_argument("-o", "--output", default=str(RENDERS / "aoa_aligned.flac"))
    aln.add_argument("--seconds", type=float, default=4.0)
    args = parser.parse_args(argv)
    if args.cmd == "probe":
        return cmd_probe(args)
    if args.cmd == "measure":
        return cmd_measure(args)
    if args.cmd == "align":
        return cmd_align(args)
    return 2


if __name__ == "__main__":
    # allow `python3 aoa/latency_pipeline.py` from repo root or aoa/
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main())
