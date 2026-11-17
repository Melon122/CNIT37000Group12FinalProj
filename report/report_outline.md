# AI vs Classical Attacks on Vigenère and Substitution Ciphers
Team: (6 names) — CNIT 344

## 1. Introduction (½ page)
- Why classical ciphers still matter (teaching, foundations of cryptanalysis)
- Research question + what we did in one paragraph

## 2. Background (1 page) — every claim needs a source
- Vigenère cipher, Kasiski / Index of Coincidence (source: textbook)
- Substitution cipher, frequency analysis, hill climbing with n-gram scoring
- LLMs: what they are, why they might help (pattern / word recognition)

## 3. Method (1 page)
- Dataset: 2 Gutenberg books, 3 lengths (100/300/1000), 10 samples each, fixed seed
- Classical attacks: describe both scripts
- AI attack: model name + version + date, identical prompt (paste it in an appendix), 5 samples per group
- Metrics table

## 4. Results (1 page)
- Table from results/summary.csv
- Two charts: accuracy_vigenere.png, accuracy_substitution.png

## 5. Discussion (1 page)
- Which method won at each length, and why
- Did the AI hallucinate (plausible English that is wrong)? Give 1 example
- Time / cost comparison

## 6. Limitations
- Small sample size, one LLM, one language, AI tested on fewer samples

## 7. AI Usage Statement
- Which AI tools we used, for what (code help, prompts, writing), and how we checked it

## References
