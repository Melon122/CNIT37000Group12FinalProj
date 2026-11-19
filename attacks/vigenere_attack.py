"""PERSON 2. Classical Vigenere attack: Index of Coincidence -> key length, chi-squared -> key.
Usage: python attacks/vigenere_attack.py
Output: results/classical_vigenere.csv
"""
import csv, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import ALPHA, ENGLISH_FREQ, vigenere_decrypt

def ioc(s):
    n = len(s)
    if n < 2: return 0
    return sum(s.count(c) * (s.count(c) - 1) for c in ALPHA) / (n * (n - 1))

def guess_key_length(ct, max_len=15):
    # average IoC of the columns for each candidate length; English ~0.066, random ~0.038
    scores = {}
    for L in range(1, max_len + 1):
        cols = [ct[i::L] for i in range(L)]
        scores[L] = sum(ioc(c) for c in cols) / L
    best = max(scores.values())
    # pick the SMALLEST length close to the best (avoids picking multiples like 2x, 3x)
    for L in sorted(scores):
        if scores[L] >= best * 0.9:
            return L

def best_shift(col):
    n = len(col)
    def chi2(shift):
        dec = [ALPHA[(ALPHA.index(c) - shift) % 26] for c in col]
        return sum((dec.count(ALPHA[i]) - n * ENGLISH_FREQ[i] / 100) ** 2 / (n * ENGLISH_FREQ[i] / 100) for i in range(26))
    return min(range(26), key=chi2)

def break_vigenere(ct):
    L = guess_key_length(ct)
    key = "".join(ALPHA[best_shift(ct[i::L])] for i in range(L))
    return key, vigenere_decrypt(ct, key)

if __name__ == "__main__":
    rows = [r for r in csv.DictReader(open("data/dataset.csv")) if r["cipher"] == "vigenere"]
    out = []
    for r in rows:
        t = time.time()
        key, pt = break_vigenere(r["ciphertext"])
        out.append(dict(id=r["id"], method="classical", recovered_key=key, recovered_plaintext=pt, time_sec=round(time.time() - t, 4)))
    os.makedirs("results", exist_ok=True)
    with open("results/classical_vigenere.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
    print(f"Done: {len(out)} samples -> results/classical_vigenere.csv")
