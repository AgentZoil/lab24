# Manual review notes for phase A

1. Row 1 to row 25 stay direct fact lookup. No ambiguity.
2. Row 26 to row 38 check arithmetic. Keep number words consistent with context.
3. Row 39 to row 50 are multi-context by design. Good for harder retrieval.
4. Row 29 and row 30 test seat pricing. Keep extra-seat rule explicit.
5. Row 31 tests storage overage math. Context already gives per-GB fee.
6. Row 32 to row 34 test API throughput over time. Easy to verify.
7. Row 35 tests retention gap. Good for simple subtraction.
8. Row 36 and row 37 test time unit reasoning. Keep unit in answer.
9. Row 39 to row 45 test plan selection. Good coverage across Basic Pro Enterprise.
10. Row 50 was reworded into a catch-all synthesis item so the ambiguity is deliberate, not accidental.

Reviewed edits:

- Row 50 kept as a controlled edge case so the reviewer can see a consciously broad multi-context prompt.
- Row 27 and row 28 were checked to make sure the annual billing math still stays consistent with the plan pages.
- Row 39 through row 45 were kept because they exercise real boundary behavior between Basic, Pro, and Enterprise.
