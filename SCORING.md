# CGB Scoring & Maturity Grades

## Control inventory

32 controls across 6 domains, each assigned one level:

| Level | Count | Meaning |
|---|---|---|
| **Basic** | 12 | Floor. Absence is a material governance gap. |
| **Hardened** | 15 | Engineering rigor beyond the floor; expected for teams handling customer or regulated data. |
| **Audited** | 5 | Third-party-verifiable assurance; expected for procurement-grade claims. |

## Per-control status

Each control is assessed as exactly one of:

| Status | Points | Rule |
|---|---|---|
| **Met** | 1.0 | The statement holds, demonstrated by the control's measurement method. |
| **Partial** | 0.5 | Substantive but incomplete implementation; the gap MUST be described. |
| **Not met** | 0.0 | — |
| **N/A** | excluded | Only where the control's precondition is absent (e.g. CGB-3.5 without any delegation feature). Justification REQUIRED; N/A without justification scores 0. |

A level's score = points achieved ÷ applicable (non-N/A) controls of that
level.

## Maturity grades

| Grade | Requirements |
|---|---|
| **C1 — Foundational** | Basic ≥ 75% |
| **C2 — Managed** | Basic ≥ 90% **and** Hardened ≥ 50% |
| **C3 — Hardened** | Basic = 100% **and** Hardened ≥ 80% **and** Audited ≥ 40% **and** every Met control links evidence |
| **C4 — Audited** | Basic = 100% **and** Hardened = 100% **and** Audited ≥ 80% **and** the assessment itself is independently verified |

A pipeline that misses C1 is **ungraded** — there is no "C0" badge to hide
behind.

## Evidence requirements

- From **C3** upward, every *Met* claim links evidence: test output,
  configuration artifact, log excerpt, report — something a reviewer can
  open.
- *Partial* claims at any grade describe the gap in one or two sentences.
- Evidence may be private (enterprise assessments); the *links* must still
  exist in the assessment document, even if access-controlled.

## Worked example

A pipeline assesses: Basic 11 Met + 1 Partial (11.5/12 = 96%), Hardened
10 Met + 2 Partial + 2 Not met + 1 N/A justified (11/14 = 79%), Audited
2 Met + 3 Not met (2/5 = 40%).

- C1: 96% ≥ 75% ✓ · C2: 96% ≥ 90% and 79% ≥ 50% ✓
- C3: Basic ≠ 100% ✗ → **Grade: C2 — Managed.**

## Reporting format

State the grade with the spec version, date and scores:

> *Context Governance Benchmark v1.0 (draft): **C2 — Managed**. Basic 96%,
> Hardened 79%, Audited 40%. Assessed 2026-06-10, self-assessment.
> Full assessment: \<link\>.*

Self-assessments MUST be labelled as such. Grades against a draft spec MUST
say "draft".
