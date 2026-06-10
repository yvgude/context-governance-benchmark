# Domain 3 — Budget & Resource Control (CGB-3)

Agentic workloads multiply spend: one prompt fans out into many tool calls,
sub-agents and re-sent prefixes. This domain covers limits, attribution and
the ability to stop runaway consumption *before* the invoice.

---

### CGB-3.1 — Consumption is measured per interaction

- **Level:** Basic
- **Statement:** The pipeline MUST measure context consumption (tokens or an
  equivalent unit) per model interaction, using the same tokenization basis
  the provider bills on, and make per-session totals queryable.
- **Why:** Unmeasured consumption cannot be governed; estimated consumption
  (characters ÷ 4) diverges from billing reality at exactly the scale where
  it matters.
- **Measurement:** Compare pipeline-reported totals for a fixed workload
  against the provider's billed usage for the same runs; basis must match
  (documented tokenizer), divergence explained.

### CGB-3.2 — Hard budgets exist and bind

- **Level:** Basic
- **Statement:** Operators MUST be able to set hard limits (per session, per
  time window, or both) on context consumption and/or spend, and the
  pipeline MUST enforce them by refusing or degrading further consumption
  once reached — not merely alerting.
- **Why:** A $47k single-incident fan-out is an alerting failure only in
  hindsight; ex-ante it was a missing brake.
- **Measurement:** Set a low budget; drive a workload past it; verify
  enforcement behavior (refusal/degradation) and a clear operator-visible
  signal. Evidence: configuration + run log.

### CGB-3.3 — Spend attribution to principal and workload

- **Level:** Hardened
- **Statement:** Consumption SHOULD be attributable per principal (user,
  agent identity, team) and per workload (project, task or session), so cost
  governance can act on more than a single global number.
- **Why:** FinOps without attribution is a thermometer without a patient
  chart.
- **Measurement:** Run two distinguishable workloads under two principals;
  verify the reporting separates them correctly.

### CGB-3.4 — Self-inflicted overhead is disclosed

- **Level:** Hardened
- **Statement:** Where the pipeline itself injects content into every
  interaction (instructions, tool schemas, steering rules), it MUST be able
  to report that overhead (per interaction and aggregate) and MUST offer a
  configuration to reduce or disable the injection.
- **Why:** A governance layer that hides its own tax invites exactly the
  external benchmark findings that destroy trust; honest accounting includes
  the meter's own weight.
- **Measurement:** Query the overhead figure; verify it against a measured
  with/without comparison (± documented tolerance); verify the reduction
  configuration exists and works.

### CGB-3.5 — Fan-out is bounded

- **Level:** Hardened
- **Statement:** Where the pipeline supports delegation (sub-agents, parallel
  tool execution), concurrency and recursion depth MUST be bounded by
  configurable limits with safe defaults.
- **Why:** Unbounded fan-out turns one mistake into N^depth mistakes, billed.
- **Measurement:** Configuration evidence + a test driving delegation past
  the limit; verify the bound holds.
