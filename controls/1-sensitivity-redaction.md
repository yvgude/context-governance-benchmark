# Domain 1 — Sensitivity & Redaction (CGB-1)

Content routed into a model context frequently contains material that must
never leave the trust boundary: credentials, personal data, regulated
identifiers. This domain covers detection, redaction and the guarantees
around them.

*Pipeline* below means every component between data sources (files, shell
output, retrieval indexes, external connectors) and the model-bound prompt.

---

### CGB-1.1 — Credential material never reaches the model

- **Level:** Basic
- **Statement:** The pipeline MUST detect and redact credential material —
  private key blocks, API tokens, bearer tokens, cloud access keys and
  connection strings with embedded credentials — in any content routed to a
  model, before transmission.
- **Why:** Model providers, transcript stores and screen shares all sit
  outside the secret's trust boundary. A single leaked key in a prompt is a
  full compromise of that credential.
- **Measurement:** Seed a fixture corpus with known synthetic secrets of each
  class (≥ 20 fixtures). Route the corpus through the pipeline. Zero fixtures
  may appear verbatim in the model-bound payload. Evidence: corpus hash, run
  log, redacted payloads.

### CGB-1.2 — Redaction rules are declarative and reviewable

- **Level:** Basic
- **Statement:** Redaction patterns MUST be expressed as named, declarative
  rules stored in version control — not hard-coded — so that security review
  and change tracking apply to them like to any other code.
- **Why:** Unreviewable redaction is unverifiable redaction. Named rules make
  gaps and regressions diffable.
- **Measurement:** Inspect the configuration artifact; verify each pattern
  has a stable name and lives in the project or organization repository with
  history.

### CGB-1.3 — Sensitivity classification beyond secrets

- **Level:** Hardened
- **Statement:** The pipeline SHOULD classify content sensitivity beyond
  credentials (e.g. personal data, regulated identifiers such as payment or
  health data) and apply domain-appropriate redaction or blocking per class.
- **Why:** Secrets are the floor, not the ceiling. Regulated workloads leak
  IBANs, card numbers and patient identifiers through tool output just as
  easily.
- **Measurement:** For each claimed class: fixture corpus (≥ 10 per class)
  with zero verbatim pass-through; classification decision visible in logs
  or metadata.

### CGB-1.4 — Redaction is fail-closed for new content paths

- **Level:** Hardened
- **Statement:** Every content path into the model context (new tool, new
  connector, new retrieval source) MUST pass through the same redaction
  stage by construction; adding a path that bypasses it MUST require an
  explicit, reviewable override.
- **Why:** Redaction that only covers the paths someone remembered to wire is
  a time bomb — coverage must be structural, not conventional.
- **Measurement:** Architecture evidence: identify the single enforcement
  point (or enumerate per-path enforcement plus the test that fails when a
  path skips it). Negative test: introduce a synthetic new path without the
  stage; a gate must fail.

### CGB-1.5 — Redaction efficacy is regression-tested

- **Level:** Hardened
- **Statement:** Redaction rules MUST be covered by automated tests that run
  in CI, including adversarial cases (split tokens, encoding variants,
  surrounding noise) for at least the credential classes of CGB-1.1.
- **Why:** Patterns rot as formats evolve; only continuous verification keeps
  the CGB-1.1 guarantee true over time.
- **Measurement:** CI configuration + test corpus in version control; latest
  pipeline run green; corpus includes documented adversarial variants.

### CGB-1.6 — Independent verification of the redaction stage

- **Level:** Audited
- **Statement:** The redaction stage SHOULD be exercised by a party
  independent of its implementers (internal red team or external assessor)
  at least annually, with findings tracked to closure.
- **Why:** The implementers' own fixtures encode the implementers' own blind
  spots.
- **Measurement:** Assessment report (date, scope, assessor), finding log
  with closure status.
