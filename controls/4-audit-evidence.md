# Domain 4 — Audit & Evidence (CGB-4)

Governance claims are only as strong as the records behind them. This domain
covers what gets logged, how it is protected, how long it lives and whether a
third party can verify any of it.

---

### CGB-4.1 — Administrative actions are logged

- **Level:** Basic
- **Statement:** Security-relevant administrative events — membership and
  role changes, credential issuance and revocation, policy changes,
  configuration of redaction/budget/access rules — MUST be recorded with
  actor, action, target and timestamp.
- **Why:** "Who turned the redaction rule off, and when?" must have an
  answer.
- **Measurement:** Perform one event of each class; verify a complete,
  correctly attributed record exists.

### CGB-4.2 — Audit records are append-only for non-privileged actors

- **Level:** Basic
- **Statement:** Audit records MUST NOT be editable or deletable through the
  product's own user-facing surfaces; administrative deletion, where it
  exists at all, MUST itself leave a record.
- **Why:** An audit trail with a delete button is a narrative, not a trail.
- **Measurement:** Attempt modification/deletion through every user-facing
  surface (UI, API, CLI); verify refusal; if a privileged purge path exists,
  verify it self-records.

### CGB-4.3 — Retention is policy-driven and enforced

- **Level:** Hardened
- **Statement:** Audit retention MUST be configurable as policy (duration per
  organization or plan), enforced automatically (expired records actually
  removed or archived on schedule), and the effective retention MUST be
  visible to the organization's administrators.
- **Why:** Compliance regimes prescribe both minimum and maximum lifetimes;
  manual cleanup satisfies neither.
- **Measurement:** Configure a short retention window in a test environment;
  verify expiry executes on schedule; verify the effective window is
  displayed.

### CGB-4.4 — Records are exportable in an open format

- **Level:** Hardened
- **Statement:** Audit records and consumption/evidence reports MUST be
  exportable in a documented, open, machine-readable format (e.g. CSV,
  JSONL) without vendor tooling.
- **Why:** Evidence that cannot leave the product cannot enter the auditor's
  workpapers.
- **Measurement:** Export each record class; parse with standard tooling;
  verify documented schema.

### CGB-4.5 — Savings and efficacy claims are reproducible

- **Level:** Audited
- **Statement:** Where the pipeline claims efficiency or quality effects
  (reduction percentages, cost savings), the claim SHOULD be backed by a
  published methodology stating its denominator and exclusions, and SHOULD
  be reproducible by a third party from retained artifacts.
- **Why:** A meter that reports savings on its own denominator while
  omitting its own overhead misleads buyers — methodology disclosure is the
  difference between evidence and advertising.
- **Measurement:** Methodology document exists and states denominator,
  inclusions/exclusions and known divergence from provider billing; an
  independent rerun from artifacts lands within documented tolerance.

### CGB-4.6 — Evidence integrity is third-party verifiable

- **Level:** Audited
- **Statement:** Exported evidence (audit logs, consumption ledgers,
  benchmark artifacts) SHOULD carry cryptographic integrity (signatures or
  hash chains) verifiable with standard tooling outside the product.
- **Why:** Procurement-grade evidence survives the vendor's absence.
- **Measurement:** Verify a signature/chain on exported evidence using only
  public, standard tools and documented instructions.
