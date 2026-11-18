"""Clean RUSAD and make balanced Roman Urdu train/val/test splits.

Run from the repo root:  python src/clean_data.py
Put the raw file at:     data/raw/Dataset 11000 Reviews.tsv

Spelling is never changed: Roman Urdu spelling variation is what we study.
"""
import re
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

RAW = Path("data/raw/Dataset 11000 Reviews.tsv")
OUT = Path("data/processed")
SEED, PER_CLASS = 42, 1500
MIN_WORDS, MAX_WORDS = 3, 100          # check the printed length stats, then adjust
LABEL_FIXES = {}                       # add typos you find, e.g. {"neative": "negative"}

# 1. load (tab-separated: label first, review second)
df = pd.read_csv(RAW, sep="\t", header=None, names=["label", "text"],
                 encoding="utf-8", quoting=3, on_bad_lines="warn")
if str(df.iloc[0]["label"]).strip().lower() not in ["positive", "negative"]:
    df = df.iloc[1:]                   # first row was a header
df = df[["text", "label"]].copy()
print(df.head(10), "\nshape:", df.shape)
log = [("raw", len(df))]

# 2. labels
df["label"] = df["label"].astype(str).str.strip().str.lower()
print("\nlabel values:\n", df["label"].value_counts())
df["label"] = df["label"].replace(LABEL_FIXES)
df = df[df["label"].isin(["positive", "negative"])].copy()
df["label"] = df["label"].map({"negative": 0, "positive": 1})
log.append(("labels fixed", len(df)))

# 3 + 4. strip junk, then drop rows that are empty
def clean(t: str) -> str:
    t = re.sub(r"http\S+|www\.\S+", " ", t)
    t = re.sub(r"@\w+", " ", t)
    t = re.sub(r"&\w+;", " ", t)
    return re.sub(r"\s+", " ", t).strip()

df["text"] = df["text"].fillna("").astype(str).apply(clean)
df = df[df["text"] != ""].copy()
log.append(("cleaned, no empty", len(df)))

# 5. duplicates (case-insensitive); drop texts that appear with both labels
df["key"] = df["text"].str.lower()
conflict = df.groupby("key")["label"].nunique()
df = df[~df["key"].isin(conflict[conflict > 1].index)]
df = df.drop_duplicates(subset="key").drop(columns="key").copy()
log.append(("deduplicated", len(df)))

# 6. drop rows containing Urdu script (English-only rows: check by hand)
df = df[~df["text"].str.contains(r"[؀-ۿ]")].copy()
log.append(("no Urdu script", len(df)))

# 7. length
df["n_words"] = df["text"].str.split().str.len()
print("\nwords per review:\n", df["n_words"].describe())
df = df[(df["n_words"] >= MIN_WORDS) & (df["n_words"] <= MAX_WORDS)].copy()
log.append(("length filtered", len(df)))

# 8. balanced sample
counts = df["label"].value_counts()
print("\nclass counts:", counts.to_dict())
assert counts.min() >= PER_CLASS, f"Only {counts.min()} in smallest class; lower PER_CLASS"
df = df.groupby("label").sample(n=PER_CLASS, random_state=SEED).reset_index(drop=True)
df["id"] = range(len(df))

# 9. split and save
OUT.mkdir(parents=True, exist_ok=True)
train, rest = train_test_split(df, test_size=0.2, stratify=df["label"], random_state=SEED)
val, test = train_test_split(rest, test_size=0.5, stratify=rest["label"], random_state=SEED)
for name, d in [("train", train), ("val", val), ("test", test)]:
    d[["id", "text", "label"]].to_csv(OUT / f"roman_{name}.csv", index=False, encoding="utf-8")
    print(name, len(d), d["label"].value_counts().to_dict())

# 10. cleaning log
pd.DataFrame(log, columns=["step", "rows"]).to_csv(OUT / "cleaning_log.csv", index=False)
print("\n", pd.DataFrame(log, columns=["step", "rows"]))
