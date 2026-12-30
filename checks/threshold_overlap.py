"""How many non-members do two seeds flag in common at 1% FPR? Needs only numpy and pandas.

Run from the repository folder: python checks/threshold_overlap.py
Expected output, seeds 1337 and 2026: 100 flagged by each, 64 by both.
"""
import numpy as np
import pandas as pd

flagged = {}
for seed in (1337, 2026):  # both kept epoch 2 and scored the same texts
    table = pd.read_csv(f"results/scores_seed_{seed}.csv")
    others = table[table["is_member"] == 0]
    threshold = np.sort(others["EZ-MIA"])[::-1][100]  # the threshold that the notebook uses
    flagged[seed] = set(others.loc[others["EZ-MIA"] > threshold, "sequence_id"])
    print(f"Seed {seed}: {len(flagged[seed])} non-members flagged")
print("Flagged by both seeds:", len(flagged[1337] & flagged[2026]))
