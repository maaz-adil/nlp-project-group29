# Urdu-Script Conversion Trial: Guide for the Group

**Group 29 · CS 5316 · Roman Urdu vs. Urdu Script Sentiment**

## What this is

To compare Roman Urdu with Urdu script, we need the **same reviews in both scripts**. We convert Roman Urdu to Urdu script with an LLM. Before converting all 3,000 reviews, we test the method on **200 reviews** (100 positive, 100 negative, picked at random from the test set) and check them by hand.

**Converted by:** Claude (claude-opus-5-5), 22 Nov 2026, using `conversion_prompt.md`.

## The flow

1. ✅ 200 reviews picked from `roman_test.csv` (seed 42)
2. ✅ Conversion rules agreed and written into the prompt
3. ✅ Prompt tested on 10 sentences and approved
4. ✅ All 200 converted
5. 👉 **Each person checks 50 reviews** (this step)
6. Total the results and decide (target: **major errors ≤ 5%**)
7. If approved: convert all 3,000 after the midterm with the **same prompt and same model**

## The one rule behind the conversion

> **Write each review the way a native Urdu speaker would have typed the same message in Urdu script.**

| We FIX (comes from typing in English letters) | We KEEP (comes from the person) |
|---|---|
| Spelling variants: acha / achha / axha → اچھا | The same words in the same order |
| Spelling-habit doubles: maryy → میرے | Grammar mistakes: "hoty hai" → ہوتے ہے |
| Shortcuts: k → کے / کہ, bht → بہت, plz → پلیز | English words, written in Urdu script: mobile → موبائل |
| Urdu-only shortcuts: n league → ن لیگ, aoa → السلام علیکم | Acronyms used in Urdu too: pti → پی ٹی آئی |
| Words joined without a space: nahihaddd → نہیں حددد | Emphasis stretching: aameeeen → آمیییین |
| | Numbers, emojis, :) ;p, punctuation, @handles, forum codes like `: hungry :` |

## How to check (30–45 minutes)

1. Open `conversion_check_sheet.xlsx` (or the shared Google Sheet copy).
2. Filter the **Checker** column to your name: Person 1 = rows 1–50, Person 2 = 51–100, Person 3 = 101–150, Person 4 = 151–200.
3. For each row, read the Roman Urdu, then the Urdu script, and pick a **Verdict** from the dropdown:

| Verdict | When |
|---|---|
| **Correct** | Matches how a native writer would type it, following the rules above |
| **Minor error** | A word spelled oddly or a rule slightly missed, but the meaning is clearly the same |
| **Major error** | A word **translated, dropped or added**, a word misread so the meaning changes, or the **sentiment** could change |

4. If it's not Correct, pick an **Error type** and write the **Corrected version** (the whole sentence, or just the fixed word in Notes).
5. Unsure? Write it in **Notes** and pick the verdict you think is closest. Don't spend more than a minute on one row.

**Judge by the rules, not by personal taste.** If the output follows a rule you'd have done differently (e.g. ہوتے ہے keeps the grammar error on purpose), it's still **Correct**.

**Known judgement calls to watch for:** a few Roman words were genuinely ambiguous (e.g. id 1579 "sur", id 749 "khanzaaney", id 503 "san") and were transliterated literally rather than guessed. Mark these Minor if you think another reading is clearly right.

## After checking

- The **Summary** tab fills itself in: counts per person, the major-error rate, and whether we're under 5%.
- **Corrections are NOT copied into the dataset.** They're only for measuring quality and improving the prompt. The experiment uses the LLM output as-is, so the trial measures exactly what the full dataset will look like.
- If major errors are above 5%: look at the most common error types, adjust the prompt, and re-check only those cases.

## Files

| File | What it is |
|---|---|
| `conversion_prompt.md` | The frozen prompt. Use it word for word for the full 3,000 |
| `conversion_trial.csv` | The 200 Roman Urdu reviews picked for the trial |
| `conversion_trial_urdu.csv` | The 200 reviews with their Urdu-script versions |
| `conversion_check_sheet.xlsx` | The checking sheet (dropdowns + auto summary) |

Put all of these in the repo under `data/conversion_trial/` once checking is done.
