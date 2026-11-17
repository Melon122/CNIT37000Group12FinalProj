"""Shared helpers used by every script. Do not change function names."""
import math, re, string
from collections import Counter

ALPHA = string.ascii_uppercase

def clean(text):
    """Keep only A-Z, uppercase, no spaces."""
    return re.sub(r"[^A-Z]", "", text.upper())

# ---------- Vigenere ----------
def vigenere_encrypt(pt, key):
    return "".join(ALPHA[(ALPHA.index(c) + ALPHA.index(key[i % len(key)])) % 26] for i, c in enumerate(pt))

def vigenere_decrypt(ct, key):
    return "".join(ALPHA[(ALPHA.index(c) - ALPHA.index(key[i % len(key)])) % 26] for i, c in enumerate(ct))

# ---------- Substitution ----------
# key = 26-letter string: key[i] is what plaintext letter ALPHA[i] becomes
def sub_encrypt(pt, key):
    return pt.translate(str.maketrans(ALPHA, key))

def sub_decrypt(ct, key):
    return ct.translate(str.maketrans(key, ALPHA))

# ---------- English scoring (quadgrams) ----------
class QuadgramScorer:
    """Log-probability of text being English, trained on a corpus file."""
    def __init__(self, corpus_path):
        text = clean(open(corpus_path, encoding="utf-8", errors="ignore").read())
        counts = Counter(text[i:i+4] for i in range(len(text) - 3))
        total = sum(counts.values())
        self.logp = {q: math.log10(c / total) for q, c in counts.items()}
        self.floor = math.log10(0.01 / total)

    def score(self, text):
        lp, fl = self.logp, self.floor
        return sum(lp.get(text[i:i+4], fl) for i in range(len(text) - 3))

# Standard English letter frequencies (A..Z), percent
ENGLISH_FREQ = [8.17,1.49,2.78,4.25,12.70,2.23,2.02,6.09,6.97,0.15,0.77,4.03,2.41,
                6.75,7.51,1.93,0.10,5.99,6.33,9.06,2.76,0.98,2.36,0.15,1.97,0.07]
