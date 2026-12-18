"""Built-in AOA masterclock.

The analysis doc's timing origin is ffmpeg `asetpts=PTS-STARTPTS`: every
stream starts at t=0 on one clock. This module is that clock in-process
(monotonic ns) and as ffmpeg filter fragments.

Bar timing matches TheWizard NTM11 iCloud pipeline:
  lightning  ~12 s  USB/AFC pull (Lightning-swift)
  icloud     90 s   push-back after a copy, AFC down
  fetch      45 s   empty pull, AFC down waiting for originals
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field


FFMPEG_ORIGIN = "asetpts=PTS-STARTPTS"
PROTOCOL_NAME = "AOA_MASTERCLOCK_v1"


@dataclass
class Tick:
    name: str
    ns: int
    note: str = ""


@dataclass
class ICloudCycle:
    """One bar: Lightning/AFC pull, then iCloud radio with USB released."""

    lightning_s: float = 12.0
    pushback_s: float = 90.0
    fetch_s: float = 45.0

    def icloud_s(self, copied: bool) -> float:
        return self.pushback_s if copied else self.fetch_s

    def bar_s(self, copied: bool = True) -> float:
        return self.lightning_s + self.icloud_s(copied)

    def phase_at(self, t: float, copied: bool = True) -> str:
        t = t % self.bar_s(copied)
        if t < self.lightning_s:
            return "lightning"
        return "icloud"


class Masterclock:
    """One origin, many named ticks. Latency is tick_b - tick_a."""

    def __init__(self, sample_rate: int = 48000, cycle: ICloudCycle | None = None) -> None:
        self.sample_rate = sample_rate
        self.cycle = cycle or ICloudCycle()
        self.origin_ns = time.perf_counter_ns()
        self.ticks: list[Tick] = []
        self.mark("origin", "PTS-STARTPTS lightning|icloud")

    def now_ns(self) -> int:
        return time.perf_counter_ns() - self.origin_ns

    def seconds(self) -> float:
        return self.now_ns() / 1e9

    def pts(self) -> int:
        return int(self.seconds() * self.sample_rate)

    def mark(self, name: str, note: str = "") -> Tick:
        tick = Tick(name=name, ns=self.now_ns(), note=note)
        self.ticks.append(tick)
        return tick

    def latency_ns(self, start: str, end: str) -> int:
        a = next(t for t in self.ticks if t.name == start)
        b = next(t for t in reversed(self.ticks) if t.name == end)
        return b.ns - a.ns

    def latency_ms(self, start: str, end: str) -> float:
        return self.latency_ns(start, end) / 1e6

    def adelay_ms(self, delay_ms: float) -> str:
        """ffmpeg adelay on every channel."""
        ms = max(delay_ms, 0.0)
        return f"adelay=delays={ms:.3f}:all=1"

    def normalize_filter(self, label_in: str, label_out: str) -> str:
        return f"[{label_in}]{FFMPEG_ORIGIN},aformat=sample_rates={self.sample_rate}:channel_layouts=stereo[{label_out}]"

    def report(self) -> dict:
        rows = []
        origin = self.ticks[0].ns if self.ticks else 0
        for tick in self.ticks:
            rows.append(
                {
                    "name": tick.name,
                    "ms": (tick.ns - origin) / 1e6,
                    "note": tick.note,
                }
            )
        return {
            "protocol": PROTOCOL_NAME,
            "sample_rate": self.sample_rate,
            "ffmpeg_origin": FFMPEG_ORIGIN,
            "cycle": {
                "lightning_s": self.cycle.lightning_s,
                "pushback_s": self.cycle.pushback_s,
                "fetch_s": self.cycle.fetch_s,
                "bar_s": self.cycle.bar_s(True),
            },
            "phase": self.cycle.phase_at(self.seconds()),
            "ticks": rows,
        }

    def wait_until(self, phase: str, copied: bool = True) -> None:
        """Sleep until the next lightning or icloud slice on this clock."""
        bar = self.cycle.bar_s(copied)
        lightning = self.cycle.lightning_s
        while True:
            t = self.seconds() % bar
            now = "lightning" if t < lightning else "icloud"
            if now == phase:
                return
            if phase == "icloud":
                time.sleep(max(lightning - t, 0.01))
            else:
                time.sleep(max(bar - t, 0.01))
