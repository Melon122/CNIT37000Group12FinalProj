"""PERSON 1. Builds data/dataset.csv from a plain-text English book.
Usage: python make_dataset.py data/book.txt
"""
import csv, os, random, sys
from common import clean, vigenere_encrypt, sub_encrypt, ALPHA

LENGTHS = [100, 300, 1000]      # ciphertext lengths to test
SAMPLES_PER_LENGTH = 10         # samples per (cipher, length)
SEED = 344                      # fixed seed -> everyone gets the same dataset

def main(book):
    random.seed(SEED)
    text = clean(open(book, encoding="utf-8", errors="ignore").read())
    rows, n = [], 0
    for cipher in ["vigenere", "substitution"]:
        for L in LENGTHS:
            for _ in range(SAMPLES_PER_LENGTH):
                start = random.randint(0, len(text) - L - 1)
                pt = text[start:start + L]
                if cipher == "vigenere":
                    key = "".join(random.choice(ALPHA) for _ in range(random.randint(3, 12)))
                    ct = vigenere_encrypt(pt, key)
                else:
                    key = "".join(random.sample(ALPHA, 26))
                    ct = sub_encrypt(pt, key)
                n += 1
                rows.append(dict(id=n, cipher=cipher, key=key, length=L, plaintext=pt, ciphertext=ct))
    os.makedirs("data", exist_ok=True)
    with open("data/dataset.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    print(f"Wrote {len(rows)} samples to data/dataset.csv")

if __name__ == "__main__":
    main(sys.argv[1])
