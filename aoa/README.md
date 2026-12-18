# AOA latency pipeline

Runnable masterclock from [AOA_MASTERCLOCK_ANALYSIS.md](../AOA_MASTERCLOCK_ANALYSIS.md).

The analysis clock is ffmpeg `asetpts=PTS-STARTPTS`: every stream shares t=0. `aoa/masterclock.py` is that origin in-process (monotonic ns) and as filter fragments. The latency pipeline stamps each stage, plants or measures adelay, and writes a clock-normalized mix.

```
ingest → asetpts=PTS-STARTPTS → measure lag → adelay compensate → mix
              ↑
        built-in Masterclock
```

## Commands

From the repo root (needs `ffmpeg`):

```bash
python3 aoa/latency_pipeline.py probe --delay-ms 23
python3 aoa/latency_pipeline.py probe --icloud-cycle
python3 aoa/latency_pipeline.py follow
python3 aoa/latency_pipeline.py measure analysis/aoa_clock.wav analysis/aoa_clock_delayed.wav
python3 aoa/latency_pipeline.py align analysis/aoa_clock.wav analysis/aoa_clock_delayed.wav -o renders/aoa_aligned.flac
```

`--icloud-cycle` times the audible clock to TheWizard’s NTM11 pipeline: **Lightning/AFC pull 12 s** (2 kHz click, USB up) then **iCloud 90 s** (1 kHz click, AFC down). `follow` waits until `download-status.json` is `phase=icloud` so the probe runs in that radio window, not on top of the USB pull.

`probe` writes:

- `analysis/aoa_clock.wav` — Lightning click (2 kHz) at t=0, iCloud click (1 kHz) at t=12 s
- `analysis/aoa_clock_delayed.wav` — same, delayed by `--delay-ms`
- `analysis/aoa_latency_probe.json` — planted vs measured lag, per-stage pipeline ms
- `renders/aoa_latency_aligned.flac` — both streams mixed after adelay

Positive lag means the second file starts later than the reference. Align adelays the early stream so they meet on the masterclock.

## Linux notes

The analysis recipes use macOS `avfoundation` and `/Users/nonlineari/...` paths. This pipeline is path-agnostic and uses lavfi for the probe clock. Live PipeWire capture can be added as `-f pulse` / `-f pipewire` later; it is not required for the planted-delay probe.
