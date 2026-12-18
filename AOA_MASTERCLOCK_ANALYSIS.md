# Audio on Audio (AoA) Masterclock Temporal-Spatial Analysis

## Experimental Framework
Using ffmpeg's advanced audio filtering libraries to systematically compare temporal and spatial characteristics during audio mixing with masterclock synchronization.

---

## Source Files
- **Primary**: `/Users/nonlineari/Music/time.mp3` (24:58, 128kbps MP3)
- **Foundation**: `/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav` (25:37, 24-bit WAV)

---

## 1. Masterclock Synchronization Analysis

### Extract Timing Information
```bash
# Analyze temporal alignment using masterclock reference
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS[a1]; \
                        [1:a]asetpts=PTS-STARTPTS[a2]; \
                        [a1][a2]amerge=inputs=2,astats=metadata=1:reset=1" \
       -f null -
```

### Generate Masterclock Reference Map
```bash
# Create temporal reference with showwaves + masterclock
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showwaves=s=1920x540:mode=cline:colors=blue:scale=sqrt[w1]; \
                        [1:a]showwaves=s=1920x540:mode=cline:colors=red:scale=sqrt[w2]; \
                        [w1][w2]vstack[out]" \
       -map "[out]" -t 60 \
       ~/Projects/nlsrecords-executive-portfolio/aoa_masterclock_sync.mp4
```

---

## 2. Temporal Portal Analysis (Add/Del)

### Portal Detection via Silence Threshold
```bash
# Detect temporal portals (silence boundaries = add/del points)
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af silencedetect=noise=-40dB:d=0.5 \
       -f null - 2>&1 | grep -E "silence_(start|end)" > ~/Projects/nlsrecords-executive-portfolio/time_portals.txt

ffmpeg -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -af silencedetect=noise=-50dB:d=0.5 \
       -f null - 2>&1 | grep -E "silence_(start|end)" > ~/Projects/nlsrecords-executive-portfolio/detecr_portals.txt
```

### Temporal Segmentation (Portal Mapping)
```bash
# Extract segments between portals for systematic comparison
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af silenceremove=start_periods=1:start_silence=0.1:start_threshold=-40dB,\
           aselect='gt(abs(t-PREV_OUTT),0.5)',\
           asetnsamples=n=44100 \
       -f segment -segment_time 10 \
       ~/Projects/nlsrecords-executive-portfolio/segments/time_segment_%03d.wav
```

---

## 3. Spatial Analysis (Stereo Field Comparison)

### Phase Correlation & Stereo Width
```bash
# Analyze spatial characteristics with aphaseshift and stereotools
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]aphasemeter=video=0:phasing=1,ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/time_phase.txt[a1]; \
                        [1:a]aphasemeter=video=0:phasing=1,ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/detecr_phase.txt[a2]" \
       -map "[a1]" -f null - \
       -map "[a2]" -f null -
```

### Stereo Field Visualization
```bash
# Generate spatial vectorscope comparison
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]avectorscope=s=640x640:zoom=1.5:draw=line:scale=sqrt[v1]; \
                        [1:a]avectorscope=s=640x640:zoom=1.5:draw=line:scale=sqrt[v2]; \
                        [v1][v2]hstack[out]" \
       -map "[out]" -t 60 \
       ~/Projects/nlsrecords-executive-portfolio/aoa_spatial_vectorscope.mp4
```

---

## 4. Frequency Domain Portal Analysis

### Spectral Temporal Comparison
```bash
# Generate synchronized spectrograms with masterclock reference
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]aformat=channel_layouts=mono,showspectrumpic=s=1920x540:color=intensity:scale=log[s1]; \
                        [1:a]aformat=channel_layouts=mono,showspectrumpic=s=1920x540:color=intensity:scale=log[s2]; \
                        [s1][s2]vstack[out]" \
       -map "[out]" \
       ~/Projects/nlsrecords-executive-portfolio/aoa_spectral_comparison.png
```

### Dynamic Spectral Analysis (Temporal Evolution)
```bash
# Real-time spectral evolution with timeline
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showspectrum=s=1920x540:mode=combined:color=intensity:scale=log:slide=scroll[sp1]; \
                        [1:a]showspectrum=s=1920x540:mode=combined:color=intensity:scale=log:slide=scroll[sp2]; \
                        [sp1][sp2]vstack[out]" \
       -map "[out]" -t 120 \
       ~/Projects/nlsrecords-executive-portfolio/aoa_spectral_evolution.mp4
```

---

## 5. Systematic Audio Mixing with Masterclock

### Method 1: Parallel Mix (Equal Blend)
```bash
# Mix both sources with masterclock sync, equal amplitude
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS,volume=0.5[a1]; \
                        [1:a]asetpts=PTS-STARTPTS,volume=0.5[a2]; \
                        [a1][a2]amix=inputs=2:duration=longest:dropout_transition=0[out]" \
       -map "[out]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_parallel_mix.flac
```

### Method 2: Layer Mix (Preserve Individual Channels)
```bash
# Preserve spatial separation: time.mp3=L, DETEC-R=R
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS,pan=stereo|c0=c0+c1|c1=0[left]; \
                        [1:a]asetpts=PTS-STARTPTS,pan=stereo|c0=0|c1=c0+c1[right]; \
                        [left][right]amerge=inputs=2[out]" \
       -map "[out]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_layer_mix.flac
```

### Method 3: Portal-Based Crossfade
```bash
# Dynamic crossfade based on temporal portal detection
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS[a1]; \
                        [1:a]asetpts=PTS-STARTPTS[a2]; \
                        [a1][a2]acrossfade=d=5:c1=tri:c2=tri[out]" \
       -map "[out]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_portal_crossfade.flac
```

### Method 4: Quadraphonic Spatial Mix
```bash
# 4-channel output: L/R for each source
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS,channelsplit=channel_layout=stereo[time_L][time_R]; \
                        [1:a]asetpts=PTS-STARTPTS,channelsplit=channel_layout=stereo[detecr_L][detecr_R]; \
                        [time_L][time_R][detecr_L][detecr_R]join=inputs=4:channel_layout=quad[out]" \
       -map "[out]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_quadraphonic.flac
```

---

## 6. Temporal Difference Analysis

### Phase-Inverted Difference (Subtractive Portal)
```bash
# Extract difference between sources (what's unique in each)
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS,volume=1[a1]; \
                        [1:a]asetpts=PTS-STARTPTS,volume=-1[a2]; \
                        [a1][a2]amix=inputs=2:duration=shortest[out]" \
       -map "[out]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/analysis/aoa_difference.flac
```

### Correlation Analysis
```bash
# Measure correlation between sources over time
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]asetpts=PTS-STARTPTS[a1]; \
                        [1:a]asetpts=PTS-STARTPTS[a2]; \
                        [a1][a2]amerge=inputs=2,\
                        astats=metadata=1:measure_perchannel=Correlation,\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/correlation.txt" \
       -f null -
```

---

## 7. Advanced Portal Mapping (Add/Del Temporal Spatial)

### Automatic Portal Detection Script
```python
#!/usr/bin/env python3
# portal_detector.py - Analyze temporal add/del points

import subprocess
import json
import re

def detect_portals(audio_file, threshold_db=-40, min_duration=0.5):
    """Detect silence portals (add/del boundaries)"""
    cmd = [
        'ffmpeg', '-i', audio_file,
        '-af', f'silencedetect=noise={threshold_db}dB:d={min_duration}',
        '-f', 'null', '-'
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, stderr=subprocess.STDOUT)
    
    portals = []
    for line in result.stdout.split('\n'):
        if 'silence_start' in line:
            time = float(re.search(r'silence_start: ([\d.]+)', line).group(1))
            portals.append(('DEL', time))
        elif 'silence_end' in line:
            time = float(re.search(r'silence_end: ([\d.]+)', line).group(1))
            portals.append(('ADD', time))
    
    return portals

def compare_portals(portals1, portals2, tolerance=0.5):
    """Compare portal timings between two sources"""
    sync_points = []
    for p1_type, p1_time in portals1:
        for p2_type, p2_time in portals2:
            if abs(p1_time - p2_time) < tolerance:
                sync_points.append({
                    'time': (p1_time + p2_time) / 2,
                    'type': f'{p1_type}/{p2_type}',
                    'delta': abs(p1_time - p2_time)
                })
    return sync_points

# Analyze both sources
time_portals = detect_portals('/Users/nonlineari/Music/time.mp3')
detecr_portals = detect_portals('/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav')

# Find synchronization points
sync_points = compare_portals(time_portals, detecr_portals)

# Export results
with open('/Users/nonlineari/Projects/nlsrecords-executive-portfolio/analysis/portal_map.json', 'w') as f:
    json.dump({
        'time_portals': [{'type': t, 'time': time} for t, time in time_portals],
        'detecr_portals': [{'type': t, 'time': time} for t, time in detecr_portals],
        'sync_points': sync_points
    }, f, indent=2)

print(f"Detected {len(time_portals)} portals in time.mp3")
print(f"Detected {len(detecr_portals)} portals in DETEC-R")
print(f"Found {len(sync_points)} synchronization points")
```

### Run Portal Analysis
```bash
chmod +x ~/Projects/nlsrecords-executive-portfolio/portal_detector.py
python3 ~/Projects/nlsrecords-executive-portfolio/portal_detector.py
```

---

## 8. Real-Time Monitoring During Mix

### Live Audio Input Integration
```bash
# Monitor system audio input while mixing (requires audio device)
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[1:a]asetpts=PTS-STARTPTS[a1]; \
                        [2:a]asetpts=PTS-STARTPTS[a2]; \
                        [a1][a2]amix=inputs=2:duration=longest[mix]; \
                        [0:a]showvolume=w=640:h=80[input_monitor]; \
                        [mix]showvolume=w=640:h=80[mix_monitor]; \
                        [input_monitor][mix_monitor]vstack[out]" \
       -map "[out]" -map "[mix]" \
       -c:v libx264 -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_monitored_mix.mkv
```

### Interactive Portal Selection
```bash
# Enable seeking to specific portal points during mixing
ffmpeg -ss 125.5 -i /Users/nonlineari/Music/time.mp3 \
       -ss 125.5 -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amix=inputs=2:duration=shortest[out]" \
       -map "[out]" -t 30 -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/renders/aoa_portal_excerpt_125s.flac
```

---

## 9. Comprehensive Analysis Output

### Generate Full Analysis Report
```bash
#!/bin/bash
# full_aoa_analysis.sh

OUTDIR=~/Projects/nlsrecords-executive-portfolio/analysis
mkdir -p $OUTDIR/renders $OUTDIR/segments

echo "=== AoA Masterclock Analysis ==="
echo "Starting comprehensive analysis..."

# 1. Temporal portals
echo "[1/7] Detecting temporal portals..."
python3 portal_detector.py

# 2. Spectral comparison
echo "[2/7] Generating spectral comparison..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showspectrumpic=s=1920x540[s1];[1:a]showspectrumpic=s=1920x540[s2];[s1][s2]vstack" \
       -frames:v 1 $OUTDIR/spectral_comparison.png

# 3. Waveform sync
echo "[3/7] Generating waveform synchronization..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showwaves=s=1920x540[w1];[1:a]showwaves=s=1920x540[w2];[w1][w2]vstack" \
       -t 60 $OUTDIR/waveform_sync.mp4

# 4. Phase correlation
echo "[4/7] Analyzing phase correlation..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge,aphasemeter=video=1:phasing=1" \
       -t 60 $OUTDIR/phase_correlation.mp4

# 5. Parallel mix
echo "[5/7] Creating parallel mix..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]volume=0.5[a1];[1:a]volume=0.5[a2];[a1][a2]amix=inputs=2:duration=longest" \
       -c:a flac $OUTDIR/renders/parallel_mix.flac

# 6. Quadraphonic mix
echo "[6/7] Creating quadraphonic mix..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]channelsplit[tL][tR];[1:a]channelsplit[dL][dR];[tL][tR][dL][dR]join=inputs=4:channel_layout=quad" \
       -c:a flac $OUTDIR/renders/quadraphonic_mix.flac

# 7. Difference analysis
echo "[7/7] Extracting difference signal..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]volume=1[a1];[1:a]volume=-1[a2];[a1][a2]amix=inputs=2:duration=shortest" \
       -c:a flac $OUTDIR/renders/difference.flac

echo "=== Analysis Complete ==="
echo "Results in: $OUTDIR"
```

---

## 10. Experimental Portal Techniques

### Time-Stretching Portal Alignment
```bash
# Stretch time.mp3 to match DETEC-R duration exactly
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -filter_complex "atempo=1537.88/1498.24[stretched]" \
       -map "[stretched]" -c:a flac \
       ~/Projects/nlsrecords-executive-portfolio/analysis/time_stretched_aligned.flac
```

### Granular Portal Synthesis
```bash
# Create granular synthesis from portal segments
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af "afftfilt=real='hypot(re,im)*sin(random(0))*255':imag='hypot(re,im)*cos(random(0))*255':win_size=4096:overlap=0.75" \
       ~/Projects/nlsrecords-executive-portfolio/analysis/time_granular.flac
```

### Spectral Freezing at Portals
```bash
# Freeze spectrum at detected portal points
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af "afftfilt=real='st(0,re);st(1,im);if(lt(t,125.5),re,ld(0))':imag='if(lt(t,125.5),im,ld(1))'" \
       ~/Projects/nlsrecords-executive-portfolio/analysis/time_spectral_freeze.flac
```

---

## Summary: Masterclock Linearity Framework

### Key Concepts
1. **Masterclock**: Unified timing reference (PTS-STARTPTS normalization)
2. **Temporal Portals**: Add/Del boundaries detected via silence analysis
3. **Spatial Analysis**: Stereo field, phase correlation, vectorscope
4. **Systematic Comparison**: Multiple mixing methods with synchronized timeline

### Output Structure
```
nlsrecords-executive-portfolio/
├── analysis/
│   ├── portal_map.json
│   ├── correlation.txt
│   ├── spectral_comparison.png
│   ├── waveform_sync.mp4
│   └── phase_correlation.mp4
├── renders/
│   ├── aoa_parallel_mix.flac
│   ├── aoa_layer_mix.flac
│   ├── aoa_quadraphonic.flac
│   └── aoa_difference.flac
└── segments/
    └── [portal-based segments]
```

### Next Steps
1. Run the latency pipeline (built-in masterclock): `python3 aoa/latency_pipeline.py probe --delay-ms 23`
2. Run `full_aoa_analysis.sh` for complete analysis
3. Review portal_map.json for synchronization points
4. Select preferred mixing method based on correlation data
5. Export final master with embedded metadata
6. Document findings in exclusive statement

---

**License**: MIT  
**Project**: NLS Records / Audio on Audio Series  
**Date**: January 8, 2026
