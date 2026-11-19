"""PERSON 4. AI (LLM) attack. Two steps, works with ANY chatbot (no API key needed).

Step 1:  python ai/ai_solver.py prompts
         -> creates ai/prompts/<id>.txt  (5 samples per cipher+length)
         Paste each prompt into the LLM (NEW chat each time). Save the FULL reply as
         ai/responses/<id>.txt  and the seconds it took in ai/responses/<id>.time (optional).

Step 2:  python ai/ai_solver.py collect
         -> reads the replies, extracts KEY/PLAINTEXT lines -> results/ai.csv

Write in the report: model name + version, date, and that the prompt was identical for all samples.
"""
import csv, os, re, sys, random

PER_GROUP = 5
PROMPT = """You are a cryptanalyst. The following ciphertext was produced by a {cipher_desc}.
The plaintext is English text with all spaces and punctuation removed, uppercase A-Z only.
Recover the key and the plaintext. Do not ask questions; give your best attempt.

Ciphertext:
{ct}

End your answer with exactly these two lines:
KEY: <key>
PLAINTEXT: <plaintext with no spaces>
"""
DESC = {"vigenere": "Vigenere cipher with an unknown key of 3-12 letters",
        "substitution": "monoalphabetic substitution cipher (random 26-letter key)"}

def pick_samples():
    rows = list(csv.DictReader(open("data/dataset.csv")))
    random.seed(7)
    groups = {}
    for r in rows: groups.setdefault((r["cipher"], r["length"]), []).append(r)
    return [r for g in groups.values() for r in random.sample(g, min(PER_GROUP, len(g)))]

def make_prompts():
    os.makedirs("ai/prompts", exist_ok=True); os.makedirs("ai/responses", exist_ok=True)
    s = pick_samples()
    for r in s:
        open(f"ai/prompts/{r['id']}.txt", "w", encoding="utf-8").write(PROMPT.format(cipher_desc=DESC[r["cipher"]], ct=r["ciphertext"]))
    print(f"{len(s)} prompts written to ai/prompts/. Save replies to ai/responses/<id>.txt")

def collect():
    out = []
    for fn in sorted(os.listdir("ai/responses"), key=lambda x: int(x.split(".")[0]) if x[0].isdigit() else 0):
        if not fn.endswith(".txt"): continue
        rid = fn[:-4]; txt = open(f"ai/responses/{fn}", encoding="utf-8", errors="ignore").read()
        key = re.findall(r"KEY:\s*([A-Za-z]+)", txt)
        pt = re.findall(r"PLAINTEXT:\s*([A-Za-z ]+)", txt)
        tfile = f"ai/responses/{rid}.time"
        t = open(tfile).read().strip() if os.path.exists(tfile) else ""
        out.append(dict(id=rid, method="ai", recovered_key=key[-1].upper() if key else "",
                        recovered_plaintext=re.sub(r"[^A-Z]", "", pt[-1].upper()) if pt else "", time_sec=t))
    os.makedirs("results", exist_ok=True)
    with open("results/ai.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id","method","recovered_key","recovered_plaintext","time_sec"])
        w.writeheader(); w.writerows(out)
    print(f"Collected {len(out)} AI answers -> results/ai.csv")

if __name__ == "__main__":
    {"prompts": make_prompts, "collect": collect}[sys.argv[1]]()
