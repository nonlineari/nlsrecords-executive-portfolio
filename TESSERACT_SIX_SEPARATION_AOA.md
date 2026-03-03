# Tesseract Six Separation - AOA Framework
## Six-Dimensional Temporal-Spatial Audio Architecture

---

## Conceptual Foundation

### The Tesseract Model
```
4D Hypercube → 6 Degrees of Separation → Audio Dimensions

Dimension 1: TIME (Linear progression)
Dimension 2: FREQUENCY (Spectral space)
Dimension 3: AMPLITUDE (Dynamic space)
Dimension 4: PHASE (Rotational space)
Dimension 5: ENTROPY (Information space)
Dimension 6: CORRELATION (Relationship space)

Each dimension connects to all others through 6 degrees of separation
```

### Six Degrees of Separation
```
      D1 ←→ D2 ←→ D3
       ↕     ↕     ↕
      D4 ←→ D5 ←→ D6
       ↖     ↕     ↗
        →   D1   ←
```

---

## 1. Six-Dimensional Coordinate System

### Audio Point in Tesseract Space
```python
#!/usr/bin/env python3
# tesseract_coordinates.py - Map audio to 6D hypercube

import numpy as np
from dataclasses import dataclass
import json
from pathlib import Path

@dataclass
class TesseractPoint:
    """A point in 6D audio tesseract space"""
    time: float           # D1: Temporal position (seconds)
    frequency: float      # D2: Spectral centroid (Hz)
    amplitude: float      # D3: RMS level (dB)
    phase: float          # D4: Phase angle (radians)
    entropy: float        # D5: Shannon entropy (bits)
    correlation: float    # D6: Cross-correlation coefficient
    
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
    
    def distance_to(self, other):
        """Calculate 6D Euclidean distance to another point"""
        v1 = self.to_vector()
        v2 = other.to_vector()
        return np.linalg.norm(v1 - v2)
    
    def degrees_of_separation(self, other):
        """Calculate degrees of separation (0-6)"""
        differences = 0
        threshold = 0.1  # Normalized threshold
        
        # Normalize and compare each dimension
        dims = [
            ('time', self.time, other.time, 3600),  # Max 60 minutes
            ('frequency', self.frequency, other.frequency, 20000),  # Max 20kHz
            ('amplitude', self.amplitude, other.amplitude, 120),  # Max dB range
            ('phase', self.phase, other.phase, 2*np.pi),  # Max 2π
            ('entropy', self.entropy, other.entropy, 8),  # Max 8 bits
            ('correlation', self.correlation, other.correlation, 2)  # Range -1 to 1
        ]
        
        for name, val1, val2, max_val in dims:
            normalized_diff = abs(val1 - val2) / max_val
            if normalized_diff > threshold:
                differences += 1
        
        return differences

class TesseractSpace:
    """6D audio tesseract space"""
    
    def __init__(self):
        self.points = []
        self.adjacency_matrix = None
    
    def add_point(self, point: TesseractPoint):
        """Add point to tesseract space"""
        self.points.append(point)
    
    def build_adjacency_matrix(self):
        """Build 6-degree separation adjacency matrix"""
        n = len(self.points)
        self.adjacency_matrix = np.zeros((n, n))
        
        for i, p1 in enumerate(self.points):
            for j, p2 in enumerate(self.points):
                if i != j:
                    separation = p1.degrees_of_separation(p2)
                    self.adjacency_matrix[i, j] = separation
        
        return self.adjacency_matrix
    
    def find_neighbors(self, point_index, max_separation=1):
        """Find all points within max separation degrees"""
        if self.adjacency_matrix is None:
            self.build_adjacency_matrix()
        
        neighbors = []
        for j, sep in enumerate(self.adjacency_matrix[point_index]):
            if 0 < sep <= max_separation:
                neighbors.append((j, sep))
        
        return neighbors
    
    def find_path(self, start_index, end_index):
        """Find shortest path through tesseract (BFS)"""
        from collections import deque
        
        if self.adjacency_matrix is None:
            self.build_adjacency_matrix()
        
        n = len(self.points)
        visited = [False] * n
        queue = deque([(start_index, [start_index])])
        visited[start_index] = True
        
        while queue:
            current, path = queue.popleft()
            
            if current == end_index:
                return path
            
            # Get all neighbors (separation <= 6)
            for neighbor in range(n):
                if not visited[neighbor] and self.adjacency_matrix[current, neighbor] > 0:
                    visited[neighbor] = True
                    queue.append((neighbor, path + [neighbor]))
        
        return None  # No path found
    
    def export_graph(self, filepath):
        """Export tesseract graph structure"""
        if self.adjacency_matrix is None:
            self.build_adjacency_matrix()
        
        graph_data = {
            'nodes': [
                {
                    'index': i,
                    'time': p.time,
                    'frequency': p.frequency,
                    'amplitude': p.amplitude,
                    'phase': p.phase,
                    'entropy': p.entropy,
                    'correlation': p.correlation
                }
                for i, p in enumerate(self.points)
            ],
            'edges': []
        }
        
        # Add edges with separation degrees
        for i in range(len(self.points)):
            for j in range(i+1, len(self.points)):
                sep = self.adjacency_matrix[i, j]
                if sep > 0:
                    graph_data['edges'].append({
                        'source': i,
                        'target': j,
                        'separation': int(sep)
                    })
        
        with open(filepath, 'w') as f:
            json.dump(graph_data, f, indent=2)
        
        return graph_data

# Example usage
print("=== Tesseract Six Separation Framework ===\n")

# Create tesseract space
tesseract = TesseractSpace()

# Add sample points (would come from actual audio analysis)
sample_points = [
    TesseractPoint(0, 440, -20, 0, 5.2, 0.8),
    TesseractPoint(10, 880, -18, 1.2, 5.5, 0.7),
    TesseractPoint(20, 660, -22, 2.1, 5.8, 0.6),
    TesseractPoint(30, 550, -15, 0.5, 6.1, 0.9),
    TesseractPoint(40, 770, -25, 3.0, 5.0, 0.5),
]

for point in sample_points:
    tesseract.add_point(point)

# Build adjacency matrix
adj_matrix = tesseract.build_adjacency_matrix()

print("Adjacency Matrix (Degrees of Separation):")
print(adj_matrix)
print()

# Find neighbors
neighbors = tesseract.find_neighbors(0, max_separation=2)
print(f"Neighbors of point 0 (within 2 degrees): {neighbors}")
print()

# Find path
path = tesseract.find_path(0, 4)
print(f"Path from point 0 to point 4: {path}")
print()

# Export
output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/tesseract_graph.json'
tesseract.export_graph(output_path)
print(f"Graph exported to: {output_path}")
```

---

## 2. Six-Dimensional Audio Analysis

### Extract Tesseract Coordinates from Audio
```bash
#!/bin/bash
# extract_tesseract_coords.sh - Extract 6D coordinates from audio

SOURCE="/Users/nonlineari/Movies/interstaller.mp4"
ANALYSIS_DIR=~/Projects/nlsrecords-executive-portfolio/analysis
mkdir -p $ANALYSIS_DIR

echo "=== Extracting 6D Tesseract Coordinates ==="

# D1: Time (implicit in frame timestamps)
# D2: Frequency (spectral centroid)
echo "[1/6] Extracting frequency dimension..."
ffmpeg -i "$SOURCE" -vn \
       -af "astats=metadata=1:reset=1000:measure_overall=Spectral_centroid,\
            ametadata=print:file=$ANALYSIS_DIR/d2_frequency.txt" \
       -f null -

# D3: Amplitude (RMS level)
echo "[2/6] Extracting amplitude dimension..."
ffmpeg -i "$SOURCE" -vn \
       -af "astats=metadata=1:reset=1000:measure_overall=RMS_level,\
            ametadata=print:file=$ANALYSIS_DIR/d3_amplitude.txt" \
       -f null -

# D4: Phase (phase meter)
echo "[3/6] Extracting phase dimension..."
ffmpeg -i "$SOURCE" -vn \
       -filter_complex "aphasemeter=video=0:phasing=1,\
                        ametadata=print:file=$ANALYSIS_DIR/d4_phase.txt" \
       -f null -

# D5: Entropy (Shannon entropy)
echo "[4/6] Extracting entropy dimension..."
ffmpeg -i "$SOURCE" -vn \
       -af "astats=metadata=1:reset=1000:measure_overall=Entropy,\
            ametadata=print:file=$ANALYSIS_DIR/d5_entropy.txt" \
       -f null -

# D6: Correlation (for multi-source AOA)
echo "[5/6] Extracting correlation dimension..."
# This requires two sources - using stereo channels as proxy
ffmpeg -i "$SOURCE" -vn \
       -filter_complex "channelsplit[L][R];[L][R]amerge,\
                        astats=metadata=1:reset=1000:measure_perchannel=Correlation,\
                        ametadata=print:file=$ANALYSIS_DIR/d6_correlation.txt" \
       -f null -

echo "[6/6] Building tesseract coordinate map..."
python3 << 'EOF'
import re
from pathlib import Path

# Parse dimension files
analysis_dir = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis'

def parse_metadata_file(filepath, key):
    """Parse ffmpeg metadata output"""
    values = []
    if filepath.exists():
        with open(filepath) as f:
            for line in f:
                if key in line:
                    match = re.search(r'=([-\d.]+)', line)
                    if match:
                        values.append(float(match.group(1)))
    return values

# Load all dimensions
d2_freq = parse_metadata_file(analysis_dir / 'd2_frequency.txt', 'Spectral_centroid')
d3_amp = parse_metadata_file(analysis_dir / 'd3_amplitude.txt', 'RMS_level')
d5_ent = parse_metadata_file(analysis_dir / 'd5_entropy.txt', 'Entropy')

print(f"Extracted {len(d2_freq)} frequency points")
print(f"Extracted {len(d3_amp)} amplitude points")
print(f"Extracted {len(d5_ent)} entropy points")

# Build coordinate map
import json
coords = []
for i, (freq, amp, ent) in enumerate(zip(d2_freq[:100], d3_amp[:100], d5_ent[:100])):
    coords.append({
        'index': i,
        'time': i * 1.0,  # 1 second intervals
        'frequency': freq,
        'amplitude': amp,
        'phase': 0.0,  # Would come from phase analysis
        'entropy': ent,
        'correlation': 0.0  # Would come from multi-source analysis
    })

output_path = analysis_dir / 'tesseract_coordinates.json'
with open(output_path, 'w') as f:
    json.dump(coords, f, indent=2)

print(f"\nCoordinates saved to: {output_path}")
EOF

echo ""
echo "=== Extraction Complete ==="
```

---

## 3. Six Degrees Navigation System

### Navigate Through Tesseract Space
```python
#!/usr/bin/env python3
# tesseract_navigation.py - Navigate 6D audio space

import numpy as np
import json
from pathlib import Path
from dataclasses import dataclass

@dataclass
class NavigationVector:
    """Direction in 6D tesseract space"""
    delta_time: float
    delta_frequency: float
    delta_amplitude: float
    delta_phase: float
    delta_entropy: float
    delta_correlation: float
    
    def to_array(self):
        return np.array([
            self.delta_time,
            self.delta_frequency,
            self.delta_amplitude,
            self.delta_phase,
            self.delta_entropy,
            self.delta_correlation
        ])

class TesseractNavigator:
    """Navigate through 6D audio tesseract"""
    
    def __init__(self, coordinates_file):
        """Load tesseract coordinates"""
        with open(coordinates_file) as f:
            data = json.load(f)
        
        self.points = []
        for coord in data:
            self.points.append(TesseractPoint(
                coord['time'],
                coord['frequency'],
                coord['amplitude'],
                coord['phase'],
                coord['entropy'],
                coord['correlation']
            ))
    
    def find_similar_points(self, reference_index, threshold_separation=2):
        """Find points similar to reference (within separation threshold)"""
        ref_point = self.points[reference_index]
        similar = []
        
        for i, point in enumerate(self.points):
            if i != reference_index:
                sep = ref_point.degrees_of_separation(point)
                if sep <= threshold_separation:
                    similar.append((i, sep, point))
        
        return sorted(similar, key=lambda x: x[1])
    
    def navigate_direction(self, start_index, direction: NavigationVector, steps=10):
        """Navigate in a specific direction through tesseract"""
        current = self.points[start_index].to_vector()
        path = [start_index]
        
        for _ in range(steps):
            # Move in direction
            current = current + direction.to_array()
            
            # Find closest actual point
            closest_idx = None
            min_dist = float('inf')
            
            for i, point in enumerate(self.points):
                dist = np.linalg.norm(point.to_vector() - current)
                if dist < min_dist:
                    min_dist = dist
                    closest_idx = i
            
            if closest_idx and closest_idx not in path:
                path.append(closest_idx)
                current = self.points[closest_idx].to_vector()
        
        return path
    
    def find_portals(self, max_separation=3):
        """Find portal points (high connectivity nodes)"""
        connectivity = {}
        
        for i, point in enumerate(self.points):
            neighbors = 0
            for j, other in enumerate(self.points):
                if i != j:
                    sep = point.degrees_of_separation(other)
                    if sep <= max_separation:
                        neighbors += 1
            connectivity[i] = neighbors
        
        # Sort by connectivity
        portals = sorted(connectivity.items(), key=lambda x: x[1], reverse=True)
        return portals[:10]  # Top 10 portals
    
    def dimensional_projection(self, dim1, dim2):
        """Project tesseract onto 2D plane (dim1, dim2)"""
        dim_map = {
            'time': 0, 'frequency': 1, 'amplitude': 2,
            'phase': 3, 'entropy': 4, 'correlation': 5
        }
        
        idx1 = dim_map[dim1]
        idx2 = dim_map[dim2]
        
        projection = []
        for point in self.points:
            vec = point.to_vector()
            projection.append((vec[idx1], vec[idx2]))
        
        return np.array(projection)

# Example navigation
print("\n=== Tesseract Navigation System ===\n")

coord_file = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/tesseract_coordinates.json'

if coord_file.exists():
    nav = TesseractNavigator(coord_file)
    
    # Find similar points
    print("Finding similar points to index 0:")
    similar = nav.find_similar_points(0, threshold_separation=2)
    for idx, sep, point in similar[:5]:
        print(f"  Point {idx}: {sep} degrees of separation")
    
    print()
    
    # Find portals
    print("Top 5 portal points (high connectivity):")
    portals = nav.find_portals()
    for idx, connectivity in portals[:5]:
        print(f"  Point {idx}: {connectivity} connections")
    
    print()
    
    # Navigate in direction
    direction = NavigationVector(
        delta_time=5,
        delta_frequency=100,
        delta_amplitude=1,
        delta_phase=0.1,
        delta_entropy=0.1,
        delta_correlation=0.05
    )
    path = nav.navigate_direction(0, direction, steps=5)
    print(f"Navigation path from point 0: {path}")
```

---

## 4. Tesseract Visualization

### Project 6D to 3D/2D
```python
#!/usr/bin/env python3
# tesseract_visualization.py - Visualize 6D tesseract

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

def visualize_tesseract_3d(navigator, dim1='time', dim2='frequency', dim3='amplitude'):
    """Visualize tesseract in 3D space"""
    fig = plt.figure(figsize=(12, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    dim_map = {
        'time': 0, 'frequency': 1, 'amplitude': 2,
        'phase': 3, 'entropy': 4, 'correlation': 5
    }
    
    # Extract dimensions
    coords = np.array([p.to_vector() for p in navigator.points])
    x = coords[:, dim_map[dim1]]
    y = coords[:, dim_map[dim2]]
    z = coords[:, dim_map[dim3]]
    
    # Color by entropy (dimension 5)
    colors = coords[:, 4]
    
    # Plot points
    scatter = ax.scatter(x, y, z, c=colors, cmap='viridis', s=50, alpha=0.6)
    
    # Add portal highlights
    portals = navigator.find_portals()
    portal_indices = [p[0] for p in portals[:5]]
    ax.scatter(x[portal_indices], y[portal_indices], z[portal_indices], 
               c='red', s=200, marker='*', edgecolors='black', linewidths=2)
    
    ax.set_xlabel(dim1.capitalize())
    ax.set_ylabel(dim2.capitalize())
    ax.set_zlabel(dim3.capitalize())
    ax.set_title('Tesseract Space Projection (3D)')
    
    plt.colorbar(scatter, label='Entropy')
    
    output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/tesseract_3d.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"3D visualization saved to: {output_path}")

def visualize_separation_matrix(navigator):
    """Visualize 6-degree separation matrix"""
    from tesseract_coordinates import TesseractSpace
    
    space = TesseractSpace()
    for point in navigator.points:
        space.add_point(point)
    
    adj_matrix = space.build_adjacency_matrix()
    
    fig, ax = plt.subplots(figsize=(10, 10))
    im = ax.imshow(adj_matrix, cmap='hot', interpolation='nearest')
    
    ax.set_xlabel('Point Index')
    ax.set_ylabel('Point Index')
    ax.set_title('Six Degrees of Separation Matrix')
    
    plt.colorbar(im, label='Separation Degree')
    
    output_path = Path.home() / 'Projects/nlsrecords-executive-portfolio/analysis/separation_matrix.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Separation matrix saved to: {output_path}")
```

---

## 5. AOA Application: Three-Source Tesseract

### Map Three Audio Sources to Tesseract
```bash
# tesseract_three_source.sh - Map Interstellar + time.mp3 + DETEC-R to tesseract

SOURCE1="/Users/nonlineari/Movies/interstaller.mp4"
SOURCE2="/Users/nonlineari/Music/time.mp3"
SOURCE3="/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav"

ffmpeg -i "$SOURCE1" -i "$SOURCE2" -i "$SOURCE3" \
       -filter_complex "\
           [0:a]asplit=6[s1_d1][s1_d2][s1_d3][s1_d4][s1_d5][s1_d6]; \
           [1:a]asplit=6[s2_d1][s2_d2][s2_d3][s2_d4][s2_d5][s2_d6]; \
           [2:a]asplit=6[s3_d1][s3_d2][s3_d3][s3_d4][s3_d5][s3_d6]; \
           \
           [s1_d2]astats=metadata=1:reset=1000:measure_overall=Spectral_centroid[s1_freq]; \
           [s2_d2]astats=metadata=1:reset=1000:measure_overall=Spectral_centroid[s2_freq]; \
           [s3_d2]astats=metadata=1:reset=1000:measure_overall=Spectral_centroid[s3_freq]; \
           \
           [s1_freq][s2_freq][s3_freq]showfreqs=s=1920x360:mode=line[freq_viz]" \
       -map "[freq_viz]" -t 60 \
       ~/Projects/nlsrecords-executive-portfolio/analysis/tesseract_three_sources.mp4
```

---

## 6. Portal Detection in Tesseract Space

### Find Transition Points (Portals)
```python
#!/usr/bin/env python3
# tesseract_portals.py - Detect portals in tesseract space

def detect_tesseract_portals(navigator):
    """Detect portal points where multiple paths converge"""
    portals = []
    
    # High connectivity portals
    high_connectivity = navigator.find_portals(max_separation=2)
    
    # Dimensional transition points (high variance in specific dimension)
    for i, point in enumerate(navigator.points[:-1]):
        next_point = navigator.points[i+1]
        
        # Calculate dimensional jumps
        vec1 = point.to_vector()
        vec2 = next_point.to_vector()
        delta = np.abs(vec2 - vec1)
        
        # Normalize deltas
        norm_delta = delta / np.array([3600, 20000, 120, 2*np.pi, 8, 2])
        
        # If large jump in any dimension, it's a portal
        if np.max(norm_delta) > 0.3:
            portals.append({
                'index': i,
                'time': point.time,
                'dominant_dimension': np.argmax(norm_delta),
                'jump_magnitude': float(np.max(norm_delta))
            })
    
    return portals

print("\n=== Portal Detection ===")
# Would integrate with navigator
```

---

## Summary: Tesseract Six Separation

### Six Dimensions
1. **D1 - TIME**: Linear progression through audio
2. **D2 - FREQUENCY**: Spectral position
3. **D3 - AMPLITUDE**: Dynamic level
4. **D4 - PHASE**: Rotational position
5. **D5 - ENTROPY**: Information density
6. **D6 - CORRELATION**: Relationship to other sources

### Six Degrees of Separation
- **0 degrees**: Identical point
- **1 degree**: Adjacent in 1 dimension
- **2 degrees**: Adjacent in 2 dimensions
- **3 degrees**: Adjacent in 3 dimensions
- **4 degrees**: Adjacent in 4 dimensions
- **5 degrees**: Adjacent in 5 dimensions
- **6 degrees**: Different in all dimensions

### Applications
- Navigate through audio space non-linearly
- Find similar moments across different times
- Detect portal points (high connectivity nodes)
- Map relationships between multiple audio sources
- Create dimensional projections for visualization
- Path-finding through optimal temporal routes

---

**Framework**: Tesseract Six Separation  
**Dimensions**: 6 (Time, Frequency, Amplitude, Phase, Entropy, Correlation)  
**Topology**: 4D Hypercube extended to 6D  
**Navigation**: Graph-based path-finding with separation degrees  
**Date**: January 8, 2026  
**License**: MIT
