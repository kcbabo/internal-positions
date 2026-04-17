# internal-positions

Internal allocations, offset strategies, performance, and research knowledge MCP tool server for the kagent GDC demo.

## Tools

- **allocations-query** - Query current allocations, offset ratios, exposure levels, and performance
- **internal-research-kb** - Query proprietary analyst research notes and internal forecasts
- **partner-exposure** - Query aggregated partner exposure across operating groups
- **concentration-analysis** - Analyze collection concentration by subject, region, and delivery window
- **policy-flag-check** - Check operations against allocation limits, policy thresholds, and restricted lists

## Usage

```bash
# Stdio mode (default)
python src/main.py

# HTTP mode
python src/main.py --transport http --host 0.0.0.0 --port 3000
```

## Docker

```bash
docker buildx build --platform linux/amd64,linux/arm64 -t docker.io/kcbabo/internal-positions:0.1.0 --push .
```
