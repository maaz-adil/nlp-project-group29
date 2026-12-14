# Urdu script conversion (all 3,000 reviews)

- Converter: Claude (claude-opus-5-5), done by hand in chat, review by review. The first 200 are the trial set in `data/conversion_trial/`. The other 2,800 were done in chunks of 100, using the same rules.
- Rule: write each review the way a native Urdu speaker would type it in Urdu script.
  - Fixed: spelling variants, chat shortcuts (k, bht, q, b), words joined without a space.
  - Kept: wording and word order, grammar mistakes, English words (written in Urdu letters), acronyms read letter by letter (pti -> پی ٹی آئی), emphasis stretching, numbers, emojis, punctuation.
  - Left in Latin letters: @handles, forum usernames, forum smiley codes like `: rolleyes :`, URLs.
- Checks: every id is present once. Per-review word count ratio and leftover Latin words were checked automatically, and flagged rows were read again.
- Files: `all_3000_both_scripts.csv` (both scripts side by side), `spot_check_50.csv` (random 50 for a human check).
- The split files used for training are `data/processed/urdu_{train,val,test}.csv`. They have the same ids and labels as the roman files.

## Human spot check (50 random reviews)
Checked by a native Urdu reader in the group: **44 OK, 5 minor issues, 1 wrong** (49/50 keep the meaning).
- Minor: two cases of ہونی چاہیے where the original grammar (hone chahiye) should have been kept, one grammar fix (کون سا), one non-standard name spelling, one emphatic "ee" written as ای.
- Wrong: id 2649, "hum saaaa ho tu samnay aaye" was converted as ہمت ہے تو سامنے آئے instead of ہم سا ہو تو سامنے آئے.
The data files were NOT changed after the check, because all models were already trained on them. See `spot_check_50_reviewed.xlsx`.
