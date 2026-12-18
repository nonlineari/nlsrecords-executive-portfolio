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
import time
import wave
from array import array
from pathlib import Path

from masterclock import FFMPEG_ORIGIN, ICloudCycle, Masterclock

WIZARD_STATUS = Path.home() / ".local" / "share" / "TheWizard" / "download-status.json"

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


def _click(buf: array, start: int, hz: float, n: int) -> None:
    click = int(0.01 * SR)
    for i in range(click):
        idx = start + i
        if idx >= n:
            break
        buf[idx] = int(32767 * math.sin(2 * math.pi * hz * (i / SR)))


def write_clock_wav(
    path: Path,
    seconds: float = 4.0,
    cycle: ICloudCycle | None = None,
) -> Path:
    """Audible masterclock. Lightning click (2 kHz) at bar start, iCloud click (1 kHz)
    after lightning_s — timed to the USB/AFC then iCloud radio cycle."""
    path.parent.mkdir(parents=True, exist_ok=True)
    cycle = cycle or ICloudCycle()
    n = int(seconds * SR)
    buf = array("h", [0] * n)
    bar = int(cycle.bar_s(True) * SR)
    lightning = int(cycle.lightning_s * SR)
    t = 0
    while t < n:
        _click(buf, t, 2000.0, n)
        icloud_at = t + lightning
        if icloud_at < n:
            _click(buf, icloud_at, 1000.0, n)
        t += bar if bar > 0 else n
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


def _wizard_status() -> dict:
    if not WIZARD_STATUS.exists():
        return {}
    try:
        return json.loads(WIZARD_STATUS.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def wait_wizard_icloud(clock: Masterclock, timeout: float = 180.0) -> dict:
    """Hold until TheWizard is in the iCloud window (AFC down, lightning pull done)."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        status = _wizard_status()
        phase = status.get("phase")
        if phase == "icloud":
            clock.mark("icloud", "AFC down, Lightning pull done")
            return status
        if phase == "pull":
            clock.mark("lightning", "AFC up, USB pull")
        time.sleep(0.4)
    raise TimeoutError("timed out waiting for TheWizard iCloud window")


def cmd_probe(args: argparse.Namespace) -> int:
    cycle = ICloudCycle(
        lightning_s=args.lightning_s,
        pushback_s=args.pushback_s,
        fetch_s=args.fetch_s,
    )
    clock = Masterclock(SR, cycle=cycle)
    ANALYSIS.mkdir(parents=True, exist_ok=True)
    RENDERS.mkdir(parents=True, exist_ok=True)
    planted = args.delay_ms
    seconds = args.seconds
    if args.icloud_cycle:
        seconds = cycle.lightning_s + 2.0
        clock.mark("icloud_cycle", f"lightning {cycle.lightning_s}s + icloud click")
    if args.follow:
        try:
            wait_wizard_icloud(clock, timeout=args.follow_timeout)
        except TimeoutError as exc:
            print(str(exc), file=sys.stderr)
            return 1
    clock.mark("generate_clock")
    ref = write_clock_wav(ANALYSIS / "aoa_clock.wav", seconds=seconds, cycle=cycle)
    clock.mark("delay_copy")
    delayed = delay_copy(ref, ANALYSIS / "aoa_clock_delayed.wav", planted)
    clock.mark("measure")
    measured = lag_ms(ref, delayed, seconds=seconds)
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
        "icloud_cycle": {
            "lightning_s": cycle.lightning_s,
            "pushback_s": cycle.pushback_s,
            "fetch_s": cycle.fetch_s,
            "bar_s": cycle.bar_s(True),
            "seconds": seconds,
        },
        "wizard_phase": _wizard_status().get("phase"),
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
    probe.add_argument("--lightning-s", type=float, default=12.0, help="USB/AFC pull window (Lightning-swift)")
    probe.add_argument("--pushback-s", type=float, default=90.0, help="iCloud window after a copy")
    probe.add_argument("--fetch-s", type=float, default=45.0, help="iCloud window after an empty pull")
    probe.add_argument(
        "--icloud-cycle",
        action="store_true",
        help="Time the audible clock to lightning 12s + iCloud click, matching TheWizard watch",
    )
    probe.add_argument(
        "--follow",
        action="store_true",
        help="Wait for TheWizard phase=icloud (AFC down) before probing",
    )
    probe.add_argument("--follow-timeout", type=float, default=180.0)
    follow = sub.add_parser(
        "follow",
        help="Wait for the iCloud window, then probe on the Lightning/iCloud bar",
    )
    follow.add_argument("--delay-ms", type=float, default=23.0)
    follow.add_argument("--tolerance-ms", type=float, default=3.0)
    follow.add_argument("--lightning-s", type=float, default=12.0)
    follow.add_argument("--pushback-s", type=float, default=90.0)
    follow.add_argument("--fetch-s", type=float, default=45.0)
    follow.add_argument("--follow-timeout", type=float, default=180.0)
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
    if args.cmd == "follow":
        args.icloud_cycle = True
        args.follow = True
        args.seconds = 0.0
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
