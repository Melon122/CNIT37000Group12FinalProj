"""PERSON 3. Classical substitution attack: frequency-analysis start + hill climbing with quadgram scores.
Usage: python attacks/substitution_attack.py data/train_corpus.txt
(train_corpus.txt = a DIFFERENT book from the one used to build the dataset)
Output: results/classical_substitution.csv
"""
import csv, sys, time, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from collections import Counter
from common import ALPHA, QuadgramScorer, sub_decrypt

ENGLISH_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"

def freq_start_key(ct):
    """Initial guess: map most common ciphertext letter -> E, next -> T, ..."""
    order = [c for c, _ in Counter(ct).most_common()] + [c for c in ALPHA if c not in ct]
    key = [""] * 26
    for plain, cipher in zip(ENGLISH_ORDER, order):
        key[ALPHA.index(plain)] = cipher
    return "".join(key)

def hill_climb(ct, scorer, start_key, iters=3000):
    key = list(start_key); best = scorer.score(sub_decrypt(ct, "".join(key))); stale = 0
    while stale < iters:
        a, b = random.sample(range(26), 2)
        key[a], key[b] = key[b], key[a]
        s = scorer.score(sub_decrypt(ct, "".join(key)))
        if s > best: best, stale = s, 0
        else: key[a], key[b] = key[b], key[a]; stale += 1
    return "".join(key), best

def break_substitution(ct, scorer, restarts=8):
    best_key, best_score = None, float("-inf")
    for i in range(restarts):
        start = freq_start_key(ct) if i == 0 else "".join(random.sample(ALPHA, 26))
        k, s = hill_climb(ct, scorer, start)
        if s > best_score: best_key, best_score = k, s
    return best_key, sub_decrypt(ct, best_key)

if __name__ == "__main__":
    random.seed(1)
    scorer = QuadgramScorer(sys.argv[1])
    rows = [r for r in csv.DictReader(open("data/dataset.csv")) if r["cipher"] == "substitution"]
    out = []
    for r in rows:
        t = time.time()
        key, pt = break_substitution(r["ciphertext"], scorer)
        out.append(dict(id=r["id"], method="classical", recovered_key=key, recovered_plaintext=pt, time_sec=round(time.time() - t, 3)))
        print(f"  sample {r['id']} done")
    os.makedirs("results", exist_ok=True)
    with open("results/classical_substitution.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
    print(f"Done: {len(out)} samples -> results/classical_substitution.csv")
