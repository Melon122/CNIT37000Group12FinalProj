"""PERSON 5. Merges all results, computes metrics, makes tables and charts.
Usage: python evaluate.py
Output: results/summary.csv, results/accuracy_<cipher>.png
"""
import csv, glob, os
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def char_accuracy(true, guess):
    if not true: return 0.0
    return sum(a == b for a, b in zip(true, guess)) / len(true)

data = pd.read_csv("data/dataset.csv", dtype=str)
res = pd.concat([pd.read_csv(f, dtype=str) for f in glob.glob("results/*.csv")
                 if os.path.basename(f) not in ("summary.csv", "all_results.csv")])
df = res.merge(data, on="id")
df["recovered_plaintext"] = df["recovered_plaintext"].fillna("")
df["accuracy"] = [char_accuracy(t, g) for t, g in zip(df.plaintext, df.recovered_plaintext)]
df["key_correct"] = df.key == df.recovered_key.fillna("")
df["success"] = df.accuracy >= 0.95
df["length"] = df.length.astype(int)
df["time_sec"] = pd.to_numeric(df.time_sec, errors="coerce")
df.to_csv("results/all_results.csv", index=False)

summary = (df.groupby(["cipher", "method", "length"])
             .agg(samples=("id", "count"), mean_accuracy=("accuracy", "mean"),
                  success_rate=("success", "mean"), key_correct_rate=("key_correct", "mean"),
                  mean_time_sec=("time_sec", "mean")).round(3).reset_index())
summary.to_csv("results/summary.csv", index=False)
print(summary.to_string(index=False))

for cipher in summary.cipher.unique():
    plt.figure(figsize=(6, 4))
    for method, g in summary[summary.cipher == cipher].groupby("method"):
        plt.plot(g.length, g.mean_accuracy * 100, marker="o", label=method)
    plt.xscale("log"); plt.xticks([100, 300, 1000], ["100", "300", "1000"])
    plt.ylim(0, 105); plt.xlabel("Ciphertext length (letters)"); plt.ylabel("Mean character accuracy (%)")
    plt.title(f"{cipher.capitalize()}: AI vs classical"); plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
    plt.savefig(f"results/accuracy_{cipher}.png", dpi=150); plt.close()
print("Charts saved to results/")
