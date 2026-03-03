# Interstellar Soundtrack - AOA Music Theory Analysis
## Real-Time Systematic Analysis Using Audio-on-Audio Framework

---

## Source Material

### File Information
- **Path**: `/Users/nonlineari/Movies/interstaller.mp4`
- **Title**: "You Are Solving The Impossible | Interstellar Soundtrack"
- **Artist**: Cinematic Focus
- **Duration**: 1:00:00.069 (3600.069 seconds / 60 minutes)
- **Format**: MP4 (H.264 video + AAC audio)

### Audio Properties
- **Codec**: AAC (LC)
- **Sample Rate**: 44.1 kHz
- **Channels**: 2 (Stereo)
- **Bit Rate**: 128 kbps
- **Total Frames**: 155,045

### Video Properties
- **Codec**: H.264 (High profile)
- **Resolution**: 854x480 (480p)
- **Frame Rate**: 30 fps
- **Total Frames**: 108,000

---

## Music Theory Framework for AOA Analysis

### Theoretical Dimensions
```
Harmonic Analysis          Temporal Structure          Spatial Organization
      ↓                           ↓                            ↓
Pitch Relations          Rhythmic Patterns           Stereo Field Mapping
Tonality Detection       Tempo Variations            Phase Relationships
Chord Progressions       Metric Organization         Spectral Distribution
      ↓                           ↓                            ↓
    AOA Harmonic Layer      AOA Temporal Layer         AOA Spatial Layer
```

---

## 1. Harmonic Analysis (Pitch Domain)

### Extract Pitch Content via FFT
```bash
# Analyze harmonic content with spectral peak detection
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "aformat=channel_layouts=mono,\
                afftfilt=real='hypot(re,im)':imag='0',\
                astats=metadata=1:measure_perchannel=Peak_level:measure_overall=Spectral_centroid,\
                ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_harmonic.txt" \
       -f null -
```

### Pitch Class Detection
```bash
# Map frequencies to musical pitch classes (C, C#, D, etc.)
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "aformat=channel_layouts=mono,\
                showfreqs=mode=line:ascale=log:fscale=log:s=1920x1080:colors=blue" \
       -t 60 ~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_pitch_spectrum.mp4
```

### Tonal Center Detection
```python
#!/usr/bin/env python3
# interstellar_tonality.py - Detect key and tonal center

import numpy as np
import subprocess
from scipy.signal import find_peaks
import json
from pathlib import Path

class MusicalAnalyzer:
    def __init__(self):
        # Musical pitch frequencies (A4 = 440 Hz)
        self.pitch_classes = {
            'C': 261.63, 'C#': 277.18, 'D': 293.66, 'D#': 311.13,
            'E': 329.63, 'F': 349.23, 'F#': 369.99, 'G': 392.00,
            'G#': 415.30, 'A': 440.00, 'A#': 466.16, 'B': 493.88
        }
        
        # Major and minor key profiles (Krumhansl-Schmuckler)
        self.major_profile = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
        self.minor_profile = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
    
    def extract_audio_segment(self, video_file, start_time, duration=30):
        """Extract audio segment from video"""
        cmd = [
            'ffmpeg', '-ss', str(start_time), '-i', video_file,
            '-t', str(duration), '-vn',
            '-ar', '44100', '-ac', '1',
            '-f', 'f32le', '-'
        ]
        result = subprocess.run(cmd, capture_output=True)
        audio = np.frombuffer(result.stdout, dtype=np.float32)
        return audio
    
    def detect_pitch_classes(self, audio_segment, sample_rate=44100):
        """Detect prominent pitch classes in audio"""
        # FFT analysis
        fft = np.fft.rfft(audio_segment)
        magnitude = np.abs(fft)
        freqs = np.fft.rfftfreq(len(audio_segment), 1/sample_rate)
        
        # Find spectral peaks
        peaks, properties = find_peaks(magnitude, height=np.max(magnitude)*0.1, distance=10)
        peak_freqs = freqs[peaks]
        peak_mags = magnitude[peaks]
        
        # Map to pitch classes
        pitch_histogram = np.zeros(12)
        
        for freq, mag in zip(peak_freqs, peak_mags):
            if freq < 50 or freq > 4000:  # Musical range
                continue
            
            # Convert frequency to pitch class (0-11, C=0)
            pitch_class = int(12 * np.log2(freq / 261.63)) % 12
            pitch_histogram[pitch_class] += mag
        
        # Normalize
        if np.sum(pitch_histogram) > 0:
            pitch_histogram /= np.sum(pitch_histogram)
        
        return pitch_histogram
    
    def detect_key(self, pitch_histogram):
        """Detect musical key using Krumhansl-Schmuckler algorithm"""
        correlations = []
        
        # Test all 24 keys (12 major + 12 minor)
        for tonic in range(12):
            # Rotate profiles to match tonic
            major = np.roll(self.major_profile, tonic)
            minor = np.roll(self.minor_profile, tonic)
            
            # Calculate correlation
            major_corr = np.corrcoef(pitch_histogram, major)[0, 1]
            minor_corr = np.corrcoef(pitch_histogram, minor)[0, 1]
            
            pitch_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
            
            correlations.append({
                'key': f"{pitch_names[tonic]} major",
                'correlation': float(major_corr) if not np.isnan(major_corr) else 0
            })
            correlations.append({
                'key': f"{pitch_names[tonic]} minor",
                'correlation': float(minor_corr) if not np.isnan(minor_corr) else 0
            })
        
        # Sort by correlation
        correlations.sort(key=lambda x: x['correlation'], reverse=True)
        return correlations[:5]  # Top 5 candidates

# Analyze Interstellar soundtrack
analyzer = MusicalAnalyzer()

print("=== Interstellar Music Theory Analysis ===\n")
print("Analyzing tonal structure over 60-minute duration...\n")

# Sample at 5-minute intervals
segments = []
for minute in [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55]:
    print(f"Analyzing segment at {minute}:00...")
    audio = analyzer.extract_audio_segment(
        '/Users/nonlineari/Movies/interstaller.mp4',
        minute * 60,
        duration=30
    )
    
    pitch_hist = analyzer.detect_pitch_classes(audio)
    keys = analyzer.detect_key(pitch_hist)
    
    segments.append({
        'time': f"{minute}:00",
        'time_seconds': minute * 60,
        'pitch_histogram': pitch_hist.tolist(),
        'detected_keys': keys
    })
    
    print(f"  Primary key: {keys[0]['key']} (correlation: {keys[0]['correlation']:.3f})")

# Export results
output = {
    'source': '/Users/nonlineari/Movies/interstaller.mp4',
    'duration': 3600,
    'analysis_type': 'music_theory_tonal',
    'segments': segments
}

output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/interstellar_tonal_analysis.json'
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\n=== Analysis Complete ===")
print(f"Results saved to: {output_path}")
```

---

## 2. Temporal Analysis (Rhythm & Meter)

### Tempo Detection via Beat Tracking
```bash
# Detect tempo and rhythm patterns
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "aformat=channel_layouts=mono,\
                afftfilt=real='hypot(re,im)':imag='0',\
                astats=metadata=1:reset=100,\
                ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_tempo.txt" \
       -f null -
```

### Rhythmic Pattern Analysis
```python
#!/usr/bin/env python3
# interstellar_rhythm.py - Analyze rhythmic structure

import numpy as np
import subprocess
from scipy.signal import find_peaks
import json
from pathlib import Path

class RhythmAnalyzer:
    def __init__(self):
        self.sample_rate = 44100
    
    def extract_onset_strength(self, video_file, start_time, duration=60):
        """Extract onset strength envelope"""
        # Get audio
        cmd = [
            'ffmpeg', '-ss', str(start_time), '-i', video_file,
            '-t', str(duration), '-vn',
            '-ar', str(self.sample_rate), '-ac', '1',
            '-f', 'f32le', '-'
        ]
        result = subprocess.run(cmd, capture_output=True)
        audio = np.frombuffer(result.stdout, dtype=np.float32)
        
        # Calculate spectral flux (onset strength)
        hop_size = 512
        n_frames = len(audio) // hop_size
        
        onset_strength = []
        for i in range(n_frames - 1):
            start = i * hop_size
            end = start + hop_size * 2
            
            frame1 = audio[start:start+hop_size]
            frame2 = audio[start+hop_size:end]
            
            # Spectral difference
            fft1 = np.abs(np.fft.rfft(frame1))
            fft2 = np.abs(np.fft.rfft(frame2))
            
            diff = np.sum(np.maximum(0, fft2 - fft1))
            onset_strength.append(diff)
        
        return np.array(onset_strength)
    
    def detect_tempo(self, onset_strength, sample_rate=44100, hop_size=512):
        """Detect tempo from onset strength"""
        # Autocorrelation for periodicity
        autocorr = np.correlate(onset_strength, onset_strength, mode='full')
        autocorr = autocorr[len(autocorr)//2:]
        
        # Find peaks in autocorrelation
        min_lag = int(0.3 * sample_rate / hop_size)  # 30 BPM
        max_lag = int(4 * sample_rate / hop_size)    # 300 BPM
        
        peaks, _ = find_peaks(autocorr[min_lag:max_lag], height=np.max(autocorr)*0.3)
        
        if len(peaks) > 0:
            # Convert peak to BPM
            lag = peaks[0] + min_lag
            tempo = 60 * (sample_rate / hop_size) / lag
            return tempo
        
        return None
    
    def analyze_metric_structure(self, onset_strength):
        """Detect metric structure (time signature hints)"""
        # Look for strong beat patterns
        peaks, properties = find_peaks(onset_strength, height=np.mean(onset_strength))
        
        if len(peaks) < 2:
            return None
        
        # Calculate inter-onset intervals
        intervals = np.diff(peaks)
        
        # Most common interval
        hist, bins = np.histogram(intervals, bins=20)
        most_common = bins[np.argmax(hist)]
        
        return {
            'average_interval': float(np.mean(intervals)),
            'most_common_interval': float(most_common),
            'total_beats': len(peaks)
        }

# Analyze rhythm
rhythm_analyzer = RhythmAnalyzer()

print("\n=== Rhythmic Analysis ===\n")

rhythm_results = []
for minute in [0, 10, 20, 30, 40, 50]:
    print(f"Analyzing rhythm at {minute}:00...")
    
    onset = rhythm_analyzer.extract_onset_strength(
        '/Users/nonlineari/Movies/interstaller.mp4',
        minute * 60,
        duration=60
    )
    
    tempo = rhythm_analyzer.detect_tempo(onset)
    metric = rhythm_analyzer.analyze_metric_structure(onset)
    
    result = {
        'time': f"{minute}:00",
        'time_seconds': minute * 60,
        'tempo_bpm': float(tempo) if tempo else None,
        'metric_structure': metric
    }
    
    rhythm_results.append(result)
    
    if tempo:
        print(f"  Detected tempo: {tempo:.1f} BPM")
    if metric:
        print(f"  Average beat interval: {metric['average_interval']:.2f} frames")

# Save results
output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/interstellar_rhythm_analysis.json'
with open(output_path, 'w') as f:
    json.dump({'segments': rhythm_results}, f, indent=2)

print(f"\nResults saved to: {output_path}")
```

---

## 3. Spatial Analysis (Stereo Field)

### Stereo Phase Correlation
```bash
# Analyze spatial distribution and phase relationships
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "aphasemeter=video=1:phasing=1:s=1280x720" \
       -t 120 ~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_phase_correlation.mp4
```

### Stereo Width Analysis
```bash
# Visualize stereo field with vectorscope
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "avectorscope=s=1024x1024:zoom=1.5:draw=line:scale=sqrt" \
       -t 120 ~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_vectorscope.mp4
```

---

## 4. Spectral Evolution (Timbre Analysis)

### Dynamic Spectrogram
```bash
# Generate scrolling spectrogram showing timbral evolution
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "aformat=channel_layouts=mono,\
                            showspectrum=s=1920x1080:mode=combined:slide=scroll:color=intensity:scale=log" \
       -t 180 ~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_spectral_evolution.mp4
```

### Spectral Centroid Tracking
```bash
# Track brightness/darkness of sound over time
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "astats=metadata=1:reset=1000:measure_overall=Spectral_centroid,\
                ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_spectral_centroid.txt" \
       -f null -
```

---

## 5. Dynamic Range & Expression

### Loudness Contour
```bash
# Analyze dynamic range and loudness evolution
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "astats=metadata=1:reset=100:measure_overall=RMS_level:measure_overall=Peak_level:measure_overall=Dynamic_range,\
                ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_dynamics.txt" \
       -f null -
```

### Volume Envelope Visualization
```bash
# Visual representation of loudness over time
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "showvolume=w=1280:h=720:b=4:f=0.5" \
       -t 120 ~/Projects/nlsrecords-executive-portfolio/analysis/interstellar_volume_envelope.mp4
```

---

## 6. Music Theory Mapping

### Interval Analysis
```python
#!/usr/bin/env python3
# interstellar_intervals.py - Analyze harmonic intervals

import numpy as np

class IntervalAnalyzer:
    """Analyze melodic and harmonic intervals"""
    
    def __init__(self):
        self.interval_names = {
            0: 'Unison', 1: 'Minor 2nd', 2: 'Major 2nd',
            3: 'Minor 3rd', 4: 'Major 3rd', 5: 'Perfect 4th',
            6: 'Tritone', 7: 'Perfect 5th', 8: 'Minor 6th',
            9: 'Major 6th', 10: 'Minor 7th', 11: 'Major 7th'
        }
    
    def analyze_intervals(self, pitch_histogram):
        """Analyze interval relationships in pitch content"""
        active_pitches = np.where(pitch_histogram > 0.05)[0]
        
        intervals = []
        for i, p1 in enumerate(active_pitches):
            for p2 in active_pitches[i+1:]:
                interval = (p2 - p1) % 12
                intervals.append({
                    'interval': interval,
                    'name': self.interval_names[interval],
                    'strength': float(pitch_histogram[p1] * pitch_histogram[p2])
                })
        
        return sorted(intervals, key=lambda x: x['strength'], reverse=True)
    
    def detect_chord_type(self, pitch_histogram):
        """Detect chord types (major, minor, diminished, augmented)"""
        active_pitches = np.where(pitch_histogram > 0.1)[0]
        
        if len(active_pitches) < 3:
            return None
        
        # Check for common chord patterns
        intervals = [(active_pitches[i+1] - active_pitches[i]) % 12 
                     for i in range(len(active_pitches)-1)]
        
        chord_patterns = {
            'major': [4, 3],      # Major 3rd + Minor 3rd
            'minor': [3, 4],      # Minor 3rd + Major 3rd
            'diminished': [3, 3], # Minor 3rd + Minor 3rd
            'augmented': [4, 4]   # Major 3rd + Major 3rd
        }
        
        for chord_name, pattern in chord_patterns.items():
            if len(intervals) >= len(pattern):
                if intervals[:len(pattern)] == pattern:
                    return chord_name
        
        return 'unknown'

print("\n=== Interval & Chord Analysis ===")
# This would integrate with tonal analysis results
```

---

## 7. Comprehensive AOA Music Theory Report

### Generate Complete Analysis
```bash
#!/bin/bash
# interstellar_complete_analysis.sh

ANALYSIS_DIR=~/Projects/nlsrecords-executive-portfolio/analysis
mkdir -p $ANALYSIS_DIR

echo "=== Interstellar Soundtrack - Complete Music Theory Analysis ==="
echo "Duration: 60 minutes"
echo ""

# 1. Tonal analysis
echo "[1/7] Running tonal analysis..."
python3 interstellar_tonality.py

# 2. Rhythmic analysis
echo "[2/7] Running rhythmic analysis..."
python3 interstellar_rhythm.py

# 3. Spectral evolution
echo "[3/7] Generating spectral evolution (first 3 minutes)..."
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "showspectrum=s=1920x1080:slide=scroll:color=intensity:scale=log" \
       -t 180 $ANALYSIS_DIR/interstellar_spectral.mp4

# 4. Phase correlation
echo "[4/7] Analyzing phase correlation (first 2 minutes)..."
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "aphasemeter=video=1:s=1280x720" \
       -t 120 $ANALYSIS_DIR/interstellar_phase.mp4

# 5. Vectorscope
echo "[5/7] Generating stereo vectorscope (first 2 minutes)..."
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "avectorscope=s=1024x1024:zoom=1.5" \
       -t 120 $ANALYSIS_DIR/interstellar_vectorscope.mp4

# 6. Dynamic range
echo "[6/7] Analyzing dynamic range..."
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -af "astats=metadata=1:reset=1000,ametadata=print:file=$ANALYSIS_DIR/interstellar_dynamics.txt" \
       -f null -

# 7. Pitch spectrum
echo "[7/7] Generating pitch spectrum..."
ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -vn -filter_complex "showfreqs=mode=line:ascale=log:fscale=log:s=1920x1080" \
       -t 60 $ANALYSIS_DIR/interstellar_pitch_spectrum.mp4

echo ""
echo "=== Analysis Complete ==="
echo "Results in: $ANALYSIS_DIR"
```

---

## 8. AOA Integration Points

### Comparative Analysis Setup
```bash
# Compare Interstellar with other AOA sources
# Example: Interstellar vs time.mp3 vs DETEC-R

ffmpeg -i /Users/nonlineari/Movies/interstaller.mp4 \
       -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "\
           [0:a]aformat=channel_layouts=mono,showfreqs=s=1920x360:colors=red[interstellar]; \
           [1:a]aformat=channel_layouts=mono,showfreqs=s=1920x360:colors=blue[time]; \
           [2:a]aformat=channel_layouts=mono,showfreqs=s=1920x360:colors=green[detecr]; \
           [interstellar][time][detecr]vstack=inputs=3[out]" \
       -map "[out]" -t 60 \
       ~/Projects/nlsrecords-executive-portfolio/analysis/aoa_three_way_comparison.mp4
```

---

## Music Theory Observations

### Expected Characteristics (Based on Cinematic Soundtrack)
```
Harmonic Structure:
- Likely modal or ambiguous tonality
- Emphasis on perfect intervals (4ths, 5ths)
- Possible use of suspended harmonies
- Drone/pedal points for tension

Rhythmic Features:
- Tempo: Likely 60-90 BPM (cinematic pacing)
- Metric: 4/4 or 6/8 time signatures
- Polyrhythmic layering possible
- Long note values for emotional impact

Spatial Organization:
- Wide stereo field for orchestral depth
- Center-focused for narrative elements
- Dynamic spatial movement for dramatic effect

Spectral Content:
- Low-frequency emphasis (sub-bass, strings)
- High-frequency brilliance (strings, brass)
- Dynamic spectral evolution
- Emphasis on harmonic overtones

Dynamic Range:
- Wide dynamic range (ppp to fff)
- Crescendo/diminuendo structures
- Sudden dynamic shifts for drama
- Long sustained passages
```

---

## Summary: AOA Music Theory Analysis

### Analysis Layers
1. **Harmonic Layer**: Pitch classes, tonality, chord progressions
2. **Temporal Layer**: Tempo, rhythm, metric structure
3. **Spatial Layer**: Stereo field, phase correlation
4. **Spectral Layer**: Timbre evolution, brightness
5. **Dynamic Layer**: Loudness contour, expression

### Output Files
```
analysis/
├── interstellar_tonal_analysis.json
├── interstellar_rhythm_analysis.json
├── interstellar_spectral.mp4
├── interstellar_phase.mp4
├── interstellar_vectorscope.mp4
├── interstellar_dynamics.txt
├── interstellar_pitch_spectrum.mp4
└── aoa_three_way_comparison.mp4
```

### Integration with AOA Framework
- Use as reference layer in multi-source mixes
- Compare tonal/rhythmic structures across sources
- Apply cinematic pacing to experimental compositions
- Extract temporal portals aligned with musical phrases

---

**Source**: `/Users/nonlineari/Movies/interstaller.mp4`  
**Duration**: 60:00 (3600 seconds)  
**Analysis Type**: Real-Time Systematic Music Theory  
**Framework**: Audio-on-Audio (AOA)  
**Date**: January 8, 2026  
**License**: MIT
