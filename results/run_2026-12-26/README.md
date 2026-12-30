# The earlier run of 26 December 2026

The same settings as the main run, but a new split of the texts for each seed. All three seeds kept epoch 2.

| | Paper | Seed 42 | Seed 1337 | Seed 2026 | Mean ± SD |
|---|---|---|---|---|---|
| EZ-MIA, TPR at 1% FPR (%) | 66.3 | 62.7 | 62.5 | 64.7 | 63.3 ± 1.2 |

This is not the main result. The course template asks for the same split for every seed, so the experiment was repeated on 30 December with one split.

| File | Content |
|---|---|
| `summary.md`, `table_per_seed.csv` | Results as the notebook wrote them |
| `scores_seed_*.csv` | The score of every text. `ez` is EZ-MIA. Texts are given by number only |
| `training_seed_*.json` | Losses per epoch and the epoch kept |
| `settings_seed_*.json` | Settings |
| `EZ_MIA_Phase1.ipynb` | The notebook of this run, without outputs |
