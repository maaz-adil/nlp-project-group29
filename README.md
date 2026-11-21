# Roman Urdu vs. Urdu Script Sentiment (CS 5316, Group 29)

Do multilingual models do as well on Roman Urdu sentiment classification as on Urdu script, and how does LoRA compare with full fine-tuning in each script?

## Folder layout

| Folder | What goes in it |
| --- | --- |
| `data/raw/` | The original RUSAD file (`Dataset 11000 Reviews.tsv`). Never edit it. |
| `data/processed/` | Cleaned splits: `roman_train.csv`, `roman_val.csv`, `roman_test.csv`, later the `urdu_` versions |
| `src/` | Reusable Python scripts (cleaning, training, evaluation) |
| `notebooks/` | Colab notebooks, one per task, named `NN_task_name.ipynb` |
| `results/` | `results_log.csv` and small output files. Charts go in `results/figures/` |
| `docs/` | Proposal, notes, progress updates |

Model checkpoints are too large for GitHub. They stay in the shared Google Drive folder, or are not saved at all.

## Shared rules

- **File format:** CSV with columns `id, text, label` (0 = negative, 1 = positive). Roman Urdu and Urdu-script files share the same `id`s.
- **Split:** 80/10/10, balanced, random seed 42.
- **Model:** `xlm-roberta-base` for both full fine-tuning and LoRA.
- **Settings:** 3 epochs, max length 128, learning rate 2e-5 (full) and 2e-4 (LoRA), LoRA rank 8.
- **Every run** gets one row in `results/results_log.csv`.

## How to work in this repo

1. **Pull before you start** (GitHub Desktop: "Fetch origin", then "Pull").
2. **Work on your own files.** Two people editing the same notebook at once causes conflicts that are hard to fix.
3. **Commit small and often**, with a clear message, e.g. `Add cleaning script` or `Zero-shot results on Roman Urdu`.
4. **Never commit** model files, API keys or tokens.

### From Colab

Store a GitHub token in Colab's Secrets panel (key icon on the left) as `GITHUB_TOKEN`, then:

```python
from google.colab import userdata
token = userdata.get("GITHUB_TOKEN")
!git clone https://{token}@github.com/OWNER/REPO.git
%cd REPO
!git config user.name "Your Name"
!git config user.email "you@example.com"
```

After your work:

```python
!git pull
!git add src/your_file.py results/results_log.csv
!git commit -m "Describe what you did"
!git push
```

For a notebook, `File > Save a copy in GitHub` also works.

## Running the cleaning step

```bash
pip install -r requirements.txt
python src/clean_data.py
```