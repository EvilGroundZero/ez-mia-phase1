# EZ-MIA on WikiText-103 and GPT-2: a reproduction

Phase I of the course project for 03007711 NLP Algorithms and Applications, Al-Ahliyya Amman University.
Student: Abdulrahman Almaslamani, 202517297.

The notebook reproduces one row of Table 1 in [Ilić et al., ACL 2026](https://aclanthology.org/2026.acl-long.640/): how many fine-tuning texts of GPT-2 the EZ-MIA attack finds at a 1% false-positive rate (FPR).

## Results

True-positive rate (TPR) at 1% FPR, in percent:

| Attack | Paper | Seed 42 | Seed 1337 | Seed 2026 | Mean ± SD |
|---|---|---|---|---|---|
| EZ-MIA | 66.3 | 76.51 | 62.47 | 63.83 | 67.60 ± 7.74 |
| Reference loss | 5.2 | 7.00 | 5.36 | 5.21 | 5.86 ± 0.99 |

EZ-MIA beats the reference loss on every seed, so the claim holds. Seed 42 is higher because its lowest validation loss came after epoch 3; the other two seeds kept epoch 2. Section 7 of the notebook has all 12 metrics and the evidence for the gaps.

## How to run

1. Open `202517297_PhaseI_EZ-MIA.ipynb` in Google Colab.
2. Choose **Runtime > Change runtime type > T4 GPU**.
3. Choose **Runtime > Run all** and allow access to Google Drive (about 1.5 GB of free space). To run without Drive, set `SAVE_TO_DRIVE = False` in the first code cell.
4. If Colab stops, choose **Run all** again. Finished seeds are loaded from Drive.

For a trial of a few minutes, set `QUICK_TEST = True`. Its numbers are not results.

**Expected output:** Section 5 prints a check against the authors' code with a difference close to 0. Section 7 prints the results table and the figure. Numbers may differ slightly between runs: seed 1337 gave 62.50% on 26 December and 62.47% on 30 December 2026 with the same texts.

**Time:** about 18 minutes of training and 4 minutes of scoring per seed on a Tesla T4. The whole notebook takes about 1 hour 20 minutes.

## Environment and seeds

- Google Colab, Tesla T4, Python 3.13.18. `requirements.txt` lists the library versions; Colab already had all of them.
- Training seeds: 42, 1337 and 2026. Data split seed: 1337.
- Model: `openai-community/gpt2`, revision `607a30d783dfa663caf39e06633721c8d4cfcd7e` (MIT license).
- Dataset: `Salesforce/wikitext`, `wikitext-103-raw-v1`, revision `b08601e04326c79dfdd32d625aee71d232d685c3` (CC BY-SA). The notebook downloads both.

## Files

| File | Content |
|---|---|
| `202517297_PhaseI_EZ-MIA.ipynb` | The code, with the outputs of the run of 30 December 2026 |
| `results/phase1_results.json` | The 12 metrics for each seed |
| `results/phase1_checks.json` | Evidence for the gaps: validation losses, last epoch, 95% intervals, other definitions |
| `results/scores_seed_*.csv` | The score of every text for every attack. Texts are given by number only |
| `results/phase1_roc.png` | ROC curves |
| `results/run_2026-12-26/` | An earlier run with a new split for each seed: EZ-MIA 63.3 ± 1.2 |
| `checks/threshold_overlap.py` | Compares which non-members two seeds flag at 1% FPR |

The fine-tuned models are not published.

## Sources of the code

- The rule that picks the texts and the EZ-score formula come from [JetBrains-Research/ez-mia](https://github.com/JetBrains-Research/ez-mia) (Apache-2.0, commit `47fc36d`) and are written again in the notebook. Two files of that repository are downloaded when the notebook runs, only to check the results.
- The authors' repository has no code for the four simpler attacks. They follow the papers cited in the report.
- Sections 6 and 7 of the notebook come from the course template.
- The other code was written with Claude (Anthropic).
