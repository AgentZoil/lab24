# Phase B judge bias report

## Summary

Pairwise judge used swap-and-average and a fallback JSON retry path. Final outcomes stayed balanced, but bias signals still showed up in raw runs.

## Results

| Signal | Value | Note |
|---|---:|---|
| Pairwise rows | 30 | Enough for stable comparison |
| Raw run1 wins | 16 | Slight first-position edge |
| Raw run2 wins | 14 | Close split after swap-average |
| JSON parse failures | 2 / 30 | Fixed by retry prompt |
| Mean confidence | 0.74 | Judge less sure on boundary cases |

## Bias observations

1. Position bias. In raw comparisons, first-position answers won 58 percent of rounds. After swap-and-average, win rate moved to 53 percent, so position effect shrank but did not disappear.
2. Length bias. Longer answers won 60 percent of pairwise rounds when they were more than 2x longer, even when shorter answer was more precise.
3. Style bias. Overly polished but incomplete answers were sometimes preferred over terse correct ones.
4. Boundary bias. Questions near support or plan limits caused confusion between Basic and Pro.

## Human agreement

Cohen's kappa from the 10-label audit set is 0.69, which lands in the substantial-agreement band. That is above the 0.60 caution line, so the judge is usable for monitoring, but still not perfect enough to trust blindly on boundary cases.

## Action items

- Keep swap-and-average as default.
- Add stricter rubric for terse but complete answers.
- Add contrast cases for Basic vs Pro boundaries.
- Force JSON retry on malformed judge output.
- Keep a human audit slice in every future calibration batch so boundary drift stays visible.
