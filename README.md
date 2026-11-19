# AI vs Classical Cipher Breaking (CNIT 370, Track B)

**Research question:** Can an AI (LLM) break Vigenère and substitution ciphers as well as
classical frequency attacks? How does ciphertext length affect each method?

All scripts are tested on Windows 11 (PowerShell) with Python 3.12, `pandas`, and `matplotlib`.
**Always run every command from the repository root folder.**

---

## Quick Setup (Windows 11 / PowerShell) — Everyone Do This First

1. **Check if Python is installed:**
   ```powershell
   py --version
   ```
   If `py` is not recognized, install Python 3.12, then close and reopen VS Code/PowerShell:
   ```powershell
   winget install -e --id Python.Python.3.12
   ```

2. **Create and activate the virtual environment (`.venv`):**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks activation, run this once and retry `.\.venv\Scripts\Activate.ps1`:)*
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
   ```

3. **Install required packages and verify imports:**
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python -c "import common, pandas, matplotlib; print('All imports OK')"
   ```

---

## Repository Structure & Shared Files

```text
.
├── common.py                  # Shared helpers (DO NOT edit without group approval)
├── make_dataset.py            # Person 1: generates data/dataset.csv
├── evaluate.py                # Person 5: merges results and generates charts
├── requirements.txt           # Python dependencies
├── attacks/
│   ├── vigenere_attack.py     # Person 2: classical Vigenère attack
│   └── substitution_attack.py # Person 3: classical substitution attack
├── ai/
│   ├── ai_solver.py           # Person 4: generates prompts & collects LLM replies
│   ├── prompts/               # 30 generated prompts (5 per cipher + length)
│   └── responses/             # Person 4 saves LLM replies (<id>.txt, <id>.time)
├── data/
│   ├── book.txt               # Source text for dataset generation
│   ├── train_corpus.txt       # Separate text for quadgram training (no overlap)
│   └── dataset.csv            # 60 shared test samples (DO NOT regenerate)
├── results/                   # Output CSVs and PNG charts
└── report/
    └── report_outline.md      # Person 6: final report draft
```

**Shared-file rule:** Do **not** modify `common.py`, `make_dataset.py`, `data/dataset.csv`, or CSV column names without coordinating with the group.

---

## Group Responsibilities (Scoped for ≤24 Hours per Person)

| Person | Role | Files to Use / Edit | Output Files |
|---|---|---|---|
| **Person 1** | Setup & Dataset | `make_dataset.py`, `data/book.txt`, `data/train_corpus.txt`, `README.md`, `requirements.txt` | `data/dataset.csv` (60 rows), `ai/prompts/` |
| **Person 2** | Classical Vigenère | `attacks/vigenere_attack.py`, `data/dataset.csv` | `results/classical_vigenere.csv` |
| **Person 3** | Classical Substitution | `attacks/substitution_attack.py`, `data/dataset.csv`, `data/train_corpus.txt` | `results/classical_substitution.csv` |
| **Person 4** | AI (LLM) Attack | `ai/ai_solver.py`, `ai/prompts/*.txt`, `ai/responses/` | `results/ai.csv` |
| **Person 5** | Evaluation & Charts | `evaluate.py`, `results/*.csv` | `results/all_results.csv`, `results/summary.csv`, `results/accuracy_*.png` |
| **Person 6** | Report & Slides | `report/report_outline.md`, `results/summary.csv`, `results/accuracy_*.png` | Final report & slides |

---

## Step-by-Step Execution by Role

### Person 1 — Repository Setup & Dataset (Complete)
1. Verified Python environment, `.venv`, `requirements.txt`, and `.gitignore`.
2. Prepared two non-overlapping English text files (`data/book.txt` and `data/train_corpus.txt`).
3. Generated the shared 60-sample dataset (`SEED = 344`) and 30 AI prompts:
   ```powershell
   python make_dataset.py data/book.txt
   python ai/ai_solver.py prompts
   ```

### Person 2 — Classical Vigenère Attack
1. Review `attacks/vigenere_attack.py` (Index of Coincidence → key length, chi-squared → key letters).
2. Run from the repo root:
   ```powershell
   python attacks/vigenere_attack.py
   ```
3. Verify `results/classical_vigenere.csv` (30 rows), commit, and push.
4. Write half a page for the report explaining the attack + 1 source.

### Person 3 — Classical Substitution Attack
1. Review `attacks/substitution_attack.py` (frequency start + hill climbing with quadgram scores).
2. Run from the repo root (~1–2 min):
   ```powershell
   python attacks/substitution_attack.py data/train_corpus.txt
   ```
3. Verify `results/classical_substitution.csv` (30 rows), commit, and push.
4. Write half a page for the report explaining the attack + 1 source.

### Person 4 — AI (LLM) Attack (30 Samples Total)
1. Prompts are already generated in `ai/prompts/` (or regenerate with `python ai/ai_solver.py prompts`).
2. For each of the 30 prompts: open a **new chat**, paste the prompt unchanged, and time the response.
   - Save the full reply to `ai/responses/<id>.txt`
   - Save the elapsed seconds to `ai/responses/<id>.time` (optional)
   - Use the **same model** for all 30 samples.
3. Collect results into `results/ai.csv`:
   ```powershell
   python ai/ai_solver.py collect
   ```
4. Record the model name/version, date, and any refusals or unusual behavior for the Discussion section. Commit and push `ai/responses/` and `results/ai.csv`.

### Person 5 — Evaluation & Charts
1. Pull all teammates' result CSVs (`git pull`), then run:
   ```powershell
   python evaluate.py
   ```
2. Verify outputs: `results/all_results.csv`, `results/summary.csv`, `results/accuracy_vigenere.png`, and `results/accuracy_substitution.png`.
3. Commit and push the results, and share the table and charts with Person 6.

### Person 6 — Report & Slides
1. Fill in `report/report_outline.md` (start Intro, Background, and Method early; add Results and Discussion once Person 5 pushes the outputs).

---

## Metrics (Computed by `evaluate.py`)

| Metric | Meaning |
|---|---|
| `mean_accuracy` | % of plaintext letters recovered correctly |
| `success_rate` | % of samples with ≥95% accuracy |
| `key_correct_rate` | % of samples where the exact key was recovered |
| `mean_time_sec` | Average time per sample (seconds) |

## Reference Test Run (Sample Text, Classical Only) — Your Numbers Will Differ

| Cipher | Length | Accuracy |
|---|---|---|
| Vigenère | 100 / 300 / 1000 | 51% / 100% / 100% |
| Substitution | 100 / 300 / 1000 | 23% / 67% / 100% |

Key idea for the Discussion: classical attacks need enough text for statistics to work.
Is the AI better on **short** texts (it can "guess words") or worse? That's your finding.