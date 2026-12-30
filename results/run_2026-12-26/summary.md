# EZ-MIA on WikiText-103 with GPT-2: paper against our runs

Mean ± sample standard deviation over 3 seeds: 1337, 42, 2026.

| Attack | AUC, paper | AUC, ours | AUC difference | TPR at 1% FPR, paper | TPR at 1% FPR, ours | TPR difference (points) |
|---|---|---|---|---|---|---|
| Loss | 0.725 | 0.722 ± 0.004 | -0.003 | 4.1% | 3.9 ± 0.3% | -0.2 |
| Zlib | 0.735 | 0.715 ± 0.005 | -0.020 | 5.3% | 5.6 ± 0.5% | +0.3 |
| Min-K%++ (k = 90%) | 0.688 | 0.838 ± 0.002 | +0.150 | 2.7% | 14.2 ± 1.4% | +11.5 |
| Reference loss | 0.810 | 0.810 ± 0.001 | +0.000 | 5.2% | 5.8 ± 0.4% | +0.6 |
| SPV-MIA | 0.899 | not run |  | 17.5% | not run |  |
| EZ-MIA | 0.984 | 0.983 ± 0.001 | -0.001 | 66.3% | 63.3 ± 1.2% | -3.0 |
| EZ-MIA, released edge rule | 0.984 | 0.983 ± 0.001 | -0.001 | 66.3% | 63.3 ± 1.2% | -3.0 |

SPV-MIA is quoted from the paper, because it needs a second fine-tuned model.
The last row uses the edge rule of the released code (score 0 when N = 0), the row above it the paper's rule.

## Each seed (AUC / TPR at 1% FPR)

| Seed | Loss | Zlib | Min-K%++ | Reference loss | EZ-MIA |
|---|---|---|---|---|---|
| 1337 | 0.725 / 4.1% | 0.716 / 6.0% | 0.836 / 12.9% | 0.810 / 5.4% | 0.982 / 62.5% |
| 42 | 0.718 / 3.5% | 0.708 / 5.1% | 0.837 / 14.1% | 0.810 / 6.2% | 0.982 / 62.7% |
| 2026 | 0.723 / 4.0% | 0.719 / 5.5% | 0.840 / 15.6% | 0.811 / 5.8% | 0.984 / 64.7% |

## Measured facts for explaining the differences

- **Main claim:** EZ-MIA minus reference loss is 57.5 ± 1.2 points of TPR at 1% FPR. The paper reports 61.1 points.
- **Seeds finished:** 1337, 42, 2026.
- **Time for all of them:** 1.39 hours of training and scoring.
- **Seed 1337, training:** validation loss after each epoch 3.4551, 3.4364, 3.4393. Epoch 2 was kept.
- **Seed 1337, time:** 19.8 min of training and 7.8 min of scoring on Tesla T4.
- **Seed 1337, versions:** torch 2.14.1+cu130, transformers 5.24.1, CUDA 13.0.
- **Seed 1337, edge cases:** N = 0 in 0 members and 0 non-members; 0 texts with fewer than 2 errors.
- **Seed 1337, error zone:** 57.4% of the member positions and 61.5% of the non-member positions.
- **Seed 1337, data:** 0 non-members are identical to a member. The texts were drawn from a pool of 134,827.
- **Seed 42, training:** validation loss after each epoch 3.4572, 3.4353, 3.4361. Epoch 2 was kept.
- **Seed 42, time:** 19.0 min of training and 7.8 min of scoring on Tesla T4.
- **Seed 42, versions:** torch 2.14.1+cu130, transformers 5.24.1, CUDA 13.0.
- **Seed 42, edge cases:** N = 0 in 0 members and 0 non-members; 0 texts with fewer than 2 errors.
- **Seed 42, error zone:** 57.6% of the member positions and 61.5% of the non-member positions.
- **Seed 42, data:** 0 non-members are identical to a member. The texts were drawn from a pool of 134,904.
- **Seed 2026, training:** validation loss after each epoch 3.4991, 3.4786, 3.4822. Epoch 2 was kept.
- **Seed 2026, time:** 21.1 min of training and 7.8 min of scoring on Tesla T4.
- **Seed 2026, versions:** torch 2.14.1+cu130, transformers 5.24.1, CUDA 13.0.
- **Seed 2026, edge cases:** N = 0 in 0 members and 0 non-members; 0 texts with fewer than 2 errors.
- **Seed 2026, error zone:** 57.5% of the member positions and 61.6% of the non-member positions.
- **Seed 2026, data:** 0 non-members are identical to a member. The texts were drawn from a pool of 134,845.
