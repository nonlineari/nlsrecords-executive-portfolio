# Exclusive Statement: Audio on Audio (AoA)

## Composition Title
**"TIME × DETEC-R 100 Muü"**  
Audio on Audio Layered Composition

---

## Source Materials

### Primary Layer: time.mp3
- **Location**: `/Users/nonlineari/Music/time.mp3`
- **Format**: MP3 (MPEG Audio Layer 3)
- **Duration**: 24:58 (1498.24 seconds)
- **Sample Rate**: 44.1 kHz
- **Channels**: Stereo (2)
- **Bit Rate**: 128 kbps
- **File Size**: 23 MB
- **Codec**: Lavc61.3
- **Date Modified**: August 18, 2025

### Foundation Layer: DETEC-R 100 Muü.wav
- **Location**: `/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav`
- **Format**: WAV (Waveform Audio)
- **Duration**: 25:37 (1537.88 seconds)
- **Sample Rate**: 44.1 kHz
- **Channels**: Stereo (2)
- **Bit Depth**: 24-bit (PCM signed)
- **Bit Rate**: 2116.8 kbps (uncompressed)
- **File Size**: 388 MB
- **Date Created**: November 29, 2023

---

## Technical Analysis

### Format Comparison
| Property | time.mp3 | DETEC-R 100 Muü.wav |
|----------|----------|---------------------|
| Duration | 24:58 | 25:37 |
| Quality | Compressed (lossy) | Uncompressed (lossless) |
| Bit Depth | Variable | 24-bit |
| File Size | 23 MB | 388 MB |
| Ratio | 1:17 compression |

### Temporal Alignment
- **Duration Difference**: 39.64 seconds (DETEC-R extends beyond time.mp3)
- **Overlap Period**: 24:58 (complete duration of time.mp3)
- **Tail Extension**: 39.64 seconds of pure DETEC-R material

---

## Artistic Statement

This **Audio on Audio (AoA)** composition represents a layered temporal intersection between two distinct sonic artifacts:

1. **time.mp3** — A compressed, portable manifestation of temporal sound art, representing the accessibility and distribution-ready nature of contemporary digital music.

2. **DETEC-R 100 Muü.wav** — An archival-grade, uncompressed sonic document bearing the signature "Muü" designation, representing the pure, unfiltered foundation of the sonic experience.

### Conceptual Framework

The juxtaposition creates a **17:1 fidelity ratio** between the compressed artifact and its lossless counterpart, embodying:

- **Temporal drift**: The 39.64-second extension beyond the compressed layer
- **Fidelity stratification**: 24-bit uncompressed foundation versus 128kbps compressed overlay
- **Format archaeology**: The meeting point between archival practice (WAV) and distribution format (MP3)

### The "Muü" Designation

The umlauted "ü" in "DETEC-R 100 Muü.wav" signals:
- Non-standard linguistic encoding
- Cultural/technical hybridization
- A signature mark of the Mu Projects series
- Intentional deviation from ASCII-standard naming conventions

---

## Production Notes

### Layering Specifications
```
Layer 1 (Foundation): DETEC-R 100 Muü.wav
├── Start: 00:00.000
├── End: 25:37.880
├── Format: 24-bit/44.1kHz WAV
└── Purpose: Archival-grade sonic foundation

Layer 2 (Overlay): time.mp3
├── Start: 00:00.000
├── End: 24:58.244
├── Format: 128kbps/44.1kHz MP3
└── Purpose: Compressed temporal artifact

Resultant Composition: TIME × DETEC-R 100 Muü
├── Total Duration: 25:37.880 (follows longest layer)
├── Overlapping Duration: 24:58.244
├── Solo Tail: 39.636 seconds (DETEC-R only)
└── Format: To be determined by exhibition/distribution context
```

### Processing Recommendations
```bash
# Export lossless master (FLAC)
ffmpeg -i "DETEC-R 100 Muü.wav" \
       -i "time.mp3" \
       -filter_complex "[0:a][1:a]amerge=inputs=2[aout]" \
       -map "[aout]" \
       -c:a flac \
       "TIME_x_DETEC-R_100_Muu_AoA_Master.flac"

# Export distribution copy (320kbps MP3)
ffmpeg -i "DETEC-R 100 Muü.wav" \
       -i "time.mp3" \
       -filter_complex "[0:a][1:a]amerge=inputs=2[aout]" \
       -map "[aout]" \
       -c:a libmp3lame -b:a 320k \
       "TIME_x_DETEC-R_100_Muu_AoA.mp3"
```

---

## Metadata Embedding

### Recommended Metadata Tags
```
Title: TIME × DETEC-R 100 Muü
Artist: nonlineari
Album: Audio on Audio Series
Track: 01
Label: NLS Records
Year: 2026
Format: Audio on Audio (AoA)
Length: 25:37
Genre: Experimental / Sound Art / Live Coding
Description: Layered composition of compressed and uncompressed sonic artifacts
Source_1: time.mp3 (compressed overlay)
Source_2: DETEC-R 100 Muü.wav (uncompressed foundation)
Technical_Note: 24-bit archival layer with 128kbps compressed temporal overlay
```

### ffmpeg Metadata Implementation
```bash
ffmpeg -i output.mp4 \
  -metadata title="TIME × DETEC-R 100 Muü" \
  -metadata artist="nonlineari" \
  -metadata album="Audio on Audio Series" \
  -metadata track="01" \
  -metadata label="NLS Records" \
  -metadata year="2026" \
  -metadata genre="Experimental/Sound Art" \
  -metadata comment="Audio on Audio (AoA) - Layered sonic composition" \
  -codec copy output_tagged.mp4
```

---

## Exclusivity Declaration

This document serves as the **exclusive statement** for the Audio on Audio composition of:
- `time.mp3` (23 MB, 24:58, 128kbps MP3)
- `DETEC-R 100 Muü.wav` (388 MB, 25:37, 24-bit WAV)

**Created**: January 8, 2026  
**Author**: nonlineari  
**Series**: Audio on Audio (AoA)  
**Project Context**: NLS Records / Mu Projects  
**License**: MIT License

---

## Archival References

### File Checksums
```bash
# Generate SHA-256 checksums for archival verification
shasum -a 256 /Users/nonlineari/Music/time.mp3
shasum -a 256 "/Users/nonlineari/Documents/Mu Projects/DETEC-R 100 Muü.wav"
```

### Storage Locations
- **Primary Archive**: `/Users/nonlineari/Documents/Mu Projects/`
- **Distribution Copy**: `/Users/nonlineari/Music/`
- **Documentation**: `/Users/nonlineari/Projects/nlsrecords-executive-portfolio/`

---

## Future Considerations

### Exhibition Formats
- Live performance with separate playback channels
- Quadraphonic spatialization (Left/Right for each source)
- Interactive web player with individual layer muting
- Installation piece with physical format separation (CD + Vinyl, Digital + Analog)

### Distribution Strategy
- Archive master: 24-bit FLAC (lossless)
- Digital distribution: 320kbps MP3 or AAC
- Streaming: Adaptive bitrate (HLS/DASH)
- Physical: Limited edition dual-disc set

---

**END OF EXCLUSIVE STATEMENT**

*This document is maintained as part of the NLS Records executive portfolio and technical documentation archive.*
