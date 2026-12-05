import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
df = pd.DataFrame({
    "files_changed": rng.integers(1, 40, n),
    "lines_changed": rng.integers(5, 1500, n),
    "deps_updated": rng.integers(0, 8, n),
    "test_duration_trend": rng.normal(0.15, 0.35, n).clip(-0.8, 1.5),
    "author_recent_commits": rng.integers(0, 30, n),
})
score = (0.04 * df.files_changed + 0.0015 * df.lines_changed
         + 0.25 * df.deps_updated + 0.55 * df.test_duration_trend
         - 0.025 * df.author_recent_commits - 3.2
         + rng.normal(0, 0.25, n))
probability = 1 / (1 + np.exp(-score))
df["failed"] = (rng.random(n) < probability).astype(int)
df.to_csv("ml/build_history.csv", index=False)

rows = []
for test, chance in {"test_orders": 0.0, "test_inventory": 0.0,
                     "test_api": 0.34, "test_database": 0.42,
                     "test_payment": 0.28}.items():
    for run in range(1, 21):
        rows.append({"test": test, "run": run,
                     "result": "fail" if rng.random() < chance else "pass"})
pd.DataFrame(rows).to_csv("ml/test_runs.csv", index=False)
print("Generated 600 build records and 100 test-run records.")
