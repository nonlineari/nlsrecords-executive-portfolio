# FFT & Spectral Phasing Analysis with Whisper Integration

## Advanced Analytical Framework
Using ffmpeg's FFT libraries, spectral analysis filters, and Whisper for audio content detection with real-time input monitoring.

---

## Source Files
- **Primary**: `/Users/nonlineari/Music/time.mp3` (24:58)
- **Foundation**: `/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav` (25:37)

---

## 1. FFT-Based Phase Analysis

### Direct FFT Phase Comparison
```bash
# Extract FFT phase information from both sources
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]afftfilt=real='re':imag='im',\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/time_fft.txt[a1]; \
                        [1:a]afftfilt=real='re':imag='im',\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/detecr_fft.txt[a2]" \
       -map "[a1]" -f null - \
       -map "[a2]" -f null -
```

### Phase Difference Extraction
```bash
# Calculate phase difference between sources using FFT
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,\
                        afftfilt=real='hypot(re,im)*cos(atan2(im,re))':imag='hypot(re,im)*sin(atan2(im,re))',\
                        astats=metadata=1,\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/phase_diff.txt" \
       -f null -
```

---

## 2. Spectral Phase Meter (Without Heavy Masterclock)

### Lightweight Phase Detection
```bash
# Minimal overhead phase analysis
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,\
                        aphasemeter=r=25:video=0:phasing=1:tolerance=0.5,\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/phase_meter.txt" \
       -f null -
```

### Phase Meter with Visual Output
```bash
# Generate phase correlation visualization
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,aphasemeter=video=1:phasing=1:s=800x400" \
       -t 60 ~/Projects/nlsrecords-executive-portfolio/analysis/phase_visual.mp4
```

---

## 3. Spectral Centroid & Phase Relationship

### Spectral Feature Extraction
```bash
# Extract spectral centroid and bandwidth
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af "aformat=channel_layouts=mono,\
            afftfilt=real='hypot(re,im)':imag='0',\
            astats=metadata=1:measure_perchannel=Spectral_centroid,\
            ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/time_spectral_features.txt" \
       -f null -

ffmpeg -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -af "aformat=channel_layouts=mono,\
            afftfilt=real='hypot(re,im)':imag='0',\
            astats=metadata=1:measure_perchannel=Spectral_centroid,\
            ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/detecr_spectral_features.txt" \
       -f null -
```

### Real-Time Spectral Comparison
```bash
# Side-by-side spectral analysis without masterclock overhead
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]aformat=channel_layouts=mono,\
                        showfreqs=mode=line:ascale=log:fscale=log:colors=blue:s=960x540[freq1]; \
                        [1:a]aformat=channel_layouts=mono,\
                        showfreqs=mode=line:ascale=log:fscale=log:colors=red:s=960x540[freq2]; \
                        [freq1][freq2]hstack[out]" \
       -map "[out]" -t 120 \
       ~/Projects/nlsrecords-executive-portfolio/analysis/spectral_compare_realtime.mp4
```

---

## 4. Whisper Integration for Audio Content Detection

### Install Whisper
```bash
# Install OpenAI Whisper
pip3 install openai-whisper

# Or install faster whisper.cpp
brew install whisper-cpp
```

### Extract Audio Content with Whisper
```bash
# Transcribe time.mp3 to detect speech/content patterns
whisper /Users/nonlineari/Music/time.mp3 \
        --model base \
        --output_dir ~/Projects/nlsrecords-executive-portfolio/analysis \
        --output_format json \
        --language en

# Transcribe DETEC-R wav
whisper "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
        --model base \
        --output_dir ~/Projects/nlsrecords-executive-portfolio/analysis \
        --output_format json \
        --language en
```

### Python Script: Whisper + FFT Analysis
```python
#!/usr/bin/env python3
# whisper_fft_finder.py - Find phasing using Whisper content and FFT

import whisper
import numpy as np
import json
from pathlib import Path

# Load Whisper model
model = whisper.load_model("base")

# Transcribe both files
print("Analyzing time.mp3 with Whisper...")
result1 = model.transcribe("/Users/nonlineari/Music/time.mp3")

print("Analyzing DETEC-R 100 Muü.wav with Whisper...")
result2 = model.transcribe("/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav")

# Extract temporal segments with speech
def get_speech_segments(result):
    segments = []
    for segment in result['segments']:
        segments.append({
            'start': segment['start'],
            'end': segment['end'],
            'text': segment['text'],
            'confidence': segment.get('confidence', 0)
        })
    return segments

time_segments = get_speech_segments(result1)
detecr_segments = get_speech_segments(result2)

# Find overlapping content
def find_phase_points(seg1, seg2, tolerance=2.0):
    phase_points = []
    for s1 in seg1:
        for s2 in seg2:
            # Check text similarity
            if s1['text'].strip().lower() == s2['text'].strip().lower():
                time_diff = abs(s1['start'] - s2['start'])
                if time_diff < tolerance:
                    phase_points.append({
                        'time_mp3': s1['start'],
                        'time_wav': s2['start'],
                        'delta': time_diff,
                        'text': s1['text'],
                        'type': 'SYNC'
                    })
    return phase_points

phase_sync_points = find_phase_points(time_segments, detecr_segments)

# Export results
output = {
    'time_mp3_segments': time_segments,
    'detecr_wav_segments': detecr_segments,
    'phase_sync_points': phase_sync_points,
    'total_segments_time': len(time_segments),
    'total_segments_detecr': len(detecr_segments),
    'total_sync_points': len(phase_sync_points)
}

output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/whisper_phase_finder.json'
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\n=== Whisper Phase Finder Results ===")
print(f"Time.mp3 segments: {len(time_segments)}")
print(f"DETEC-R segments: {len(detecr_segments)}")
print(f"Phase sync points found: {len(phase_sync_points)}")
print(f"Results saved to: {output_path}")
```

---

## 5. Real-Time Audio Input Monitoring (Finder)

### List Available Audio Devices
```bash
# List all audio input devices on macOS
ffmpeg -f avfoundation -list_devices true -i ""
```

### Monitor Audio Input with Spectral Analysis
```bash
# Real-time spectral analysis from audio input (microphone/line-in)
ffmpeg -f avfoundation -i ":0" \
       -filter_complex "aformat=channel_layouts=mono,\
                        showfreqs=mode=line:ascale=log:fscale=log:s=1280x720:colors=green" \
       -f sdl "Audio Input Monitor"
```

### Compare Input with Reference Files
```bash
# Monitor input while comparing to reference tracks
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showfreqs=mode=line:s=1280x240:colors=green[input]; \
                        [1:a]showfreqs=mode=line:s=1280x240:colors=blue[time]; \
                        [2:a]showfreqs=mode=line:s=1280x240:colors=red[detecr]; \
                        [input][time][detecr]vstack=inputs=3[out]" \
       -map "[out]" \
       -f sdl "Live Input vs References"
```

---

## 6. Advanced FFT Phase Finder Script

### Python: FFT-Based Phase Detection
```python
#!/usr/bin/env python3
# fft_phase_finder.py - Find phase relationships using FFT

import subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate, find_peaks
import json

def load_audio(filepath):
    """Load audio file via ffmpeg to WAV"""
    output = f"/tmp/{Path(filepath).stem}_temp.wav"
    subprocess.run([
        'ffmpeg', '-i', filepath,
        '-ar', '44100', '-ac', '1', '-y', output
    ], capture_output=True)
    rate, data = wavfile.read(output)
    return rate, data

def compute_fft_phase(audio_data, sample_rate):
    """Compute FFT and extract phase information"""
    fft = np.fft.rfft(audio_data)
    magnitude = np.abs(fft)
    phase = np.angle(fft)
    freqs = np.fft.rfftfreq(len(audio_data), 1/sample_rate)
    return freqs, magnitude, phase

def find_phase_correlation(phase1, phase2):
    """Find correlation between phase arrays"""
    # Normalize phases
    phase_diff = np.angle(np.exp(1j * (phase1 - phase2)))
    correlation = np.corrcoef(phase1, phase2)[0, 1]
    return correlation, phase_diff

def segment_analysis(audio1, audio2, segment_length=44100*10):
    """Analyze phase correlation in segments"""
    segments = []
    num_segments = min(len(audio1), len(audio2)) // segment_length
    
    for i in range(num_segments):
        start = i * segment_length
        end = start + segment_length
        
        seg1 = audio1[start:end]
        seg2 = audio2[start:end]
        
        _, mag1, phase1 = compute_fft_phase(seg1, 44100)
        _, mag2, phase2 = compute_fft_phase(seg2, 44100)
        
        corr, phase_diff = find_phase_correlation(phase1, phase2)
        
        segments.append({
            'segment': i,
            'time_start': start / 44100,
            'time_end': end / 44100,
            'phase_correlation': float(corr),
            'mean_phase_diff': float(np.mean(np.abs(phase_diff))),
            'max_phase_diff': float(np.max(np.abs(phase_diff)))
        })
    
    return segments

# Main analysis
print("Loading audio files...")
rate1, audio1 = load_audio("/Users/nonlineari/Music/time.mp3")
rate2, audio2 = load_audio("/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav")

print("Computing FFT phase analysis...")
segments = segment_analysis(audio1, audio2)

# Find segments with high phase correlation (sync points)
high_corr_segments = [s for s in segments if s['phase_correlation'] > 0.7]
low_corr_segments = [s for s in segments if s['phase_correlation'] < 0.3]

output = {
    'total_segments': len(segments),
    'high_correlation_segments': high_corr_segments,
    'low_correlation_segments': low_corr_segments,
    'all_segments': segments
}

output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/fft_phase_finder.json'
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\n=== FFT Phase Finder Results ===")
print(f"Total segments analyzed: {len(segments)}")
print(f"High correlation segments: {len(high_corr_segments)}")
print(f"Low correlation segments: {len(low_corr_segments)}")
print(f"Results saved to: {output_path}")
```

---

## 7. Combined Finder System

### Integrated Analysis Script
```bash
#!/bin/bash
# combined_finder.sh - Integrated FFT, Spectral, Whisper analysis

ANALYSIS_DIR=~/Projects/nlsrecords-executive-portfolio/analysis
mkdir -p $ANALYSIS_DIR

echo "=== Combined Phase Finder System ==="

# 1. FFT Phase Analysis
echo "[1/5] Running FFT phase analysis..."
python3 fft_phase_finder.py

# 2. Spectral Analysis
echo "[2/5] Generating spectral comparison..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showfreqs=mode=line:s=960x540:colors=blue[f1]; \
                        [1:a]showfreqs=mode=line:s=960x540:colors=red[f2]; \
                        [f1][f2]hstack" \
       -t 60 $ANALYSIS_DIR/spectral_finder.mp4

# 3. Phase Meter (lightweight)
echo "[3/5] Computing phase correlation..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,\
                        aphasemeter=r=25:video=0:phasing=1,\
                        ametadata=print:file=$ANALYSIS_DIR/phase_meter_finder.txt" \
       -f null -

# 4. Whisper Content Analysis
echo "[4/5] Running Whisper analysis..."
python3 whisper_fft_finder.py

# 5. Real-time spectral fingerprint
echo "[5/5] Generating spectral fingerprint..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]showspectrumpic=s=1920x540:color=intensity:legend=1[s1]; \
                        [1:a]showspectrumpic=s=1920x540:color=intensity:legend=1[s2]; \
                        [s1][s2]vstack" \
       -frames:v 1 $ANALYSIS_DIR/spectral_fingerprint.png

echo "=== Analysis Complete ==="
echo "Results in: $ANALYSIS_DIR"
```

---

## 8. Spectral Difference Finder

### Extract Unique Spectral Content
```bash
# Find spectral differences (what's unique in each file)
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]afftfilt=real='re':imag='im'[fft1]; \
                        [1:a]afftfilt=real='re':imag='im'[fft2]; \
                        [fft1][fft2]amix=inputs=2:weights='1 -1':normalize=0,\
                        showfreqs=mode=line:s=1280x720" \
       -t 60 ~/Projects/nlsrecords-executive-portfolio/analysis/spectral_difference.mp4
```

---

## 9. Live Input Phase Finder

### Monitor Live Input for Phase Matching
```bash
# Real-time phase detection with live audio input
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -filter_complex "[0:a]asplit=2[input1][input2]; \
                        [1:a]asplit=2[ref1][ref2]; \
                        [input1][ref1]amerge=inputs=2,aphasemeter=video=1:s=640x480[phase]; \
                        [input2]showfreqs=s=640x240:colors=green[input_freq]; \
                        [ref2]showfreqs=s=640x240:colors=blue[ref_freq]; \
                        [input_freq][ref_freq]vstack[freqs]; \
                        [phase][freqs]hstack[out]" \
       -map "[out]" \
       -f sdl "Live Phase Finder"
```

### Record Phase-Matched Segments
```bash
# Record when input matches reference phase
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -filter_complex "[0:a][1:a]amerge=inputs=2,\
                        aphasemeter=video=0:phasing=1:tolerance=0.8,\
                        aselect='gt(metadata.lavfi.aphasemeter.phase,0.8)',\
                        asetpts=N/SR/TB" \
       ~/Projects/nlsrecords-executive-portfolio/analysis/phase_matched_input.wav
```

---

## 10. Spectral Fingerprint Database

### Generate Reference Fingerprints
```python
#!/usr/bin/env python3
# spectral_fingerprint_db.py - Create searchable fingerprint database

import subprocess
import numpy as np
from scipy.signal import spectrogram
import json
from pathlib import Path

def generate_fingerprint(audio_file, window_size=2048):
    """Generate spectral fingerprint"""
    # Load audio via ffmpeg
    cmd = [
        'ffmpeg', '-i', audio_file,
        '-ar', '22050', '-ac', '1',
        '-f', 'f32le', '-'
    ]
    result = subprocess.run(cmd, capture_output=True)
    audio = np.frombuffer(result.stdout, dtype=np.float32)
    
    # Compute spectrogram
    f, t, Sxx = spectrogram(audio, fs=22050, nperseg=window_size)
    
    # Create fingerprint (peak frequencies over time)
    fingerprint = []
    for i in range(Sxx.shape[1]):
        peaks = np.argsort(Sxx[:, i])[-5:]  # Top 5 frequencies
        fingerprint.append({
            'time': float(t[i]),
            'freq_peaks': [float(f[p]) for p in peaks],
            'magnitudes': [float(Sxx[p, i]) for p in peaks]
        })
    
    return fingerprint

# Generate fingerprints
print("Generating spectral fingerprints...")
fp1 = generate_fingerprint("/Users/nonlineari/Music/time.mp3")
fp2 = generate_fingerprint("/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav")

database = {
    'time_mp3': {
        'file': '/Users/nonlineari/Music/time.mp3',
        'fingerprint': fp1
    },
    'detecr_wav': {
        'file': '/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav',
        'fingerprint': fp2
    }
}

output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/spectral_fingerprint_db.json'
with open(output_path, 'w') as f:
    json.dump(database, f, indent=2)

print(f"Fingerprint database saved to: {output_path}")
print(f"Time.mp3 fingerprint points: {len(fp1)}")
print(f"DETEC-R fingerprint points: {len(fp2)}")
```

---

## Summary: Finder System Architecture

### Key Components
1. **FFT Phase Finder**: Direct frequency domain phase comparison
2. **Spectral Analyzer**: Real-time frequency content visualization
3. **Whisper Integration**: Speech/content detection for sync points
4. **Live Input Monitor**: Real-time audio input comparison
5. **Fingerprint Database**: Searchable spectral signatures

### Workflow
```
Audio Input → FFT Analysis → Phase Detection → Whisper Content Check → Sync Points
     ↓              ↓              ↓                    ↓                    ↓
Live Monitor   Spectral       Correlation         Text Match         Finder Results
```

### Output Files
- `fft_phase_finder.json` - FFT-based phase correlation data
- `whisper_phase_finder.json` - Content-based sync points
- `spectral_fingerprint_db.json` - Searchable fingerprints
- `phase_meter_finder.txt` - Lightweight phase metrics
- `spectral_finder.mp4` - Visual spectral comparison

---

**License**: MIT  
**Project**: NLS Records / Audio on Audio Series  
**Date**: January 8, 2026
