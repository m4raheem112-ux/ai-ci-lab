import json
import statistics
import sys
import time
import tracemalloc
from app.orders import parse_orders

SAMPLE = [f"{i},item{i},{i % 5 + 1},{i * 0.5 + 1}" for i in range(5000)]
times = []
tracemalloc.start()
for _ in range(200):
    start = time.perf_counter()
    parse_orders(SAMPLE)
    times.append((time.perf_counter() - start) * 1000)
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
times.sort()
result = {"p95_ms": round(times[int(.95 * len(times)) - 1], 4),
          "p99_ms": round(times[int(.99 * len(times)) - 1], 4),
          "peak_memory_mb": round(peak / (1024 * 1024), 4),
          "mean_ms": round(statistics.mean(times), 4)}
target = sys.argv[1] if len(sys.argv) > 1 else "perf/current.json"
with open(target, "w", encoding="utf-8") as handle:
    json.dump(result, handle, indent=2)
print(json.dumps(result, indent=2))
