# Git Project Archive & Prometheus Monitoring Manual

## Overview
This manual documents the process of archiving Git projects for website presentation and connecting them to Prometheus monitoring subsystem.

## Project Repository Links

### Active Projects
- **cursor-reconnect**: `/Users/nonlineari/Projects/cursor-reconnect`
  - Git URL: `git@github.com:yourusername/cursor-reconnect.git`
  
- **ffmpeg-subsys-brew-container**: `/Users/nonlineari/Projects/ffmpeg-subsys-brew-container`
  - Git URL: `git@github.com:yourusername/ffmpeg-subsys-brew-container.git`
  
- **grok-api-project**: `/Users/nonlineari/Projects/grok-api-project`
  - Git URL: `git@github.com:yourusername/grok-api-project.git`
  
- **NLS**: `/Users/nonlineari/Projects/NLS`
  - Git URL: `git@github.com:yourusername/NLS.git`
  
- **nlsrecords-executive-portfolio**: `/Users/nonlineari/Projects/nlsrecords-executive-portfolio`
  - Git URL: `git@github.com:yourusername/nlsrecords-executive-portfolio.git`
  
- **ocr-project**: `/Users/nonlineari/Projects/ocr-project`
  - Git URL: `git@github.com:yourusername/ocr-project.git`
  
- **TheFormat**: `/Users/nonlineari/Projects/TheFormat`
  - Git URL: `git@github.com:yourusername/TheFormat.git`

## Website Archive Structure

### HTML Template for Project Links
```html
<div class="project-archive">
  <h2>Project Repository Archive</h2>
  <ul class="projects">
    <li>
      <a href="https://github.com/yourusername/cursor-reconnect">cursor-reconnect</a>
      <span class="status" data-monitor="cursor-reconnect">●</span>
    </li>
    <li>
      <a href="https://github.com/yourusername/ffmpeg-subsys-brew-container">ffmpeg-subsys-brew-container</a>
      <span class="status" data-monitor="ffmpeg-subsys">●</span>
    </li>
    <!-- Add more projects -->
  </ul>
</div>
```

### CSS for Status Indicators
```css
.project-archive .status {
  margin-left: 10px;
  font-size: 20px;
}
.project-archive .status.healthy { color: #00ff00; }
.project-archive .status.warning { color: #ffaa00; }
.project-archive .status.error { color: #ff0000; }
.project-archive .status.unknown { color: #888888; }
```

## Prometheus Monitoring Integration

### 1. Install Prometheus
```bash
# macOS installation
brew install prometheus

# Verify installation
prometheus --version
```

### 2. Configure Prometheus

Create or edit `/opt/homebrew/etc/prometheus.yml`:

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  # Git repository monitoring
  - job_name: 'git_repos'
    static_configs:
      - targets: ['localhost:9100']
    
  # Node exporter for system metrics
  - job_name: 'node'
    static_configs:
      - targets: ['localhost:9100']
    
  # Custom application metrics
  - job_name: 'project_metrics'
    static_configs:
      - targets: ['localhost:8080']
```

### 3. Install Node Exporter
```bash
# Install node exporter for system metrics
brew install node_exporter

# Start node exporter
brew services start node_exporter
```

### 4. Start Prometheus
```bash
# Start Prometheus service
brew services start prometheus

# Or run manually
prometheus --config.file=/opt/homebrew/etc/prometheus.yml
```

### 5. Access Prometheus UI
- URL: `http://localhost:9090`
- Status page: `http://localhost:9090/targets`

## Custom Git Repository Exporter

Create a custom exporter script to monitor your Git repositories:

### Script: `git_repo_exporter.py`
```python
#!/usr/bin/env python3
from prometheus_client import start_http_server, Gauge
import subprocess
import time
import os

# Define metrics
repo_commits = Gauge('git_repo_commits', 'Number of commits', ['repo'])
repo_branches = Gauge('git_repo_branches', 'Number of branches', ['repo'])
repo_size = Gauge('git_repo_size_mb', 'Repository size in MB', ['repo'])

REPOS = {
    'cursor-reconnect': '/Users/nonlineari/Projects/cursor-reconnect',
    'ffmpeg-subsys': '/Users/nonlineari/Projects/ffmpeg-subsys-brew-container',
    'grok-api': '/Users/nonlineari/Projects/grok-api-project',
    'nls': '/Users/nonlineari/Projects/NLS',
    'portfolio': '/Users/nonlineari/Projects/nlsrecords-executive-portfolio',
    'ocr': '/Users/nonlineari/Projects/ocr-project',
    'theformat': '/Users/nonlineari/Projects/TheFormat',
}

def get_commit_count(repo_path):
    try:
        result = subprocess.run(
            ['git', 'rev-list', '--count', 'HEAD'],
            cwd=repo_path,
            capture_output=True,
            text=True
        )
        return int(result.stdout.strip())
    except:
        return 0

def get_branch_count(repo_path):
    try:
        result = subprocess.run(
            ['git', 'branch', '-a'],
            cwd=repo_path,
            capture_output=True,
            text=True
        )
        return len(result.stdout.strip().split('\n'))
    except:
        return 0

def get_repo_size(repo_path):
    try:
        result = subprocess.run(
            ['du', '-sm', repo_path],
            capture_output=True,
            text=True
        )
        return int(result.stdout.split()[0])
    except:
        return 0

def collect_metrics():
    for name, path in REPOS.items():
        if os.path.exists(path):
            repo_commits.labels(repo=name).set(get_commit_count(path))
            repo_branches.labels(repo=name).set(get_branch_count(path))
            repo_size.labels(repo=name).set(get_repo_size(path))

if __name__ == '__main__':
    # Start metrics server on port 8080
    start_http_server(8080)
    print("Git repository exporter running on :8080")
    
    while True:
        collect_metrics()
        time.sleep(60)  # Update every minute
```

### Run the Exporter
```bash
# Make executable
chmod +x git_repo_exporter.py

# Install dependencies
pip3 install prometheus_client

# Run the exporter
./git_repo_exporter.py
```

## Website Integration with Prometheus

### JavaScript to Fetch Metrics
```javascript
// Fetch project health status from Prometheus
async function updateProjectStatus() {
  try {
    const response = await fetch('http://localhost:9090/api/v1/query?query=up');
    const data = await response.json();
    
    data.result.forEach(metric => {
      const project = metric.metric.job;
      const status = metric.value[1] === '1' ? 'healthy' : 'error';
      
      const element = document.querySelector(`[data-monitor="${project}"]`);
      if (element) {
        element.className = `status ${status}`;
      }
    });
  } catch (error) {
    console.error('Failed to fetch metrics:', error);
  }
}

// Update every 30 seconds
setInterval(updateProjectStatus, 30000);
updateProjectStatus();
```

## Prometheus Queries for Projects

### Useful Queries
```promql
# Total commits across all repos
sum(git_repo_commits)

# Repos with more than 100 commits
git_repo_commits > 100

# Total repository size
sum(git_repo_size_mb)

# Repos by size (descending)
sort_desc(git_repo_size_mb)

# Average branches per repo
avg(git_repo_branches)
```

## System Architecture

```
┌─────────────────┐
│   Git Projects  │
│  (Local Repos)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Custom Exporter │
│   (Port 8080)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Prometheus    │
│   (Port 9090)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Website      │
│  (JS Frontend)  │
└─────────────────┘
```

## Deployment Checklist

- [ ] Install Prometheus
- [ ] Install Node Exporter
- [ ] Configure prometheus.yml
- [ ] Create custom Git exporter script
- [ ] Start all services
- [ ] Verify metrics at localhost:9090
- [ ] Update website HTML with project links
- [ ] Add JavaScript monitoring integration
- [ ] Test status indicators
- [ ] Document Git URLs for each project

## Maintenance

### Daily Tasks
- Check Prometheus targets status
- Verify all exporters are running
- Monitor disk space for metrics storage

### Weekly Tasks
- Review project metrics trends
- Update project list if new repos added
- Backup Prometheus data

### Monthly Tasks
- Update Git repository URLs
- Review and optimize queries
- Update documentation

## Troubleshooting

### Prometheus Not Starting
```bash
# Check logs
tail -f /opt/homebrew/var/log/prometheus.log

# Verify config
promtool check config /opt/homebrew/etc/prometheus.yml
```

### Exporter Connection Issues
```bash
# Test exporter endpoint
curl http://localhost:8080/metrics

# Check if port is in use
lsof -i :8080
```

### Metrics Not Updating
```bash
# Restart services
brew services restart prometheus
brew services restart node_exporter

# Restart custom exporter
pkill -f git_repo_exporter.py
./git_repo_exporter.py &
```

## License

MIT License (as per user preference)

## References

- Prometheus Documentation: https://prometheus.io/docs/
- Git Documentation: https://git-scm.com/doc
- Node Exporter: https://github.com/prometheus/node_exporter
