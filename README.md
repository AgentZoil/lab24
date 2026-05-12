# Lab 24 — Full Evaluation & Guardrail System

**Name:** Nhữ Gia Bách  
**Student ID:** 2A202600248

This repo packages a compact but production-shaped evaluation and guardrail stack for a RAG workflow. Phase A builds a synthetic benchmark and RAGAS-style summary over a plan-style corpus. Phase B calibrates an LLM judge with pairwise comparisons, an absolute rubric, human audit labels, and Cohen's kappa. Phase C layers input PII redaction, topic validation, adversarial refusal checks, output safety filtering, and latency benchmarking. Phase D turns the whole system into a short production blueprint with SLOs, incidents, and cost assumptions.

## Setup

```bash
python3 -m pip install -r requirements.txt
python3 phase-b/kappa_analysis.py
python3 phase-c/full_pipeline.py
```

## Results Summary

### Phase A
- 50-question synthetic test set with simple, reasoning, and multi-context coverage
- 4 RAGAS-style metrics tracked in `phase-a/ragas_results.csv`
- Faithfulness 0.82 | Answer relevancy 0.78 | Context precision 0.65 | Context recall 0.71
- Failure clusters documented in `phase-a/failure_analysis.md`

### Phase B
- Pairwise judge outputs, absolute scores, and 10 human audit labels
- Cohen's kappa 0.69 with substantial agreement on the audit set
- Bias report captures position, length, style, and boundary bias

### Phase C
- Input guard redacts emails, phones, SSNs, and card numbers
- Topic guard rejects off-scope prompts with graceful fallback
- PII redaction passed 10/10 checks, topic validation passed 20/20, and adversarial defense blocked 10/10 attacks with 10/10 safe prompts preserved
- Output guard blocked 10/10 unsafe generations and latency stayed at p95 0.011 ms on the full pipeline
- Adversarial and latency tests are exported as CSV artifacts

### Phase D
- Production blueprint with SLOs, architecture, playbook, and cost

## Lessons Learned

The biggest lesson from this lab is that evaluation and guardrails solve different failure modes. A strong judge can still be biased, a fast pipeline can still leak PII, and a safe pipeline can still be too brittle if latency or refusal behavior is not measured. The second lesson is that small, explicit artifacts matter: human labels, bias notes, latency rows, and clear SLOs make it much easier to debug and defend a system than a generic “works on my machine” demo.

## Notes

- `phase-b/kappa_analysis.py` can be run directly to print agreement metrics.
- `phase-c/full_pipeline.py` regenerates the Phase C CSV outputs.
- `prompts.md` records the prompts and implementation requests used during the lab.
