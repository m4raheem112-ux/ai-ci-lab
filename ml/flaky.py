
import pandas as pd


df = pd.read_csv("ml/test_runs.csv").sort_values(["test", "run"])
df["fail"] = (df.result == "fail").astype(int)


def flip_rate(series):
    return series.diff().fillna(0).ne(0).sum() / max(len(series) - 1, 1)


rates = df.groupby("test")["fail"].apply(flip_rate).sort_values(ascending=False)
print(rates.to_string())


with open("quarantine.txt", "w", encoding="utf-8") as handle:
    for name, rate in rates.items():
        if rate >= 0.20:
            handle.write(name + "\n")


print("Created quarantine.txt")
