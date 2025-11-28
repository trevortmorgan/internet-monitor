# Internet Monitor

A Python script to monitor internet speed and connectivity using Speedtest.net.

## Setup

Install dependencies:
```bash
uv sync
```

## Configuration

Edit `config.json`:

```json
{
  "check_interval": 300,
  "log_file": "monitor.log"
}
```

- `check_interval`: Number of seconds between speed tests (default: 300 / 5 minutes)
  - **Note**: Speed tests take 10-30 seconds to run, so use intervals of 5+ minutes
- `log_file`: Path to the log file (default: monitor.log)

## Usage

Run the monitor:

```bash
uv run monitor.py
```

Press `Ctrl+C` to stop monitoring.

## Output

The script will:
- Run a full speed test every N seconds
- Display real-time results in the console
- Log all tests to `monitor.log` with timestamps
- Show download speed, upload speed, and ping for each test

Example output:
```
[2025-11-28 10:51:14] ✓ CONNECTED - Down: 250.45 Mbps | Up: 35.12 Mbps | Ping: 12.34ms
```

## Notes

- Uses Speedtest.net's official CLI library (no API key required)
- Each test takes 10-30 seconds depending on your connection speed
- Recommended interval: 5-10 minutes to avoid excessive testing
