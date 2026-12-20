# Roman Urdu vs. Urdu Script: Sentiment Classification with Full Fine Tuning and LoRA

CS 5316 Natural Language Processing, LUMS, Fall 2026 · Group 29
M. Maaz Adil (27100161), M. Abubakar (27100165), Alishba Inayat (26100030), Arooj Fatima (29100059)

**Question:** do multilingual models do as well on Roman Urdu sentiment classification as on Urdu script, and how does LoRA compare with full fine tuning in each script?

We built a paired dataset of 3,000 RUSAD reviews where every review exists in both scripts with the same id, label and split, then fine tuned XLM-R and mBERT (full fine tuning and LoRA, 3 seeds each) and compared them with a zero shot LLM.

## Main results (test accuracy, 2,400 training reviews, mean ± std over 3 seeds)

| Model | Method | Trained params | Roman Urdu | Urdu script | p (McNemar) |
|---|---|---|---|---|---|
| XLM-R base | Full fine tuning | 278M | 73.9 ± 1.3 | **83.4 ± 0.2** | 0.0008 |
| XLM-R base | LoRA (r = 8) | 0.89M | 74.3 ± 1.3 | 80.8 ± 2.4 | 0.004 |
| mBERT base | Full fine tuning | 178M | 73.2 ± 0.5 | 79.7 ± 1.8 | 0.03 |
| mBERT base | LoRA (r = 8) | 0.30M | 70.2 ± 1.6 | 70.0 ± 2.0 | 0.73 |
| Gemini 3.5 Flash Lite | Zero shot | 0 | 89.3 | 90.0 | 0.75 |

- **H1 (Urdu script > Roman Urdu):** supported in 3 of 4 fine tuned setups, by 6.5 to 9.5 points.
- **H2 (LoRA ≈ full fine tuning):** holds for XLM-R (within 3 points), not for mBERT (up to 10 points behind).
- XLM-R splits Urdu script into fewer tokens per word (1.31) than Roman Urdu (1.48); mBERT does not (1.71 vs 1.65).

Full tables are in `results/tables/` and figures in `results/figures/`.

## Repository layout

| Path | Contents |
|---|---|
| `data/raw/` | Original RUSAD file (`Dataset 11000 Reviews.tsv`), never edited |
| `data/processed/` | `roman_{train,val,test}.csv` and `urdu_{train,val,test}.csv` (columns `id,text,label`; same ids in both scripts; 2,400 / 300 / 300, balanced) and `cleaning_log.csv` |
| `data/conversion_trial/` | The 200 review conversion trial, the conversion rules (`conversion_prompt.md`) and the check guide |
| `data/conversion_full/` | All 3,000 reviews in both scripts side by side, the 50 review human spot check (44 OK, 5 minor, 1 wrong) and notes on how the conversion was done |
| `notebooks/` | Colab notebooks, in the order they were run (below) |
| `src/` | `clean_data.py`, the cleaning script used by notebook 01 |
| `results/runs.csv` | One row per fine tuning run (32 runs: 24 main + 8 with 500 reviews) |
| `results/runs_long.csv` | Longer training check (16 runs, up to 12 epochs) |
| `results/zero_shot.csv` | Zero shot Gemini scores, prompt in `zero_shot_prompt.txt` |
| `results/predictions/`, `results/predictions_long/` | Test set predictions of every run |
| `results/tables/`, `results/figures/` | Output of notebook 06 |

## Notebooks

| Notebook | What it does | Runtime |
|---|---|---|
| `01_data_cleaning.ipynb` | Cleans RUSAD (11,000 → 10,452 rows), takes a balanced sample of 3,000, makes the 80/10/10 split with seed 42 | CPU |
| `03_urdu_conversion.ipynb` | Our first plan for converting Roman Urdu to Urdu script with the Gemini API. **The final Urdu files were not made with it**: all 3,000 reviews were converted by Claude (Opus 5.5) with the same rules, see `data/conversion_full/README.md` | CPU |
| `04_run_experiments.ipynb` | Every fine tuning run (XLM-R and mBERT, full fine tuning and LoRA, both scripts, 3 seeds, plus 500 review runs). Resumable; saves each run to Drive and GitHub. Set `LONG_CHECK = True` for the 12 epoch check | T4 GPU |
| `05_zero_shot_both_scripts.ipynb` | Zero shot Gemini on both test sets | CPU |
| `06_analysis.ipynb` | Tables, figures, token counts, McNemar tests and error analysis from the saved results | CPU |

## Reproducing

1. Open a notebook in Google Colab (`File > Open notebook > GitHub`).
2. Add `GITHUB_TOKEN` (and `GEMINI_API_KEY` for notebook 05) in Colab's Secrets panel and turn on notebook access.
3. Fill in the settings cell at the top and choose **Runtime → Run all**.

Training settings (same for every run): AdamW, weight decay 0.01, linear schedule with 10% warmup, batch 16, max length 128, fp16, gradient clipping 1.0, learning rate 2e-5 (full) and 2e-4 (LoRA), LoRA rank 8, alpha 16, dropout 0.1 on query and value. Up to 6 epochs with early stopping (patience 2) on validation macro F1; the test score is taken at the best validation epoch.

To run the cleaning script locally:

```bash
pip install -r requirements.txt
python src/clean_data.py
```

## Data

RUSAD: K. Mehmood, D. Essam and K. Shafi, "Sentiment analysis system for Roman Urdu", 2018 (UCI Machine Learning Repository). The Urdu script versions in `data/processed/urdu_*.csv` were made by an LLM and checked automatically and on a 50 review human sample. They are a careful conversion of real Roman Urdu text, not independently collected Urdu script text.
