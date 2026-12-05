import os
import subprocess
import sys
import joblib
import pandas as pd

FEATURES = ["files_changed", "lines_changed", "deps_updated",
            "test_duration_trend", "author_recent_commits"]


def diff_features(base):
    text = subprocess.run(["git", "diff", "--numstat", f"{base}...HEAD"],
                          capture_output=True, text=True, check=True).stdout
    count, added, deps = 0, 0, 0
    for row in text.splitlines():
        parts = row.split("\t")
        if len(parts) != 3:
            continue
        plus, _, path = parts
        count += 1
        if plus.isdigit():
            added += int(plus)
        if path == "requirements.txt":
            deps += int(plus) if plus.isdigit() else 1
    return {"files_changed": count, "lines_changed": added,
            "deps_updated": deps, "test_duration_trend": min(1.5, added / 1000),
            "author_recent_commits": 5}


base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
features = diff_features(base)
model = joblib.load("ml/model.joblib")
X = pd.DataFrame([[features[k] for k in FEATURES]], columns=FEATURES)
prob = float(model.predict_proba(X)[0][1])
level = "LOW" if prob < 0.30 else "MEDIUM" if prob < 0.60 else "HIGH"
reasons = sorted(features.items(), key=lambda pair: pair[1], reverse=True)[:2]
body = (f"## Build risk: {level} ({prob:.3f})\n\nTop signals:\n"
        + "\n".join(f"- {k}: {v}" for k, v in reasons) + "\n")
print(f"Build risk: {level} ({prob:.3f})")
print("Top 2 reasons:", reasons)
open("risk_comment.md", "w", encoding="utf-8").write(body)
open("risk_level.txt", "w", encoding="utf-8").write(level + "\n")
if os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
        handle.write(f"level={level}\n")
