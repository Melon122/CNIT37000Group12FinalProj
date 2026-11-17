# AI vs Classical Cipher Breaking (CNIT 344, Track B)

**Research question:** Can an AI (LLM) break Vigenère and substitution ciphers as well as
classical frequency attacks? How does ciphertext length affect each method?

All code is tested and runs with Python 3 + `pandas` + `matplotlib`
(`pip install pandas matplotlib`). Run every command from this folder.

---

## Day 1 — Everyone (30 min meeting)
1. One person creates a GitHub repo, uploads this folder, and adds all 6 members.
2. Assign roles (below). Make a group chat.
3. Agree: **nobody changes `common.py` or the CSV column names** without telling the group.

## Day 1–2 — Person 1: Dataset
1. Go to https://www.gutenberg.org, download **two** different books as "Plain Text UTF-8".
   - Book A → save as `data/book.txt` (used to make the test samples)
   - Book B → save as `data/train_corpus.txt` (used to train the substitution scorer)
2. Delete the Gutenberg header/footer (license text at top and bottom) from both files.
3. Run: `python make_dataset.py data/book.txt`
4. Check `data/dataset.csv` has 60 rows, push it to GitHub, tell the group. ✅
   (Seed is fixed, so the dataset is reproducible.)

## Day 3–7 — Person 2: Vigenère classical attack
1. Read `attacks/vigenere_attack.py` and make sure you can explain every function
   (Index of Coincidence → key length, chi-squared → each key letter).
2. Run: `python attacks/vigenere_attack.py` → `results/classical_vigenere.csv`
3. Write half a page for the report: how the attack works + 1 source
   (e.g., Stallings textbook chapter on classical ciphers).

## Day 3–7 — Person 3: Substitution classical attack
1. Read `attacks/substitution_attack.py` (frequency start → hill climbing with quadgram scores).
2. Run: `python attacks/substitution_attack.py data/train_corpus.txt` (~1–2 min)
   → `results/classical_substitution.csv`
3. Write half a page for the report: how the attack works + 1 source.

## Day 3–7 — Person 4: AI attack
1. Run: `python ai/ai_solver.py prompts` → 30 prompts in `ai/prompts/`
2. For each prompt: open a **new chat** in the LLM, paste it, start a timer.
   Save the whole reply as `ai/responses/<id>.txt` and the seconds as `ai/responses/<id>.time`.
   Use the **same model** for all 30. Do not edit the prompt.
3. Run: `python ai/ai_solver.py collect` → `results/ai.csv`
4. Write down: model name/version, date, any refusals or weird behaviour (good for Discussion).

## Day 3–10 — Person 5: Evaluation and charts
1. Once any results file exists, run: `python evaluate.py`
2. Outputs: `results/summary.csv` (main table) and `results/accuracy_*.png` (charts).
3. Re-run after everyone finishes (Day 8–10). Send the table + charts to Person 6.

## Day 3–13 — Person 6: Report and slides
Fill `report/report_outline.md`. Start Intro, Background and Method on Day 3;
add Results/Discussion when Person 5 sends the numbers.

## Day 11–14 — Everyone
- Day 11–12: each person reviews the report section about their part.
- Day 13: practice presentation (each person presents their part).
- Day 14: buffer → submit.

---

## Metrics (computed by `evaluate.py`)
| Metric | Meaning |
|---|---|
| `mean_accuracy` | % of plaintext letters recovered correctly |
| `success_rate` | % of samples with ≥95% accuracy |
| `key_correct_rate` | % of samples where the exact key was recovered |
| `mean_time_sec` | average time per sample |

## Our test run (sample text, classical only) — your numbers will differ
| Cipher | Length | Accuracy |
|---|---|---|
| Vigenère | 100 / 300 / 1000 | 51% / 100% / 100% |
| Substitution | 100 / 300 / 1000 | 23% / 67% / 100% |

Key idea for the Discussion: classical attacks need enough text for statistics to work.
Is the AI better on **short** texts (it can "guess words") or worse? That's your finding.
