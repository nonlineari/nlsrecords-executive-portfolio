# Exponential Uncertainty Theory for Live Audio Analysis

## Theoretical Framework
Using ffmpeg's analytical libraries to implement exponential decay/growth models for measuring uncertainty in real-time audio streams.

---

## Mathematical Foundation

### Uncertainty Principle for Audio
```
U(t) = σ(amplitude) × σ(frequency) ≥ h/4π

Where:
- U(t) = Uncertainty measure at time t
- σ(amplitude) = Standard deviation of amplitude
- σ(frequency) = Standard deviation of frequency
- h = Planck-like constant for audio (1/sample_rate)
```

### Exponential Decay Model
```
I(t) = I₀ × e^(-λt) + N(t)

Where:
- I(t) = Information certainty at time t
- I₀ = Initial information state
- λ = Decay constant (uncertainty rate)
- N(t) = Noise/entropy function
```

---

## 1. Exponential Entropy Analysis

### Real-Time Entropy Measurement
```bash
# Calculate Shannon entropy with exponential weighting
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]astats=metadata=1:measure_overall=Entropy:measure_perchannel=Dynamic_range,\
                        ametadata=print:key=lavfi.astats.Overall.Entropy:file=~/Projects/nlsrecords-executive-portfolio/analysis/live_entropy.txt[live]; \
                        [1:a]astats=metadata=1:measure_overall=Entropy[ref1]; \
                        [2:a]astats=metadata=1:measure_overall=Entropy[ref2]; \
                        [live][ref1][ref2]amix=inputs=3:weights='1 0.5*exp(-0.1*t) 0.5*exp(-0.1*t)'" \
       -f null -
```

### Exponential Decay Filter
```bash
# Apply exponential decay to uncertainty over time
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -af "afftfilt=real='re*exp(-0.01*t)':imag='im*exp(-0.01*t)',\
            astats=metadata=1,\
            ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/exponential_decay.txt" \
       -f null -
```

---

## 2. Uncertainty Quantification via FFT

### Spectral Uncertainty Formula
```bash
# Measure frequency uncertainty using Heisenberg-like principle
ffmpeg -f avfoundation -i ":0" \
       -filter_complex "afftfilt=real='st(0,hypot(re,im)); \
                                      st(1,atan2(im,re)); \
                                      st(2,ld(0)*exp(-abs(ld(1))*0.1)); \
                                      ld(2)*cos(ld(1))': \
                        imag='ld(2)*sin(ld(1))',\
                        astats=metadata=1:measure_overall=RMS_level:measure_perchannel=Crest_factor,\
                        ametadata=print:file=~/Projects/nlsrecords-executive-portfolio/analysis/uncertainty_spectrum.txt" \
       -f null -
```

### Dynamic Uncertainty Threshold
```bash
# Adaptive threshold based on exponential uncertainty
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]amerge=inputs=2,\
                        afftfilt=real='hypot(re,im)*(1-exp(-0.05*t))':imag='0',\
                        astats=metadata=1:measure_overall=variance" \
       -f null -
```

---

## 3. Live Uncertainty Analyzer (Real-Time)

### Interactive Uncertainty Monitor
```bash
# Real-time uncertainty visualization with exponential weighting
ffmpeg -f avfoundation -i ":0" \
       -i /Users/nonlineari/Music/time.mp3 \
       -filter_complex "[0:a]asplit=3[a1][a2][a3]; \
                        [1:a]asplit=3[b1][b2][b3]; \
                        [a1]showfreqs=mode=line:s=640x240:colors=green:fscale=log[live_freq]; \
                        [b1]showfreqs=mode=line:s=640x240:colors=blue:fscale=log[ref_freq]; \
                        [a2][b2]amerge=inputs=2,aphasemeter=video=1:s=640x240[phase]; \
                        [a3]avectorscope=s=640x240:zoom=1.5:draw=line[vector]; \
                        [live_freq][ref_freq]vstack[freqs]; \
                        [phase][vector]vstack[analysis]; \
                        [freqs][analysis]hstack[out]" \
       -map "[out]" \
       -f sdl "Uncertainty Monitor"
```

### Exponential Smoothing Filter
```bash
# Apply exponential moving average for uncertainty reduction
ffmpeg -f avfoundation -i ":0" \
       -af "afftfilt=real='st(0,re); \
                          st(1,if(eq(t,0),0,ld(1))); \
                          st(1,0.9*ld(1)+0.1*ld(0)); \
                          ld(1)': \
            imag='st(0,im); \
                  st(2,if(eq(t,0),0,ld(2))); \
                  st(2,0.9*ld(2)+0.1*ld(0)); \
                  ld(2)'" \
       ~/Projects/nlsrecords-executive-portfolio/analysis/exponential_smooth.wav
```

---

## 4. Python: Exponential Uncertainty Calculator

### Uncertainty Theory Implementation
```python
#!/usr/bin/env python3
# exponential_uncertainty.py - Calculate uncertainty metrics with exponential theory

import numpy as np
import subprocess
from scipy.signal import spectrogram
from pathlib import Path
import json

class ExponentialUncertainty:
    def __init__(self, decay_constant=0.1):
        self.lambda_ = decay_constant
        self.h = 1 / 44100  # Planck-like constant for 44.1kHz
        
    def load_audio_stream(self, source):
        """Load audio via ffmpeg"""
        cmd = [
            'ffmpeg', '-i', source,
            '-ar', '44100', '-ac', '1',
            '-f', 'f32le', '-t', '60', '-'
        ]
        result = subprocess.run(cmd, capture_output=True)
        return np.frombuffer(result.stdout, dtype=np.float32)
    
    def temporal_uncertainty(self, audio_data, window_size=2048):
        """Calculate time-domain uncertainty using exponential model"""
        n_windows = len(audio_data) // window_size
        uncertainties = []
        
        for i in range(n_windows):
            start = i * window_size
            end = start + window_size
            window = audio_data[start:end]
            
            # Time variable for exponential
            t = i * window_size / 44100
            
            # Standard deviation (amplitude uncertainty)
            sigma_amp = np.std(window)
            
            # Exponential decay factor
            decay = np.exp(-self.lambda_ * t)
            
            # Uncertainty formula with exponential
            U_t = sigma_amp * decay
            
            uncertainties.append({
                'time': t,
                'uncertainty': float(U_t),
                'sigma_amplitude': float(sigma_amp),
                'decay_factor': float(decay)
            })
        
        return uncertainties
    
    def spectral_uncertainty(self, audio_data):
        """Calculate frequency-domain uncertainty"""
        f, t, Sxx = spectrogram(audio_data, fs=44100, nperseg=2048)
        
        uncertainties = []
        for i in range(Sxx.shape[1]):
            # Spectral variance (frequency uncertainty)
            spectrum = Sxx[:, i]
            
            # Weighted mean frequency
            mean_freq = np.average(f, weights=spectrum)
            
            # Frequency standard deviation
            sigma_freq = np.sqrt(np.average((f - mean_freq)**2, weights=spectrum))
            
            # Time for exponential
            time = t[i]
            
            # Exponential growth of uncertainty
            growth = 1 - np.exp(-self.lambda_ * time)
            
            # Heisenberg-like uncertainty relation
            U_f = sigma_freq * growth * self.h
            
            uncertainties.append({
                'time': float(time),
                'spectral_uncertainty': float(U_f),
                'mean_frequency': float(mean_freq),
                'sigma_frequency': float(sigma_freq),
                'growth_factor': float(growth)
            })
        
        return uncertainties
    
    def comparative_uncertainty(self, audio1, audio2):
        """Compare uncertainty between two sources"""
        # Ensure same length
        min_len = min(len(audio1), len(audio2))
        audio1 = audio1[:min_len]
        audio2 = audio2[:min_len]
        
        # Difference signal
        diff = audio1 - audio2
        
        # RMS of difference with exponential weighting
        window_size = 44100  # 1 second windows
        n_windows = len(diff) // window_size
        
        comparative = []
        for i in range(n_windows):
            start = i * window_size
            end = start + window_size
            window = diff[start:end]
            
            t = i
            
            # RMS uncertainty
            rms = np.sqrt(np.mean(window**2))
            
            # Exponential weighting
            weight = np.exp(-self.lambda_ * t)
            
            # Weighted uncertainty
            U_comp = rms * (1 + weight)
            
            comparative.append({
                'time': float(t),
                'comparative_uncertainty': float(U_comp),
                'rms_difference': float(rms),
                'exponential_weight': float(weight)
            })
        
        return comparative
    
    def information_entropy(self, audio_data, window_size=2048):
        """Calculate Shannon entropy with exponential decay"""
        n_windows = len(audio_data) // window_size
        entropies = []
        
        for i in range(n_windows):
            start = i * window_size
            end = start + window_size
            window = audio_data[start:end]
            
            # Normalize to probability distribution
            hist, _ = np.histogram(window, bins=256, density=True)
            hist = hist[hist > 0]  # Remove zeros
            
            # Shannon entropy
            H = -np.sum(hist * np.log2(hist))
            
            t = i * window_size / 44100
            
            # Information certainty (inverse of entropy with exponential)
            I = (8 - H) * np.exp(-self.lambda_ * t)  # Max entropy = 8 bits
            
            entropies.append({
                'time': t,
                'entropy': float(H),
                'information_certainty': float(I),
                'decay_factor': float(np.exp(-self.lambda_ * t))
            })
        
        return entropies

# Main analysis
print("=== Exponential Uncertainty Analysis ===\n")

analyzer = ExponentialUncertainty(decay_constant=0.05)

# Load audio files
print("Loading audio sources...")
audio1 = analyzer.load_audio_stream("/Users/nonlineari/Music/time.mp3")
audio2 = analyzer.load_audio_stream("/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav")

# Temporal uncertainty
print("Computing temporal uncertainty...")
temporal1 = analyzer.temporal_uncertainty(audio1)
temporal2 = analyzer.temporal_uncertainty(audio2)

# Spectral uncertainty
print("Computing spectral uncertainty...")
spectral1 = analyzer.spectral_uncertainty(audio1)
spectral2 = analyzer.spectral_uncertainty(audio2)

# Comparative uncertainty
print("Computing comparative uncertainty...")
comparative = analyzer.comparative_uncertainty(audio1, audio2)

# Information entropy
print("Computing information entropy...")
entropy1 = analyzer.information_entropy(audio1)
entropy2 = analyzer.information_entropy(audio2)

# Aggregate statistics
avg_temporal_u1 = np.mean([u['uncertainty'] for u in temporal1])
avg_temporal_u2 = np.mean([u['uncertainty'] for u in temporal2])
avg_spectral_u1 = np.mean([u['spectral_uncertainty'] for u in spectral1])
avg_spectral_u2 = np.mean([u['spectral_uncertainty'] for u in spectral2])
avg_comparative = np.mean([c['comparative_uncertainty'] for c in comparative])

# Export results
output = {
    'parameters': {
        'decay_constant': analyzer.lambda_,
        'planck_constant': analyzer.h,
        'sample_rate': 44100
    },
    'statistics': {
        'time_mp3': {
            'avg_temporal_uncertainty': float(avg_temporal_u1),
            'avg_spectral_uncertainty': float(avg_spectral_u1),
            'avg_entropy': float(np.mean([e['entropy'] for e in entropy1]))
        },
        'detecr_wav': {
            'avg_temporal_uncertainty': float(avg_temporal_u2),
            'avg_spectral_uncertainty': float(avg_spectral_u2),
            'avg_entropy': float(np.mean([e['entropy'] for e in entropy2]))
        },
        'comparative': {
            'avg_uncertainty': float(avg_comparative)
        }
    },
    'temporal_uncertainty': {
        'time_mp3': temporal1[:100],  # First 100 samples
        'detecr_wav': temporal2[:100]
    },
    'spectral_uncertainty': {
        'time_mp3': spectral1[:100],
        'detecr_wav': spectral2[:100]
    },
    'comparative_uncertainty': comparative,
    'entropy': {
        'time_mp3': entropy1[:100],
        'detecr_wav': entropy2[:100]
    }
}

output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/exponential_uncertainty.json'
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"\n=== Results Summary ===")
print(f"Time.mp3:")
print(f"  Temporal Uncertainty: {avg_temporal_u1:.6f}")
print(f"  Spectral Uncertainty: {avg_spectral_u1:.8f}")
print(f"\nDETEC-R WAV:")
print(f"  Temporal Uncertainty: {avg_temporal_u2:.6f}")
print(f"  Spectral Uncertainty: {avg_spectral_u2:.8f}")
print(f"\nComparative Uncertainty: {avg_comparative:.6f}")
print(f"\nResults saved to: {output_path}")
```

---

## 5. Live Exponential Uncertainty Monitor

### Real-Time Uncertainty Stream
```bash
# Live monitoring with exponential uncertainty visualization
ffmpeg -f avfoundation -i ":0" \
       -filter_complex "asplit=4[a1][a2][a3][a4]; \
                        [a1]afftfilt=real='re*exp(-0.05*t)':imag='im*exp(-0.05*t)',\
                            showfreqs=mode=line:s=640x180:colors=red[decay]; \
                        [a2]afftfilt=real='re*(1-exp(-0.05*t))':imag='im*(1-exp(-0.05*t))',\
                            showfreqs=mode=line:s=640x180:colors=green[growth]; \
                        [a3]showwaves=s=640x180:mode=cline:colors=blue[wave]; \
                        [a4]astats=metadata=1:reset=1,\
                            ametadata=mode=print:key=lavfi.astats.Overall.RMS_level,\
                            showvolume=w=640:h=180:dm=0[volume]; \
                        [decay][growth][wave][volume]vstack=inputs=4[out]" \
       -map "[out]" \
       -f sdl "Exponential Uncertainty Monitor"
```

---

## 6. Uncertainty-Weighted Mixing

### Adaptive Mix Based on Uncertainty
```bash
# Mix with exponential uncertainty weighting
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]volume='exp(-0.02*t)'[a1]; \
                        [1:a]volume='1-exp(-0.02*t)'[a2]; \
                        [a1][a2]amix=inputs=2:duration=longest:weights='1 1'" \
       -c:a flac ~/Projects/nlsrecords-executive-portfolio/renders/uncertainty_weighted_mix.flac
```

### Crossfade with Exponential Uncertainty
```bash
# Uncertainty-driven crossfade
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a][1:a]acrossfade=d=10:c1=exp:c2=exp,\
                        volume='1+0.2*sin(2*PI*t)*exp(-0.01*t)'" \
       -c:a flac ~/Projects/nlsrecords-executive-portfolio/renders/exponential_crossfade.flac
```

---

## 7. Uncertainty State Machine

### Discrete State Transitions
```bash
# State machine based on uncertainty thresholds
ffmpeg -f avfoundation -i ":0" \
       -filter_complex "astats=metadata=1:reset=100:measure_overall=RMS_level,\
                        aselect='gt(metadata.lavfi.astats.Overall.RMS_level,-20)*exp(-0.01*t)',\
                        volume='if(gt(metadata.lavfi.astats.Overall.RMS_level,-20), \
                                   1, \
                                   0.1*exp(0.05*t))'" \
       ~/Projects/nlsrecords-executive-portfolio/analysis/uncertainty_states.wav
```

---

## 8. Theoretical Equations (LaTeX Style)

### Core Formulas
```
1. Temporal Uncertainty:
   U_t(t) = σ_A(t) · e^(-λt)
   
2. Spectral Uncertainty:
   U_f(t) = σ_F(t) · (1 - e^(-λt)) · h
   
3. Information Decay:
   I(t) = I_0 · e^(-λt) + H(t)
   
4. Comparative Uncertainty:
   U_c(t) = RMS(x_1(t) - x_2(t)) · (1 + e^(-λt))
   
5. Uncertainty Principle:
   U_t · U_f ≥ h/4π
   
6. Exponential Smoothing:
   S_t = α·X_t + (1-α)·S_{t-1}
   where α = 1 - e^(-λ)
```

---

## 9. Visualization Scripts

### Generate Uncertainty Plots
```python
#!/usr/bin/env python3
# plot_uncertainty.py - Visualize exponential uncertainty

import matplotlib.pyplot as plt
import numpy as np
import json
from pathlib import Path

# Load data
data_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/exponential_uncertainty.json'
with open(data_path) as f:
    data = json.load(f)

# Extract temporal uncertainty
time1 = [u['time'] for u in data['temporal_uncertainty']['time_mp3']]
unc1 = [u['uncertainty'] for u in data['temporal_uncertainty']['time_mp3']]
time2 = [u['time'] for u in data['temporal_uncertainty']['detecr_wav']]
unc2 = [u['uncertainty'] for u in data['temporal_uncertainty']['detecr_wav']]

# Plot
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))

# Temporal uncertainty
ax1.plot(time1, unc1, 'b-', label='time.mp3', alpha=0.7)
ax1.plot(time2, unc2, 'r-', label='DETEC-R', alpha=0.7)
ax1.set_xlabel('Time (s)')
ax1.set_ylabel('Uncertainty')
ax1.set_title('Temporal Uncertainty with Exponential Decay')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Spectral uncertainty
spec_time1 = [u['time'] for u in data['spectral_uncertainty']['time_mp3']]
spec_unc1 = [u['spectral_uncertainty'] for u in data['spectral_uncertainty']['time_mp3']]
spec_time2 = [u['time'] for u in data['spectral_uncertainty']['detecr_wav']]
spec_unc2 = [u['spectral_uncertainty'] for u in data['spectral_uncertainty']['detecr_wav']]

ax2.plot(spec_time1, spec_unc1, 'b-', label='time.mp3', alpha=0.7)
ax2.plot(spec_time2, spec_unc2, 'r-', label='DETEC-R', alpha=0.7)
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Spectral Uncertainty')
ax2.set_title('Spectral Uncertainty with Exponential Growth')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Comparative uncertainty
comp_time = [c['time'] for c in data['comparative_uncertainty']]
comp_unc = [c['comparative_uncertainty'] for c in data['comparative_uncertainty']]

ax3.plot(comp_time, comp_unc, 'g-', linewidth=2, alpha=0.7)
ax3.set_xlabel('Time (s)')
ax3.set_ylabel('Comparative Uncertainty')
ax3.set_title('Comparative Uncertainty Between Sources')
ax3.grid(True, alpha=0.3)

plt.tight_layout()
output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/uncertainty_plots.png'
plt.savefig(output_path, dpi=300)
print(f"Plots saved to: {output_path}")
```

---

## 10. Complete Uncertainty Analysis Pipeline

### Master Script
```bash
#!/bin/bash
# uncertainty_pipeline.sh - Complete exponential uncertainty analysis

ANALYSIS_DIR=~/Projects/nlsrecords-executive-portfolio/analysis
mkdir -p $ANALYSIS_DIR

echo "=== Exponential Uncertainty Pipeline ==="

# 1. Python analysis
echo "[1/4] Running exponential uncertainty calculation..."
python3 exponential_uncertainty.py

# 2. Live monitor (background)
echo "[2/4] Starting live uncertainty monitor..."
# (Run this manually in separate terminal)

# 3. Generate uncertainty-weighted mix
echo "[3/4] Creating uncertainty-weighted mix..."
ffmpeg -i /Users/nonlineari/Music/time.mp3 \
       -i "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav" \
       -filter_complex "[0:a]volume='exp(-0.02*t)'[a1]; \
                        [1:a]volume='1-exp(-0.02*t)'[a2]; \
                        [a1][a2]amix=inputs=2:duration=longest" \
       -c:a flac $ANALYSIS_DIR/../renders/uncertainty_mix.flac

# 4. Visualization
echo "[4/4] Generating uncertainty plots..."
python3 plot_uncertainty.py

echo "=== Pipeline Complete ==="
echo "Results in: $ANALYSIS_DIR"
```

---

## Summary: Exponential Uncertainty Theory

### Key Principles
1. **Temporal Decay**: Uncertainty decreases exponentially over time (e^(-λt))
2. **Spectral Growth**: Frequency uncertainty grows exponentially (1-e^(-λt))
3. **Information Entropy**: Certainty decays as Shannon entropy increases
4. **Comparative Metrics**: Weighted difference between sources
5. **Heisenberg-like**: Time-frequency uncertainty relation (U_t × U_f ≥ h/4π)

### Applications
- Adaptive mixing based on uncertainty states
- Real-time confidence monitoring
- Information-theoretic audio analysis
- Exponential smoothing and filtering
- State machine transitions driven by uncertainty thresholds

---

**License**: MIT  
**Project**: NLS Records / Audio on Audio Series  
**Theory**: Exponential Uncertainty in Audio Domain  
**Date**: January 8, 2026
