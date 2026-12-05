
import json
import os
import sys

baseline = json.load(open("perf/baseline.json", encoding="utf-8"))
current = json.load(open("perf/current.json", encoding="utf-8"))

limits = {
    "p95_ms": float(os.getenv("P95_LIMIT_PCT", "10")),
    "p99_ms": float(os.getenv("P99_LIMIT_PCT", "20")),
    "peak_memory_mb": float(os.getenv("MEMORY_LIMIT_PCT", "15")),
}

failed = False

for key, limit in limits.items():
    before, after = float(baseline[key]), float(current[key])
    change = ((after - before) / before * 100) if before else 0

    print(
        f"{key}: baseline={before:.4f}, current={after:.4f}, "
        f"change={change:.2f}% (limit {limit}%)"
    )

    failed |= change > limit

if failed:
    print("Performance regression detected.")
    sys.exit(1)

print("Performance OK")
