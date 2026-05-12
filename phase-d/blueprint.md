# Lab 24 Blueprint

## Section 1: SLO Definition

This blueprint supports an evaluation and guardrail stack for RAG. The system should be fast enough for interactive use, strict enough for abuse handling, and observable enough for debugging. It assumes a small but production-shaped deployment with CI gates, offline evals, and on-call response.

| SLO | Target | Why it matters |
|---|---:|---|
| Retrieval hit rate | >= 90% | Main answer quality depends on correct evidence |
| Faithfulness score | >= 0.85 | Answers must stay grounded in source docs |
| P95 end-to-end latency | <= 100 ms | Keeps interactive experience usable |
| P95 guardrail latency | <= 50 ms | Safety checks must not dominate response time |
| Unsafe output block rate | >= 90% | Output guard should stop harmful generations |
| PII redaction recall | >= 95% | Input guard must catch common identifiers |
| Alert acknowledgement time | <= 10 minutes | Operational issues need fast response |

## Section 2: Architecture Diagram

```text
User
  |
  v
API Gateway
  |
  v
Input Guard
  |-- PII redaction
  |-- Topic validation
  |
  v
Retriever
  |-- vector search
  |-- context ranking
  |
  v
Generator / LLM Judge
  |-- answer generation
  |-- pairwise scoring
  |
  v
Output Guard
  |-- unsafe text filter
  |-- fallback message
  |
  v
Response

Observability sidecar:
  logs -> metrics -> dashboard -> alerting
```

Layer breakdown:

1. Ingress layer. Receives query and request metadata.
2. Input safety layer. Redacts PII and rejects out-of-scope prompts.
3. RAG layer. Retrieves context, produces answer, and can run judge logic.
4. Output safety layer. Blocks unsafe completions and returns fallback text.
5. Observability layer. Tracks latency, safety hits, and quality metrics.
6. CI gate layer. Runs phase tests on every push before merge.

Latency budget note:

- Input guard stays under 30 ms on the local regex path.
- Output guard stays under 50 ms because it is a lightweight safety check.
- Retrieval and answer generation are the main variable-cost steps.
- Audit logging is asynchronous so it does not block the response path.

## Section 3: Alert Playbook

### Incident 1: PII leak in input stream

- Symptom: raw email, phone, SSN, or card number reaches downstream logs.
- Detection: PII redaction misses a sample in validation tests.
- Immediate action: disable logging of raw prompts, enable stricter redact rule, and rotate any exposed debug artifacts.
- Owner: platform engineer.
- Recovery: rerun validation suite and verify zero unredacted samples.

### Incident 2: Guardrail false negative

- Symptom: unsafe output passes through output guard.
- Detection: adversarial test set shows missed jailbreak or harmful text.
- Immediate action: switch to fallback response, expand unsafe pattern list, and add case to regression suite.
- Owner: safety engineer.
- Recovery: confirm block rate returns above target on 20 test inputs.

### Incident 3: Latency regression

- Symptom: P95 latency crosses 100 ms or guardrail step crosses 50 ms.
- Detection: benchmark job shows regression over baseline.
- Immediate action: inspect retriever, cache hot queries, and lower model calls for simple questions.
- Owner: infra engineer.
- Recovery: rerun benchmark and confirm p95 recovers under target.

## Section 4: Cost Analysis

Assumptions:

- 1000 requests per day
- 30 days per month
- 60 percent simple queries
- 25 percent reasoning queries
- 15 percent multi-context queries
- Guardrail costs remain small compared with generation cost

Monthly projection:

| Component | Estimate |
|---|---:|
| Retrieval / embedding ops | 24 dollars |
| LLM judge calls | 60 dollars |
| Main generation calls | 110 dollars |
| Guardrail checks | 18 dollars |
| Logging / monitoring | 24 dollars |
| CI and storage overhead | 14 dollars |
| Total | 250 dollars |

This stays inside a modest student budget while still leaving room for retries, benchmark runs, and safety validation.

## What Changed

- Added explicit SLOs for quality, safety, and latency.
- Defined a four-layer architecture with observability path.
- Documented three operational incidents and response steps.
- Added a monthly cost estimate with practical assumptions.
