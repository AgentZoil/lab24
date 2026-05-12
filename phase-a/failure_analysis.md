# Failure Cluster Analysis

## Bottom 10 Questions

| # | Question theme | Type | Weakness seen | Likely cluster |
|---|---|---|---|---|
| 1 | Multi-context plan selection | multi_context | Drops one of the two required constraints | C1 |
| 2 | Enterprise support plus retention | multi_context | Correct facts, wrong final plan choice | C1 |
| 3 | Annual cost with discount | reasoning | Misses discount application | C2 |
| 4 | Storage overage math | reasoning | Uses wrong unit conversion | C2 |
| 5 | Sandbox reset count | reasoning | Confuses daily reset with weekly reset | C2 |
| 6 | Basic vs Pro support boundary | multi_context | Confuses email-only and live chat tiers | C3 |
| 7 | API throughput over time | reasoning | Multiplies by wrong time window | C2 |
| 8 | Shared link expiry | simple | Overgeneralizes retention rule | C3 |
| 9 | SSO and webhooks combined | multi_context | Forgets the second feature constraint | C1 |
| 10 | Retention gap vs support | multi_context | Right evidence, wrong final synthesis | C1 |

## Cluster C1: Multi-hop synthesis loss

Pattern: The retriever finds both facts, but the answer step only uses one of them.

Examples:
- Plan selection questions that combine support and retention.
- Questions that require a feature and a quota at the same time.

Root cause:
- The generator over-trusts the first retrieved passage.
- The answer template does not force a final constraint check.

Fix:
- Add an explicit "constraint checklist" before final answer generation.
- Increase multi-context training examples and rerank the top-k context list.

## Cluster C2: Arithmetic and unit drift

Pattern: The right numbers are present, but subtraction or annualization is wrong.

Examples:
- Cost math with annual discount.
- Throughput scaling across minutes and hours.
- Storage overage calculations.

Root cause:
- Numeric reasoning is being handled implicitly instead of through a small calculator step.

Fix:
- Add a calculator/verifier pass for every numeric question.
- Reject answers that do not show the unit transformation.

## Cluster C3: Boundary confusion across adjacent plans

Pattern: The model knows the plan family but confuses the exact tier boundary.

Examples:
- Basic vs Pro support.
- Shared link retention.
- Feature bundles that sit on the edge of two plans.

Root cause:
- Retrieved context is correct but too similar across nearby plans.

Fix:
- Add contrastive evaluation items.
- Add explicit compare clauses in the synthetic set.
- Penalize answers that omit the plan name.
