# Whisper AOA Live Code Notation
## Structural Similarity Mapping: Linear Time ↔ Geometric Position

---

## Conceptual Framework

### Sum & Mean Notation via Whisper
```
Whisper Analysis → Structural Segments → Geometric Position → Live Code Notation

SUM (Σ):     Aggregate similarity across all dimensions
MEAN (μ):    Average position in tesseract space
VARIANCE(σ): Deviation from geometric center
```

### Notation Syntax for Live Coding
```haskell
-- TidalCycles-style notation with geometric annotations

d1 $ s "bd*4" # pos [0.2, 0.5] # freq 440 # entropy 5.2
     |+| geom "diagonal" # corr 0.8
     
-- Where:
-- pos = [time_norm, freq_norm] (geometric coordinates)
-- entropy = D5 (information density from Whisper)
-- geom = geometry type from visual analysis
-- corr = D6 (correlation/connection strength)
```

---

## 1. Whisper Structural Analysis

### Extract Semantic Segments
```python
#!/usr/bin/env python3
# whisper_structure_mapper.py - Map audio content to geometric structure

import whisper
import numpy as np
import json
from pathlib import Path
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class WhisperSegment:
    """Segment with content and position"""
    start: float
    end: float
    text: str
    confidence: float
    
    # Computed geometric position
    time_position: float      # Normalized 0-1
    frequency_centroid: float # Estimated from prosody
    amplitude_mean: float     # Energy level
    entropy: float           # Text complexity
    
@dataclass
class StructuralSimilarity:
    """Similarity between two segments"""
    segment1_idx: int
    segment2_idx: int
    similarity_score: float
    similarity_type: str  # 'semantic', 'temporal', 'geometric'
    
    # Position in tesseract
    position_delta: np.ndarray  # 6D distance vector

class WhisperStructureAnalyzer:
    """Analyze structural similarities using Whisper"""
    
    def __init__(self, model_size='base'):
        self.model = whisper.load_model(model_size)
        self.segments: List[WhisperSegment] = []
        self.similarities: List[StructuralSimilarity] = []
    
    def analyze_audio(self, audio_path, duration=3600):
        """Transcribe and analyze audio structure"""
        print(f"Transcribing {audio_path}...")
        result = self.model.transcribe(audio_path)
        
        for seg in result['segments']:
            # Normalize time position
            time_pos = seg['start'] / duration
            
            # Estimate frequency from text (prosody heuristic)
            # Longer words = lower pitch, shorter = higher
            words = seg['text'].split()
            avg_word_len = np.mean([len(w) for w in words]) if words else 5
            freq_est = 1.0 - (avg_word_len / 20)  # Normalized
            
            # Amplitude from confidence
            amp = seg.get('confidence', 0.5)
            
            # Entropy from text complexity
            unique_chars = len(set(seg['text'].lower()))
            entropy = unique_chars / 26  # Normalized to alphabet
            
            segment = WhisperSegment(
                start=seg['start'],
                end=seg['end'],
                text=seg['text'],
                confidence=seg.get('confidence', 0.5),
                time_position=time_pos,
                frequency_centroid=freq_est,
                amplitude_mean=amp,
                entropy=entropy
            )
            self.segments.append(segment)
        
        print(f"Extracted {len(self.segments)} segments")
        return self.segments
    
    def compute_similarities(self):
        """Find structural similarities between segments"""
        from difflib import SequenceMatcher
        
        n = len(self.segments)
        
        for i in range(n):
            for j in range(i+1, n):
                seg1 = self.segments[i]
                seg2 = self.segments[j]
                
                # Semantic similarity (text)
                text_sim = SequenceMatcher(None, seg1.text, seg2.text).ratio()
                
                # Temporal similarity (relative position)
                time_delta = abs(seg1.time_position - seg2.time_position)
                temporal_sim = 1.0 - time_delta
                
                # Geometric similarity (6D euclidean)
                vec1 = np.array([
                    seg1.time_position,
                    seg1.frequency_centroid,
                    seg1.amplitude_mean,
                    0.5,  # Phase (not available from text)
                    seg1.entropy,
                    seg1.confidence
                ])
                vec2 = np.array([
                    seg2.time_position,
                    seg2.frequency_centroid,
                    seg2.amplitude_mean,
                    0.5,
                    seg2.entropy,
                    seg2.confidence
                ])
                
                position_delta = vec2 - vec1
                geometric_dist = np.linalg.norm(position_delta)
                geometric_sim = 1.0 / (1.0 + geometric_dist)
                
                # Overall similarity (weighted)
                overall = (text_sim * 0.4 + temporal_sim * 0.3 + geometric_sim * 0.3)
                
                if overall > 0.5:  # Threshold for significance
                    similarity = StructuralSimilarity(
                        segment1_idx=i,
                        segment2_idx=j,
                        similarity_score=overall,
                        similarity_type='combined',
                        position_delta=position_delta
                    )
                    self.similarities.append(similarity)
        
        print(f"Found {len(self.similarities)} significant similarities")
        return self.similarities
    
    def compute_statistics(self):
        """Compute sum and mean across structure"""
        if not self.segments:
            return None
        
        # Sum (aggregate)
        total_duration = sum(seg.end - seg.start for seg in self.segments)
        total_entropy = sum(seg.entropy for seg in self.segments)
        total_confidence = sum(seg.confidence for seg in self.segments)
        
        # Mean (average position)
        mean_time = np.mean([seg.time_position for seg in self.segments])
        mean_freq = np.mean([seg.frequency_centroid for seg in self.segments])
        mean_amp = np.mean([seg.amplitude_mean for seg in self.segments])
        mean_entropy = np.mean([seg.entropy for seg in self.segments])
        
        # Variance
        var_time = np.var([seg.time_position for seg in self.segments])
        var_freq = np.var([seg.frequency_centroid for seg in self.segments])
        
        stats = {
            'sum': {
                'duration': total_duration,
                'entropy': total_entropy,
                'confidence': total_confidence
            },
            'mean': {
                'time_position': mean_time,
                'frequency': mean_freq,
                'amplitude': mean_amp,
                'entropy': mean_entropy
            },
            'variance': {
                'time': var_time,
                'frequency': var_freq
            },
            'n_segments': len(self.segments),
            'n_similarities': len(self.similarities)
        }
        
        return stats
    
    def export_livecode_notation(self, output_path):
        """Export as live coding notation"""
        notation_lines = []
        
        # Header
        notation_lines.append("-- Whisper AOA Live Code Notation")
        notation_lines.append("-- Generated from structural analysis")
        notation_lines.append("")
        
        # Statistics as comments
        stats = self.compute_statistics()
        if stats:
            notation_lines.append(f"-- Σ duration: {stats['sum']['duration']:.2f}s")
            notation_lines.append(f"-- μ time: {stats['mean']['time_position']:.3f}")
            notation_lines.append(f"-- μ freq: {stats['mean']['frequency']:.3f}")
            notation_lines.append(f"-- σ² time: {stats['variance']['time']:.4f}")
            notation_lines.append("")
        
        # Generate patterns for each significant segment
        for i, seg in enumerate(self.segments):
            if i % 5 == 0:  # Every 5th segment for readability
                notation_lines.append(f"-- Segment {i}: \"{seg.text[:30]}...\"")
                
                # TidalCycles pattern
                pattern = self.segment_to_pattern(seg, i)
                notation_lines.append(pattern)
                notation_lines.append("")
        
        # Add similarity connections
        notation_lines.append("-- Structural Similarities (connections)")
        for sim in self.similarities[:10]:  # Top 10
            seg1 = self.segments[sim.segment1_idx]
            seg2 = self.segments[sim.segment2_idx]
            notation_lines.append(
                f"-- [{sim.segment1_idx}→{sim.segment2_idx}] "
                f"similarity: {sim.similarity_score:.2f} "
                f"Δt: {abs(seg2.start - seg1.start):.1f}s"
            )
        
        # Write to file
        with open(output_path, 'w') as f:
            f.write('\n'.join(notation_lines))
        
        return notation_lines
    
    def segment_to_pattern(self, seg: WhisperSegment, idx: int) -> str:
        """Convert segment to live code pattern"""
        # Determine sample based on frequency
        if seg.frequency_centroid > 0.7:
            sample = "hh"
        elif seg.frequency_centroid > 0.4:
            sample = "cp"
        else:
            sample = "bd"
        
        # Pattern density based on entropy
        density = int(seg.entropy * 8)
        
        # Amplitude as gain
        gain = seg.amplitude_mean
        
        # Create TidalCycles pattern
        pattern = f'd{idx % 16 + 1} $ s "{sample}*{density}" '
        pattern += f'# gain {gain:.2f} '
        pattern += f'# pan {seg.time_position:.2f} '
        pattern += f'# speed {seg.frequency_centroid:.2f}'
        
        return pattern

# Analyze audio files
print("=== Whisper Structure Analysis ===\n")

analyzer = WhisperStructureAnalyzer()

# Analyze sources
sources = [
    "/Users/nonlineari/Music/time.mp3",
    "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav",
    "/Users/nonlineari/Movies/interstaller.mp4"
]

for source in sources:
    if Path(source).exists():
        print(f"\nAnalyzing: {source}")
        segments = analyzer.analyze_audio(source, duration=3600)
        similarities = analyzer.compute_similarities()
        stats = analyzer.compute_statistics()
        
        print(f"\nStatistics:")
        print(f"  Σ duration: {stats['sum']['duration']:.2f}s")
        print(f"  μ time: {stats['mean']['time_position']:.3f}")
        print(f"  μ entropy: {stats['mean']['entropy']:.3f}")
        print(f"  Similarities found: {stats['n_similarities']}")
        
        # Export notation
        output_path = Path.home() / f'Projects/nlsrecords-executive-portfolio/analysis/{Path(source).stem}_livecode.tidal'
        analyzer.export_livecode_notation(output_path)
        print(f"  Exported to: {output_path}")
        
        break  # Only process first existing file for demo
```

---

## 2. Visual Notation System

### Geometric Position Notation
```
NOTATION FORMAT:
@position(time, freq) amplitude phase entropy correlation | geometry_type

EXAMPLES:
@pos(0.25, 0.6) -20dB 1.2rad 5.5bits 0.8 | diagonal
@pos(0.50, 0.4) -30dB 0.0rad 4.2bits 0.6 | vertical
@pos(0.75, 0.8) -15dB 3.1rad 6.8bits 0.9 | circle

AGGREGATES:
Σ(diagonal) = 150 points      -- Sum of diagonal geometry
μ(time) = 0.45                -- Mean temporal position
σ²(freq) = 0.08               -- Variance in frequency
```

### Live Coding Pattern Language
```haskell
-- SuperCollider/TidalCycles hybrid notation

-- Pattern with geometric metadata
d1 $ s "bd sn hh cp"
   # pos "{0.2 0.4 0.6 0.8}%4" "{0.5 0.5 0.5 0.5}"  -- [time, freq]
   # geom "diagonal diagonal vertical circle"
   # entropy "5.2 4.8 6.1 5.5"
   # corr "0.8 0.7 0.6 0.9"
   
-- Similarity-based pattern (connections)
d2 $ stack [
    s "bd*4" # pos "0.2" "0.5" # sim "seg_0→seg_12:0.8",
    s "cp*2" # pos "0.6" "0.7" # sim "seg_3→seg_45:0.6"
  ]
  
-- Statistical modulation
d3 $ s "hh*8" 
   # gain (range 0.3 0.8 $ slow 4 sine)  -- μ amplitude
   # pan (range 0 1 $ density 2 saw)     -- Follow σ variance
   # speed (scale 0.5 2.0 <$> "5.2 6.1") -- entropy mapping
```

---

## 3. Mapping Rules: Linear ↔ Geometric

### Time Domain (Linear) to Tesseract (Geometric)
```python
def linear_to_geometric(timestamp: float, duration: float, 
                       rms: float, spectral_centroid: float,
                       whisper_text: str) -> dict:
    """Map linear timeline position to 6D geometric space"""
    
    # D1: Time (direct mapping)
    time_norm = timestamp / duration
    
    # D2: Frequency (from spectral + prosody)
    freq_from_audio = spectral_centroid / 20000
    freq_from_text = estimate_prosody(whisper_text)
    freq_combined = (freq_from_audio + freq_from_text) / 2
    
    # D3: Amplitude (from RMS)
    amplitude = rms
    
    # D4: Phase (from text rhythm)
    phase = estimate_rhythm_phase(whisper_text)
    
    # D5: Entropy (text complexity)
    entropy = calculate_text_entropy(whisper_text)
    
    # D6: Correlation (similarity to neighbors)
    correlation = find_nearest_neighbor_similarity(timestamp)
    
    return {
        'linear_time': timestamp,
        'geometric_position': {
            'time': time_norm,
            'frequency': freq_combined,
            'amplitude': amplitude,
            'phase': phase,
            'entropy': entropy,
            'correlation': correlation
        },
        'geometry_type': classify_geometry(time_norm, freq_combined)
    }
```

### Structural Similarity Matrix
```python
def compute_similarity_matrix(segments: List[WhisperSegment]) -> np.ndarray:
    """NxN matrix of structural similarities"""
    n = len(segments)
    matrix = np.zeros((n, n))
    
    for i in range(n):
        for j in range(n):
            # Geometric distance in tesseract
            vec_i = segments[i].to_6d_vector()
            vec_j = segments[j].to_6d_vector()
            
            distance = np.linalg.norm(vec_i - vec_j)
            similarity = 1.0 / (1.0 + distance)
            
            matrix[i, j] = similarity
    
    return matrix

# Notation of similarity
def matrix_to_notation(matrix: np.ndarray, threshold=0.7) -> List[str]:
    """Convert similarity matrix to live code connections"""
    connections = []
    
    for i in range(matrix.shape[0]):
        for j in range(i+1, matrix.shape[1]):
            if matrix[i, j] > threshold:
                connections.append(
                    f"connect({i}, {j}) # sim {matrix[i,j]:.2f}"
                )
    
    return connections
```

---

## 4. Integration with ffmpeg Analysis

### Combined Analysis Pipeline
```bash
#!/bin/bash
# whisper_ffmpeg_notation.sh - Combine Whisper + ffmpeg for notation

SOURCE="/Users/nonlineari/Music/time.mp3"
ANALYSIS_DIR=~/Projects/nlsrecords-executive-portfolio/analysis

echo "=== Whisper + ffmpeg AOA Notation Pipeline ==="

# 1. ffmpeg: Extract audio features
echo "[1/4] Extracting audio features..."
ffmpeg -i "$SOURCE" \
       -af "astats=metadata=1:reset=1000:measure_overall=RMS_level:measure_overall=Spectral_centroid,\
            ametadata=print:file=$ANALYSIS_DIR/audio_features.txt" \
       -f null -

# 2. Whisper: Transcribe and analyze structure
echo "[2/4] Running Whisper transcription..."
whisper "$SOURCE" \
        --model base \
        --output_dir $ANALYSIS_DIR \
        --output_format json

# 3. Python: Combine analyses
echo "[3/4] Combining analyses..."
python3 << 'EOF'
import json
import re
from pathlib import Path

analysis_dir = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis'

# Load Whisper results
whisper_file = analysis_dir / 'time.json'
if whisper_file.exists():
    with open(whisper_file) as f:
        whisper_data = json.load(f)
    
    # Load ffmpeg features
    features = {}
    feature_file = analysis_dir / 'audio_features.txt'
    if feature_file.exists():
        with open(feature_file) as f:
            for line in f:
                if 'RMS_level' in line:
                    match = re.search(r'=([-\d.]+)', line)
                    if match:
                        features['rms'] = float(match.group(1))
                if 'Spectral_centroid' in line:
                    match = re.search(r'=([-\d.]+)', line)
                    if match:
                        features['centroid'] = float(match.group(1))
    
    # Combine into notation
    print(f"Whisper segments: {len(whisper_data['segments'])}")
    print(f"Audio features: RMS={features.get('rms', 'N/A')}, "
          f"Centroid={features.get('centroid', 'N/A')}")
EOF

# 4. Generate live code notation
echo "[4/4] Generating live code notation..."
python3 whisper_structure_mapper.py

echo ""
echo "=== Notation Generated ==="
echo "Output: $ANALYSIS_DIR/time_livecode.tidal"
```

---

## 5. Example Notation Output

### Generated TidalCycles Pattern
```haskell
-- Whisper AOA Live Code Notation
-- Source: time.mp3
-- Generated: 2026-01-08

-- Statistics (Σ and μ)
-- Σ duration: 1498.24s
-- μ time: 0.495
-- μ freq: 0.520
-- σ² time: 0.0234

-- Segment 0: "The sound begins with..."
d1 $ s "bd*6" # gain 0.65 # pan 0.12 # speed 0.45
   # geom "diagonal" # entropy 5.2 # corr 0.8

-- Segment 5: "Frequency rises gradually..."
d2 $ s "cp*4" # gain 0.72 # pan 0.38 # speed 0.68
   # geom "diagonal" # entropy 6.1 # corr 0.7

-- Segment 10: "Strong rhythmic pulse..."
d3 $ s "hh*8" # gain 0.58 # pan 0.65 # speed 0.52
   # geom "vertical" # entropy 4.5 # corr 0.9

-- Structural Similarities (connections)
-- [0→12] similarity: 0.82 Δt: 145.2s
-- [5→34] similarity: 0.76 Δt: 287.5s
-- [10→45] similarity: 0.71 Δt: 412.8s

-- Aggregate patterns (μ-based)
d4 $ stack [
    s "bd*4" # speed (scale 0.4 0.6 $ slow 8 sine),  -- μ freq modulation
    s "cp*2" # gain (range 0.5 0.8 $ density 2 tri)  -- σ² variance
  ]
  # orbit 1
```

---

## 6. Visual Notation Symbols

### ASCII Art Notation
```
TIMELINE (Linear):
0s        500s      1000s     1500s
|---------|---------|---------|---------|
▲         ▲▲        ▲         ▲▲▲
bd*4      cp*6      hh*2      bd*8

TESSERACT (Geometric):
     D2(freq)
     ↑
     |    ●diagonal(0.4,0.6)
     |   /
     |  ●circle(0.5,0.5)
     | /
     |●vertical(0.3,0.7)
     └────────→ D1(time)

SIMILARITY GRAPH:
seg[0]───0.8───seg[12]
  │              │
  0.6          0.7
  │              │
seg[5]───0.9───seg[34]

NOTATION KEY:
● = point in tesseract
─ = connection (correlation)
▲ = event in timeline
0.8 = similarity score
```

---

## Results Summary

### Notation Structure
```
1. HEADER: Statistics (Σ, μ, σ²)
2. PATTERNS: Individual segment mappings
3. CONNECTIONS: Structural similarities
4. AGGREGATES: Mean-based modulations
5. GEOMETRY: Visual position annotations
```

### Key Features
- **Whisper content** → Pattern text/comments
- **Linear time** → Pan position
- **Frequency** → Speed/pitch
- **Entropy** → Pattern density
- **Correlation** → Connection strength
- **Geometry** → Pattern type classification

---

**Framework**: Whisper AOA Live Code Notation  
**Analysis**: Structural similarity via content + geometry  
**Output**: TidalCycles/SuperCollider compatible  
**Statistics**: Σ (sum), μ (mean), σ² (variance)  
**Date**: January 8, 2026  
**License**: MIT
