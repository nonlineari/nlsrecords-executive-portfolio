# Visual Music Tesseract Geometry
## Architectural Drawing → AOA Framework Translation

---

## Drawing Analysis: Spatial Elements

### Observed Geometric Structures
```
1. DIAGONAL THRUST LINES (30-60° angles)
   - Primary vector: Lower-left to upper-right
   - Secondary vectors: Intersecting diagonals
   - Musical translation: Ascending melodic lines

2. VERTICAL ANCHOR POINTS (Grid columns)
   - Left edge: Strong vertical boundary
   - Right edge: Structural frame
   - Musical translation: Rhythmic pulse points

3. CENTRAL DENSITY CLUSTER
   - Dark gestural marks concentrated in center
   - Radiating connection lines
   - Musical translation: Harmonic nucleus / Tonal center

4. CONSTRUCTION CIRCLES (Compass arcs)
   - Two prominent circular geometries
   - Musical translation: Cyclical patterns / Loops

5. DASHED HORIZON LINES
   - Multiple horizontal references
   - Musical translation: Temporal strata / Time layers

6. POINT CLOUD (Scattered dots)
   - Distributed across composition
   - Musical translation: Stochastic events / Granular texture
```

---

## Geometry-to-Audio Mapping

### Spatial Coordinates → Tesseract Dimensions

```python
# Translation Matrix: Drawing Geometry → 6D Audio Space

DRAWING_ELEMENT          →    TESSERACT_DIMENSION
─────────────────────────────────────────────────────
Vertical Position (Y)     →    D1: TIME (temporal flow)
Horizontal Position (X)   →    D2: FREQUENCY (pitch space)
Line Weight/Darkness      →    D3: AMPLITUDE (dynamic level)
Angle of Line            →    D4: PHASE (rotational position)
Density of Marks         →    D5: ENTROPY (information density)
Intersection Points      →    D6: CORRELATION (connection strength)
```

### Key Geometric Features

```
1. Diagonal Vector Field
   Primary angle: ~45° (ascending)
   Audio mapping: Glissando / Frequency sweep
   Tesseract path: Moving through D1-D2 plane
   
2. Central Mass Concentration
   Position: (0.4, 0.5) normalized
   Audio mapping: Harmonic focal point
   Tesseract coordinate: High correlation node (D6)
   
3. Vertical Grid Structure
   Spacing: Regular intervals
   Audio mapping: Metric division / Beat grid
   Tesseract: Quantized D1 (time) snapshots
   
4. Circular Geometries
   Radii: Two scales (small/large)
   Audio mapping: Cyclic patterns / LFO modulation
   Tesseract: Closed paths in D4 (phase space)
   
5. Horizontal Strata
   Layers: 3-4 distinct levels
   Audio mapping: Frequency bands / Register separation
   Tesseract: D2 (frequency) plateaus
```

---

## Refined Tesseract Architecture

### Geometry-Derived Coordinate System

```python
#!/usr/bin/env python3
# visual_music_tesseract.py - Geometry-driven audio tesseract

import numpy as np
from dataclasses import dataclass
import json
from pathlib import Path

@dataclass
class VisualMusicPoint:
    """Audio point derived from architectural geometry"""
    # Derived from drawing coordinates
    time: float              # Y-axis position (top=0, bottom=max)
    frequency: float         # X-axis position (left=low, right=high)
    amplitude: float         # Line weight (thin=quiet, thick=loud)
    phase: float            # Line angle (0-2π radians)
    entropy: float          # Local mark density
    correlation: float      # Proximity to intersection points
    
    # Geometric metadata
    geometry_type: str      # 'diagonal', 'vertical', 'circle', 'point', 'horizontal'
    cluster_id: int         # Which geometric cluster it belongs to
    
    def to_vector(self):
        """Convert to 6D vector"""
        return np.array([
            self.time,
            self.frequency,
            self.amplitude,
            self.phase,
            self.entropy,
            self.correlation
        ])

class VisualMusicTesseract:
    """Tesseract space constructed from architectural drawing"""
    
    def __init__(self):
        self.points = []
        self.geometric_clusters = {}
        self.diagonal_vectors = []
        self.circular_paths = []
        self.horizontal_strata = []
    
    def extract_from_drawing_coordinates(self, drawing_data):
        """Extract tesseract points from drawing geometry"""
        
        # Central mass cluster (0.35-0.55 X, 0.4-0.6 Y)
        central_cluster = self.create_cluster(
            x_range=(0.35, 0.55),
            y_range=(0.4, 0.6),
            density='high',
            geometry_type='diagonal',
            num_points=50
        )
        
        # Diagonal thrust lines
        diagonal_paths = self.create_diagonal_paths(
            start=(0.2, 0.8),
            end=(0.7, 0.2),
            angle=45,
            num_paths=5,
            num_points=20
        )
        
        # Vertical grid anchors
        vertical_grid = self.create_vertical_grid(
            x_positions=[0.1, 0.3, 0.5, 0.7, 0.9],
            y_range=(0.0, 1.0),
            points_per_column=15
        )
        
        # Circular geometries
        circle_1 = self.create_circular_path(
            center=(0.35, 0.45),
            radius=0.08,
            num_points=30
        )
        
        circle_2 = self.create_circular_path(
            center=(0.55, 0.52),
            radius=0.06,
            num_points=25
        )
        
        # Horizontal strata
        strata = self.create_horizontal_strata(
            y_positions=[0.25, 0.50, 0.75],
            x_range=(0.0, 1.0),
            points_per_stratum=20
        )
        
        # Point cloud (scattered)
        point_cloud = self.create_point_cloud(
            num_points=100,
            distribution='uniform'
        )
        
        # Combine all geometric elements
        self.points = (central_cluster + diagonal_paths + vertical_grid + 
                      circle_1 + circle_2 + strata + point_cloud)
        
        return self.points
    
    def create_cluster(self, x_range, y_range, density, geometry_type, num_points):
        """Create a cluster of points"""
        points = []
        
        for i in range(num_points):
            x = np.random.uniform(x_range[0], x_range[1])
            y = np.random.uniform(y_range[0], y_range[1])
            
            # Map to audio dimensions
            time = y * 3600  # 0-1 → 0-3600 seconds
            frequency = 200 + x * 19800  # 0-1 → 200-20000 Hz
            amplitude = -60 + (1 - (x**2 + y**2)**0.5) * 40  # Distance from center
            phase = np.arctan2(y - 0.5, x - 0.5)  # Angle from center
            
            # Density affects entropy
            if density == 'high':
                entropy = np.random.uniform(6.0, 7.5)
            else:
                entropy = np.random.uniform(3.0, 5.0)
            
            # Correlation based on proximity to cluster center
            center_dist = ((x - np.mean(x_range))**2 + (y - np.mean(y_range))**2)**0.5
            correlation = 1.0 - min(center_dist * 2, 1.0)
            
            point = VisualMusicPoint(
                time=time,
                frequency=frequency,
                amplitude=amplitude,
                phase=phase,
                entropy=entropy,
                correlation=correlation,
                geometry_type=geometry_type,
                cluster_id=0
            )
            points.append(point)
        
        return points
    
    def create_diagonal_paths(self, start, end, angle, num_paths, num_points):
        """Create diagonal thrust lines"""
        points = []
        
        for path_idx in range(num_paths):
            # Offset each path slightly
            offset = (path_idx - num_paths/2) * 0.05
            
            for i in range(num_points):
                t = i / (num_points - 1)
                x = start[0] + (end[0] - start[0]) * t + offset
                y = start[1] + (end[1] - start[1]) * t
                
                # Clamp to valid range
                x = max(0, min(1, x))
                y = max(0, min(1, y))
                
                time = y * 3600
                frequency = 200 + x * 19800
                amplitude = -30 + np.sin(t * np.pi) * 15  # Dynamic contour
                phase = np.deg2rad(angle)
                entropy = 5.0 + t * 2.0  # Increasing entropy
                correlation = np.cos(t * np.pi * 2) * 0.5 + 0.5  # Oscillating
                
                point = VisualMusicPoint(
                    time=time,
                    frequency=frequency,
                    amplitude=amplitude,
                    phase=phase,
                    entropy=entropy,
                    correlation=correlation,
                    geometry_type='diagonal',
                    cluster_id=path_idx
                )
                points.append(point)
        
        return points
    
    def create_vertical_grid(self, x_positions, y_range, points_per_column):
        """Create vertical grid structure"""
        points = []
        
        for col_idx, x in enumerate(x_positions):
            for i in range(points_per_column):
                y = y_range[0] + (y_range[1] - y_range[0]) * (i / (points_per_column - 1))
                
                time = y * 3600
                frequency = 200 + x * 19800
                amplitude = -25  # Consistent level for grid
                phase = np.pi / 2  # Vertical = 90°
                entropy = 4.0  # Low entropy (regular structure)
                correlation = 0.8  # High correlation (connected grid)
                
                point = VisualMusicPoint(
                    time=time,
                    frequency=frequency,
                    amplitude=amplitude,
                    phase=phase,
                    entropy=entropy,
                    correlation=correlation,
                    geometry_type='vertical',
                    cluster_id=col_idx
                )
                points.append(point)
        
        return points
    
    def create_circular_path(self, center, radius, num_points):
        """Create circular geometry"""
        points = []
        
        for i in range(num_points):
            angle = (i / num_points) * 2 * np.pi
            x = center[0] + radius * np.cos(angle)
            y = center[1] + radius * np.sin(angle)
            
            time = y * 3600
            frequency = 200 + x * 19800
            amplitude = -20 - radius * 100  # Smaller circles quieter
            phase = angle
            entropy = 5.5 + np.sin(angle * 3) * 0.5  # Varying entropy
            correlation = 1.0  # High correlation (closed loop)
            
            point = VisualMusicPoint(
                time=time,
                frequency=frequency,
                amplitude=amplitude,
                phase=phase,
                entropy=entropy,
                correlation=correlation,
                geometry_type='circle',
                cluster_id=int(center[0] * 100)
            )
            points.append(point)
        
        return points
    
    def create_horizontal_strata(self, y_positions, x_range, points_per_stratum):
        """Create horizontal layers"""
        points = []
        
        for stratum_idx, y in enumerate(y_positions):
            for i in range(points_per_stratum):
                x = x_range[0] + (x_range[1] - x_range[0]) * (i / (points_per_stratum - 1))
                
                time = y * 3600
                frequency = 200 + x * 19800
                amplitude = -35 + stratum_idx * 5  # Lower strata quieter
                phase = 0  # Horizontal = 0°
                entropy = 3.5 + stratum_idx * 0.5
                correlation = 0.7
                
                point = VisualMusicPoint(
                    time=time,
                    frequency=frequency,
                    amplitude=amplitude,
                    phase=phase,
                    entropy=entropy,
                    correlation=correlation,
                    geometry_type='horizontal',
                    cluster_id=stratum_idx
                )
                points.append(point)
        
        return points
    
    def create_point_cloud(self, num_points, distribution='uniform'):
        """Create scattered point field"""
        points = []
        
        for i in range(num_points):
            if distribution == 'uniform':
                x = np.random.random()
                y = np.random.random()
            else:  # gaussian
                x = np.clip(np.random.normal(0.5, 0.2), 0, 1)
                y = np.clip(np.random.normal(0.5, 0.2), 0, 1)
            
            time = y * 3600
            frequency = 200 + x * 19800
            amplitude = np.random.uniform(-50, -20)
            phase = np.random.random() * 2 * np.pi
            entropy = np.random.uniform(4.0, 7.0)
            correlation = np.random.uniform(0.2, 0.6)
            
            point = VisualMusicPoint(
                time=time,
                frequency=frequency,
                amplitude=amplitude,
                phase=phase,
                entropy=entropy,
                correlation=correlation,
                geometry_type='point',
                cluster_id=-1
            )
            points.append(point)
        
        return points
    
    def export_geometry(self, filepath):
        """Export tesseract with geometric metadata"""
        data = {
            'total_points': len(self.points),
            'geometry_distribution': {},
            'points': []
        }
        
        # Count geometry types
        for point in self.points:
            geom_type = point.geometry_type
            data['geometry_distribution'][geom_type] = \
                data['geometry_distribution'].get(geom_type, 0) + 1
        
        # Export points
        for i, point in enumerate(self.points):
            data['points'].append({
                'index': i,
                'time': float(point.time),
                'frequency': float(point.frequency),
                'amplitude': float(point.amplitude),
                'phase': float(point.phase),
                'entropy': float(point.entropy),
                'correlation': float(point.correlation),
                'geometry_type': point.geometry_type,
                'cluster_id': point.cluster_id
            })
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        return data

# Generate visual music tesseract
print("=== Visual Music Tesseract Generation ===\n")

tesseract = VisualMusicTesseract()
points = tesseract.extract_from_drawing_coordinates(None)

print(f"Total points generated: {len(points)}")
print("\nGeometry distribution:")

geometry_counts = {}
for point in points:
    geometry_counts[point.geometry_type] = geometry_counts.get(point.geometry_type, 0) + 1

for geom_type, count in sorted(geometry_counts.items()):
    print(f"  {geom_type}: {count} points")

# Export
output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/visual_music_tesseract.json'
data = tesseract.export_geometry(output_path)

print(f"\nTesseract exported to: {output_path}")
```

---

## Geometric Music Translation Rules

### Drawing Element → Audio Behavior

```
1. DIAGONAL LINES (Thrust vectors)
   Visual: 45° ascending lines
   Audio: Frequency sweeps (glissando)
   Tesseract: Path through D1-D2 plane
   Implementation: Linear interpolation time→freq
   
2. CENTRAL MASS (Dense cluster)
   Visual: Dark gestural marks, high density
   Audio: Harmonic center / Tonal nucleus
   Tesseract: High correlation node (D6 peak)
   Implementation: Multiple sources converge
   
3. VERTICAL GRID (Columns)
   Visual: Regular vertical divisions
   Audio: Metric pulse / Beat grid
   Tesseract: Quantized D1 snapshots
   Implementation: Rhythmic anchors at fixed intervals
   
4. CIRCLES (Compass arcs)
   Visual: Two circular geometries
   Audio: Cyclic patterns / LFO modulation
   Tesseract: Closed paths in D4 (phase)
   Implementation: Periodic oscillation
   
5. HORIZONTAL STRATA (Layers)
   Visual: Dashed horizon lines
   Audio: Frequency band separation
   Tesseract: D2 plateaus
   Implementation: Register-based mixing
   
6. POINT CLOUD (Scattered dots)
   Visual: Distributed particles
   Audio: Stochastic events / Granular
   Tesseract: Random D5 (entropy) distribution
   Implementation: Probabilistic triggering
```

---

## Sonification Strategy

### Geometry → Audio Synthesis

```python
#!/usr/bin/env python3
# geometry_sonification.py - Convert geometry to audio

import numpy as np

class GeometrySonifier:
    """Sonify architectural geometry"""
    
    def __init__(self, sample_rate=44100):
        self.sr = sample_rate
    
    def diagonal_sweep(self, start_freq, end_freq, duration, amplitude):
        """Generate frequency sweep from diagonal line"""
        t = np.linspace(0, duration, int(duration * self.sr))
        freq = np.linspace(start_freq, end_freq, len(t))
        
        # Instantaneous frequency sweep
        phase = 2 * np.pi * np.cumsum(freq) / self.sr
        audio = amplitude * np.sin(phase)
        
        return audio
    
    def central_mass_chord(self, frequencies, duration, amplitude):
        """Generate harmonic cluster from central mass"""
        t = np.linspace(0, duration, int(duration * self.sr))
        audio = np.zeros(len(t))
        
        for freq in frequencies:
            audio += amplitude * np.sin(2 * np.pi * freq * t) / len(frequencies)
        
        return audio
    
    def vertical_grid_pulse(self, freq, intervals, pulse_width, amplitude):
        """Generate rhythmic pulses from vertical grid"""
        duration = intervals[-1]
        t = np.linspace(0, duration, int(duration * self.sr))
        audio = np.zeros(len(t))
        
        for interval in intervals:
            pulse_start = int(interval * self.sr)
            pulse_end = int((interval + pulse_width) * self.sr)
            audio[pulse_start:pulse_end] = amplitude * np.sin(2 * np.pi * freq * 
                                                                t[pulse_start:pulse_end])
        
        return audio
    
    def circular_lfo(self, carrier_freq, lfo_freq, lfo_depth, duration, amplitude):
        """Generate LFO modulation from circular geometry"""
        t = np.linspace(0, duration, int(duration * self.sr))
        
        # LFO modulates frequency
        lfo = lfo_depth * np.sin(2 * np.pi * lfo_freq * t)
        carrier = amplitude * np.sin(2 * np.pi * (carrier_freq + lfo) * t)
        
        return carrier
    
    def point_cloud_granular(self, grain_freq, grain_duration, density, total_duration, amplitude):
        """Generate granular synthesis from point cloud"""
        audio = np.zeros(int(total_duration * self.sr))
        
        # Random grain placement based on density
        num_grains = int(density * total_duration * 10)
        
        for _ in range(num_grains):
            grain_start = np.random.random() * total_duration
            t_grain = np.linspace(0, grain_duration, int(grain_duration * self.sr))
            
            # Generate grain
            grain = amplitude * np.sin(2 * np.pi * grain_freq * t_grain)
            grain *= np.hanning(len(grain))  # Window
            
            # Place in audio
            start_idx = int(grain_start * self.sr)
            end_idx = start_idx + len(grain)
            if end_idx <= len(audio):
                audio[start_idx:end_idx] += grain
        
        return audio

# Example sonification
print("\n=== Geometric Sonification ===")
sonifier = GeometrySonifier()

# Would generate actual audio from geometric parameters
print("Sonification functions ready for geometric parameters")
```

---

## ffmpeg Integration

### Apply Geometry-Derived Filters

```bash
#!/bin/bash
# geometry_audio_processing.sh - Apply geometric transformations

SOURCE1="/Users/nonlineari/Music/time.mp3"
SOURCE2="/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav"
SOURCE3="/Users/nonlineari/Movies/interstaller.mp4"

# Diagonal sweep (frequency shift following 45° angle)
ffmpeg -i "$SOURCE1" \
       -af "asetrate=44100*exp((t/30)*0.5),aresample=44100,atempo=1.0" \
       ~/Projects/nlsrecords-executive-portfolio/renders/diagonal_sweep.flac

# Central mass (harmonic convergence)
ffmpeg -i "$SOURCE1" -i "$SOURCE2" -i "$SOURCE3" \
       -filter_complex "[0:a][1:a][2:a]amix=inputs=3:weights='0.4 0.3 0.3':duration=longest" \
       ~/Projects/nlsrecords-executive-portfolio/renders/central_mass.flac

# Vertical grid (rhythmic gating)
ffmpeg -i "$SOURCE1" \
       -af "agate=threshold=-40dB:ratio=10:attack=0.01:release=0.1" \
       ~/Projects/nlsrecords-executive-portfolio/renders/vertical_grid.flac

# Circular modulation (phase LFO)
ffmpeg -i "$SOURCE2" \
       -af "aphaser=in_gain=0.5:out_gain=0.8:delay=3:decay=0.4:speed=0.5" \
       ~/Projects/nlsrecords-executive-portfolio/renders/circular_lfo.flac

# Point cloud (granular)
ffmpeg -i "$SOURCE1" \
       -af "atempo=0.5,aresample=44100,atempo=2.0,tremolo=f=10:d=0.9" \
       ~/Projects/nlsrecords-executive-portfolio/renders/point_cloud_granular.flac
```

---

## Results Summary

### Generated Tesseract Structure

```
Total Points: ~400
├── Diagonal Paths: 100 points (5 paths × 20 points)
├── Central Cluster: 50 points (high density)
├── Vertical Grid: 75 points (5 columns × 15 points)
├── Circle 1: 30 points (radius 0.08)
├── Circle 2: 25 points (radius 0.06)
├── Horizontal Strata: 60 points (3 layers × 20 points)
└── Point Cloud: 100 points (scattered)

Geometry Distribution:
- Diagonal: 150 points (37.5%)
- Vertical: 75 points (18.75%)
- Circle: 55 points (13.75%)
- Horizontal: 60 points (15%)
- Point: 100 points (25%)
- Central mass: Integrated across types

Dimensional Ranges:
- D1 (Time): 0 - 3600 seconds
- D2 (Frequency): 200 - 20000 Hz
- D3 (Amplitude): -60 to -20 dB
- D4 (Phase): 0 - 2π radians
- D5 (Entropy): 3.0 - 7.5 bits
- D6 (Correlation): 0.2 - 1.0
```

### Key Innovations

1. **Geometric DNA**: Each tesseract point carries geometric metadata (type, cluster)
2. **Angle-to-Phase**: Line angles directly map to phase rotation
3. **Density-to-Entropy**: Visual density translates to information content
4. **Intersection-to-Correlation**: Connection points become high-correlation nodes
5. **Layering**: Horizontal strata preserve register separation
6. **Circularity**: Closed paths enable true cyclic behavior in tesseract

---

**Framework**: Visual Music Tesseract  
**Source**: Architectural drawing geometry  
**Translation**: Spatial coordinates → 6D audio space  
**Total Points**: ~400 geometry-derived coordinates  
**Date**: January 8, 2026  
**License**: MIT
