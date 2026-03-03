# System Architecture & Encoder Development

## Overview

Technical documentation demonstrating system design expertise, encoder development, and distributed architecture patterns for C-level technical leadership positions.

---

## Architecture Pattern 1: Distributed Multimedia Processing Pipeline

### System Design

```
┌─────────────────────────────────────────────────────────────────┐
│                     Input Layer                                  │
├─────────────────────────────────────────────────────────────────┤
│  API Gateway  │  S3 Upload  │  SFTP  │  Direct Stream Ingest   │
└────────┬────────────┬────────────┬──────────────┬───────────────┘
         │            │            │              │
         └────────────┴────────────┴──────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Validation & Metadata    │
         │   - Format verification    │
         │   - Hash calculation       │
         │   - Metadata extraction    │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │      Job Queue (SQS)       │
         │   - Priority routing       │
         │   - Dead letter queue      │
         │   - Retry logic            │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Worker Fleet (EC2/ECS)   │
         │   - Auto-scaling group     │
         │   - FFmpeg processing      │
         │   - Resource monitoring    │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Quality Assurance        │
         │   - VMAF scoring           │
         │   - Format validation      │
         │   - A/V sync check         │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Metadata Embedding       │
         │   - Smart contract data    │
         │   - Artist/album info      │
         │   - Provenance tracking    │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Distribution Layer       │
         │   - CDN (CloudFront)       │
         │   - IPFS pinning           │
         │   - Blockchain anchoring   │
         └────────────┬───────────────┘
                      │
         ┌────────────▼───────────────┐
         │   Notification & DB        │
         │   - Webhook callbacks      │
         │   - Database updates       │
         │   - Analytics logging      │
         └────────────────────────────┘
```

### Key Components

**1. Validation Layer**
- Multi-format support detection
- Codec compatibility checking
- Malformed file rejection
- SHA-256 hash generation
- Metadata extraction (ffprobe)

**2. Job Orchestration**
- Priority queue management (urgent vs. batch)
- Resource allocation based on complexity
- Automatic retry with exponential backoff
- Dead letter queue for failed jobs
- Cost optimization scheduling

**3. Processing Workers**
- Docker containers with ffmpeg + dependencies
- Auto-scaling based on queue depth
- Spot instance utilization for cost savings
- Resource limits (CPU/memory/disk)
- Progress reporting to central coordinator

**4. Quality Control**
- Automated VMAF (Video Multi-Method Assessment Fusion) scoring
- Audio loudness verification (EBU R128)
- Format compliance testing
- A/V synchronization validation
- Comparison against source quality metrics

**5. Distribution**
- Multi-region CDN deployment
- Adaptive bitrate playlist generation (HLS/DASH)
- IPFS content addressing for decentralized storage
- Blockchain transaction for provenance record
- Cache invalidation strategy

### Technology Stack

**Core Infrastructure:**
- AWS EC2/ECS for compute
- S3 for object storage
- SQS for job queuing
- CloudWatch for monitoring
- Lambda for orchestration logic

**Processing:**
- FFmpeg (custom builds with specific codecs)
- Docker for containerization
- Python/Node.js for wrapper scripts
- Redis for distributed caching

**Storage & Delivery:**
- CloudFront CDN
- IPFS (go-ipfs / Kubo)
- PostgreSQL for metadata
- ElasticSearch for searchability

### Performance Characteristics

**Throughput:**
- 1000+ concurrent encoding jobs
- 10TB+ daily processing volume
- Sub-5-minute latency for high-priority jobs
- 2-4 hour batch processing window

**Reliability:**
- 99.9% job completion rate
- Automatic failover to backup workers
- Zero data loss (S3 versioning + replication)
- 24/7 monitoring with alerting

**Cost Optimization:**
- Spot instances for 60% cost reduction
- S3 lifecycle policies (Standard → Glacier)
- Codec selection balancing quality vs. size
- Batch scheduling during off-peak hours

---

## Architecture Pattern 2: Smart Contract + Multimedia Integration

### System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                  Blockchain Layer (Ethereum/Polygon)         │
├─────────────────────────────────────────────────────────────┤
│  NFT Contract  │  Royalty Split  │  Access Control  │ DAO   │
└────────┬───────────────┬──────────────┬──────────────┬──────┘
         │               │              │              │
         └───────────────┴──────────────┴──────────────┘
                         │
         ┌───────────────▼──────────────┐
         │    Event Listener/Indexer    │
         │    - Web3.js/Ethers.js       │
         │    - Event filtering         │
         │    - Transaction parsing     │
         └───────────────┬──────────────┘
                         │
         ┌───────────────▼──────────────┐
         │   Metadata Resolver          │
         │   - IPFS gateway             │
         │   - Arweave queries          │
         │   - JSON parsing             │
         └───────────────┬──────────────┘
                         │
         ┌───────────────▼──────────────┐
         │   Media Processing Pipeline  │
         │   - Asset download           │
         │   - Format transformation    │
         │   - Watermark application    │
         └───────────────┬──────────────┘
                         │
         ┌───────────────▼──────────────┐
         │   Token-Gated Delivery       │
         │   - Wallet verification      │
         │   - Access control           │
         │   - Quality tier selection   │
         └───────────────┬──────────────┘
                         │
         ┌───────────────▼──────────────┐
         │   Analytics & Royalties      │
         │   - View tracking            │
         │   - Payment distribution     │
         │   - Rights management        │
         └──────────────────────────────┘
```

### Smart Contract Architecture

**NFT Contract (ERC-721/1155):**
```solidity
// Simplified example structure
contract MediaNFT {
    struct MediaAsset {
        string ipfsHash;        // IPFS CID for metadata
        string highResIPFS;     // High-quality version
        uint256 royaltyBPS;     // Basis points for royalties
        address creator;
        uint256 mintTimestamp;
    }
    
    mapping(uint256 => MediaAsset) public assets;
    mapping(uint256 => string[]) public encodingFormats; // Multiple versions
    
    event Minted(uint256 indexed tokenId, string ipfsHash, address creator);
    event FormatAdded(uint256 indexed tokenId, string format, string ipfsHash);
}
```

**Access Control Contract:**
```solidity
contract TokenGatedAccess {
    function verifyAccess(
        address user,
        uint256 tokenId,
        string memory qualityTier
    ) external view returns (bool);
    
    function logAccess(
        address user,
        uint256 tokenId,
        string memory format
    ) external;
}
```

### Integration Flow

**1. NFT Minting → Media Processing**
- Listen for `Minted` event on smart contract
- Fetch metadata from IPFS using emitted CID
- Download source media asset
- Process through encoding pipeline:
  - 4K master (lossless, token-gated)
  - 1080p preview (watermarked, public)
  - 720p thumbnail (open access)
- Upload each version to IPFS
- Call `addFormat()` on contract with new CIDs

**2. Token-Gated Delivery**
- User requests high-quality asset
- Frontend signs message with wallet
- Backend verifies token ownership via contract
- If verified, returns pre-signed URL or IPFS gateway link
- Logs access event for analytics/royalties

**3. Royalty Distribution**
- Track views/downloads per tokenId
- Calculate royalty shares from contract
- Batch distribute payments (gas optimization)
- Emit distribution events for transparency

### Encoder Integration

**Metadata Embedding with Smart Contract Data:**
```bash
#!/bin/bash
# Extract on-chain data and embed in video file

TOKEN_ID=$1
CONTRACT_ADDRESS="0x..."

# Query smart contract via RPC
METADATA=$(cast call $CONTRACT_ADDRESS "assets(uint256)" $TOKEN_ID)
CREATOR=$(echo $METADATA | jq -r '.creator')
IPFS_HASH=$(echo $METADATA | jq -r '.ipfsHash')
MINT_TIMESTAMP=$(echo $METADATA | jq -r '.mintTimestamp')

# Embed in video file
ffmpeg -i input.mp4 \
  -metadata title="Token #$TOKEN_ID" \
  -metadata artist="$CREATOR" \
  -metadata comment="IPFS: $IPFS_HASH | Contract: $CONTRACT_ADDRESS | Token: $TOKEN_ID" \
  -metadata date="$MINT_TIMESTAMP" \
  -metadata blockchain="Ethereum" \
  -c copy output.mp4
```

### Decentralized Storage Strategy

**Multi-Tier Storage:**
1. **Hot storage (CDN):** Recently accessed, high-demand content
2. **Warm storage (S3):** Archive content, infrequent access
3. **Cold storage (IPFS/Arweave):** Permanent, decentralized backup

**IPFS Pinning Service:**
- Pinata or Infura for guaranteed availability
- Redundant pinning across multiple nodes
- Automatic re-pinning on node failures
- CID verification against blockchain records

---

## Encoder Development: Custom FFmpeg Pipelines

### Advanced Encoding Patterns

**1. Adaptive Multi-Bitrate (ABR) Generation**
```bash
#!/bin/bash
# Generate HLS playlist with multiple quality tiers

INPUT="$1"
OUTPUT_DIR="$2"

ffmpeg -i "$INPUT" \
  -filter_complex \
  "[0:v]split=4[v1][v2][v3][v4]; \
   [v1]scale=w=1920:h=1080[v1out]; \
   [v2]scale=w=1280:h=720[v2out]; \
   [v3]scale=w=854:h=480[v3out]; \
   [v4]scale=w=640:h=360[v4out]" \
  -map "[v1out]" -c:v:0 libx264 -b:v:0 5000k -maxrate 5350k -bufsize 7500k \
  -map "[v2out]" -c:v:1 libx264 -b:v:1 2800k -maxrate 2996k -bufsize 4200k \
  -map "[v3out]" -c:v:2 libx264 -b:v:2 1400k -maxrate 1498k -bufsize 2100k \
  -map "[v4out]" -c:v:3 libx264 -b:v:3 800k -maxrate 856k -bufsize 1200k \
  -map a:0 -map a:0 -map a:0 -map a:0 \
  -c:a aac -b:a 128k -ac 2 \
  -f hls \
  -hls_time 6 \
  -hls_playlist_type vod \
  -hls_flags independent_segments \
  -hls_segment_type mpegts \
  -master_pl_name master.m3u8 \
  -var_stream_map "v:0,a:0 v:1,a:1 v:2,a:2 v:3,a:3" \
  "$OUTPUT_DIR/stream_%v/index.m3u8"
```

**2. Smart Watermarking Based on Token Ownership**
```bash
#!/bin/bash
# Apply watermark only if user doesn't own NFT

TOKEN_ID=$1
USER_ADDRESS=$2
INPUT=$3
OUTPUT=$4

# Check ownership via smart contract
OWNS_TOKEN=$(cast call 0x... "ownerOf(uint256)" $TOKEN_ID | grep -i $USER_ADDRESS)

if [ -z "$OWNS_TOKEN" ]; then
  # Apply watermark for non-owners
  ffmpeg -i "$INPUT" \
    -i watermark.png \
    -filter_complex "[0:v][1:v]overlay=W-w-10:H-h-10:enable='between(t,0,999999)'" \
    -c:a copy \
    "$OUTPUT"
else
  # No watermark for owners
  ffmpeg -i "$INPUT" -c copy "$OUTPUT"
fi
```

**3. Live Coding Performance Recorder**
```bash
#!/bin/bash
# Record TidalCycles + Hydra session with metadata

SESSION_NAME="$1"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Start SuperCollider audio capture
ffmpeg -f avfoundation -i ":BlackHole 2ch" \
  -c:a flac -ar 48000 \
  "/tmp/audio_${TIMESTAMP}.flac" &
AUDIO_PID=$!

# Capture Hydra visual output (Chrome canvas)
ffmpeg -f avfoundation -framerate 30 -i "1:none" \
  -c:v libx264 -preset ultrafast -crf 18 \
  "/tmp/video_${TIMESTAMP}.mp4" &
VIDEO_PID=$!

echo "Recording started. Press Ctrl+C to stop..."
trap "kill $AUDIO_PID $VIDEO_PID; wait; echo 'Stopped.'" INT

wait

# Merge and add metadata
ffmpeg -i "/tmp/video_${TIMESTAMP}.mp4" \
  -i "/tmp/audio_${TIMESTAMP}.flac" \
  -c:v copy -c:a aac -b:a 320k \
  -metadata title="$SESSION_NAME" \
  -metadata artist="NLS Records" \
  -metadata genre="Live Coding" \
  -metadata date="$(date +%Y-%m-%d)" \
  -metadata comment="TidalCycles + Hydra session" \
  "output/${SESSION_NAME}_${TIMESTAMP}.mp4"

rm /tmp/audio_${TIMESTAMP}.flac /tmp/video_${TIMESTAMP}.mp4
```

**4. Batch Metadata Injection from CSV**
```python
#!/usr/bin/env python3
import csv
import subprocess
import sys

def embed_metadata(input_file, output_file, metadata):
    """Embed metadata using ffmpeg"""
    cmd = ['ffmpeg', '-i', input_file]
    
    # Add metadata flags
    for key, value in metadata.items():
        cmd.extend(['-metadata', f'{key}={value}'])
    
    cmd.extend(['-c', 'copy', output_file])
    
    subprocess.run(cmd, check=True)

def process_batch(csv_file):
    """Process batch of files with metadata from CSV"""
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            input_file = row.pop('input_file')
            output_file = row.pop('output_file')
            
            print(f"Processing: {input_file}")
            embed_metadata(input_file, output_file, row)
            print(f"✓ Completed: {output_file}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: ./batch_metadata.py metadata.csv")
        sys.exit(1)
    
    process_batch(sys.argv[1])
```

**Example CSV format:**
```csv
input_file,output_file,title,artist,album,date,label,genre,comment
raw/track01.mp4,final/track01.mp4,Algorithmic Dreams,NLS Records,Genesis,2026,NLS,Electronic,Smart Contract: 0x123...
raw/track02.mp4,final/track02.mp4,Recursive Patterns,NLS Records,Genesis,2026,NLS,Electronic,Smart Contract: 0x456...
```

### Custom FFmpeg Filters

**1. Content-Aware Encoding**
```bash
# Analyze scene complexity and adjust encoding parameters
ffmpeg -i input.mp4 \
  -vf "select='gt(scene,0.4)',metadata=print:file=scenes.txt" \
  -vsync vfr -f null -

# Use scene data to create variable bitrate encoding
# (High motion scenes get higher bitrate allocation)
```

**2. Audio Normalization Pipeline**
```bash
# Two-pass loudness normalization to EBU R128 standard
ffmpeg -i input.mp4 -af loudnorm=print_format=json -f null - 2>&1 | \
  grep -A 12 "loudnorm" > loudness.json

INPUT_I=$(jq -r '.input_i' loudness.json)
INPUT_TP=$(jq -r '.input_tp' loudness.json)
INPUT_LRA=$(jq -r '.input_lra' loudness.json)
INPUT_THRESH=$(jq -r '.input_thresh' loudness.json)

ffmpeg -i input.mp4 \
  -af loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=$INPUT_I:measured_TP=$INPUT_TP:measured_LRA=$INPUT_LRA:measured_thresh=$INPUT_THRESH \
  -c:v copy -c:a aac -b:a 320k \
  output.mp4
```

---

## Performance Optimization Strategies

### 1. Hardware Acceleration

**VideoToolbox (macOS):**
```bash
ffmpeg -hwaccel videotoolbox -i input.mp4 \
  -c:v h264_videotoolbox -b:v 5M \
  -c:a copy output.mp4
```

**NVENC (NVIDIA GPUs):**
```bash
ffmpeg -hwaccel cuda -hwaccel_output_format cuda -i input.mp4 \
  -c:v h264_nvenc -preset p7 -b:v 5M \
  -c:a copy output.mp4
```

**QSV (Intel Quick Sync):**
```bash
ffmpeg -hwaccel qsv -c:v h264_qsv -i input.mp4 \
  -c:v h264_qsv -preset veryfast -b:v 5M \
  -c:a copy output.mp4
```

### 2. Parallel Processing

**GNU Parallel for Batch Jobs:**
```bash
find /input -name "*.mp4" | \
  parallel -j 8 'ffmpeg -i {} -c:v libx264 -crf 23 /output/{/.}_encoded.mp4'
```

**Job Distribution Across Multiple Machines:**
```bash
# Master node
cat file_list.txt | parallel -S server1,server2,server3 \
  'ffmpeg -i {} -c:v libx264 -preset medium /shared/{/.}_encoded.mp4'
```

### 3. Resource Management

**CPU/Memory Limits (Docker):**
```yaml
# docker-compose.yml
services:
  encoder:
    image: ffmpeg:latest
    deploy:
      resources:
        limits:
          cpus: '4.0'
          memory: 8G
        reservations:
          cpus: '2.0'
          memory: 4G
```

**Process Priority:**
```bash
# Lower priority for batch jobs
nice -n 19 ffmpeg -i input.mp4 -c:v libx264 output.mp4
```

---

## Monitoring & Observability

### Metrics Collection

**FFmpeg Progress Parsing:**
```python
import subprocess
import re

def track_progress(input_file):
    cmd = ['ffmpeg', '-i', input_file, '-c:v', 'libx264', 'output.mp4']
    
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True
    )
    
    for line in process.stdout:
        # Parse progress: frame= 1234 fps= 30 time=00:01:23
        match = re.search(r'time=(\d+):(\d+):(\d+)', line)
        if match:
            h, m, s = map(int, match.groups())
            total_seconds = h * 3600 + m * 60 + s
            print(f"Progress: {total_seconds}s encoded")
            
            # Send to monitoring system (Prometheus, CloudWatch, etc.)
            # metrics.gauge('encoding.progress', total_seconds)
```

**System Resource Monitoring:**
```bash
# Track CPU, memory, disk I/O during encoding
vmstat 1 > /tmp/resources.log &
VMSTAT_PID=$!

ffmpeg -i input.mp4 -c:v libx264 output.mp4

kill $VMSTAT_PID
```

### Alerting

**Failed Job Detection:**
```bash
#!/bin/bash
ffmpeg -i input.mp4 -c:v libx264 output.mp4

if [ $? -ne 0 ]; then
  # Send alert
  curl -X POST https://hooks.slack.com/... \
    -d '{"text":"Encoding failed: input.mp4"}'
fi
```

---

## Scalability & Future Architecture

### Kubernetes-Based Processing

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: video-encoding-job
spec:
  parallelism: 10
  completions: 100
  template:
    spec:
      containers:
      - name: ffmpeg-encoder
        image: jrottenberg/ffmpeg:4.4-alpine
        command: ["ffmpeg"]
        args: ["-i", "$(INPUT_URL)", "-c:v", "libx264", "$(OUTPUT_URL)"]
        resources:
          requests:
            memory: "4Gi"
            cpu: "2"
          limits:
            memory: "8Gi"
            cpu: "4"
      restartPolicy: OnFailure
```

### Serverless Encoding (AWS Lambda)

```javascript
// Lambda function for lightweight encoding tasks
const { spawn } = require('child_process');
const AWS = require('aws-sdk');
const s3 = new AWS.S3();

exports.handler = async (event) => {
    const bucket = event.Records[0].s3.bucket.name;
    const key = event.Records[0].s3.object.key;
    
    // Download from S3
    const inputFile = `/tmp/input.mp4`;
    await s3.getObject({ Bucket: bucket, Key: key })
        .promise()
        .then(data => fs.writeFileSync(inputFile, data.Body));
    
    // Run ffmpeg (included in Lambda layer)
    const outputFile = `/tmp/output.mp4`;
    await new Promise((resolve, reject) => {
        const ffmpeg = spawn('ffmpeg', [
            '-i', inputFile,
            '-c:v', 'libx264',
            '-preset', 'veryfast',
            '-crf', '23',
            outputFile
        ]);
        
        ffmpeg.on('close', resolve);
        ffmpeg.on('error', reject);
    });
    
    // Upload result
    await s3.putObject({
        Bucket: bucket,
        Key: key.replace('input/', 'output/'),
        Body: fs.readFileSync(outputFile)
    }).promise();
    
    return { statusCode: 200 };
};
```

---

## Contact & Technical Leadership

Available for consulting and C-level positions requiring:
- Distributed system architecture
- Multimedia processing pipeline design
- Custom encoder development
- Smart contract + media integration
- Infrastructure optimization and scaling

**Profile:** x.com/nlsrecords  
**GitHub:** [system architecture examples]  
**Licensing:** MIT/GNU for open source projects
