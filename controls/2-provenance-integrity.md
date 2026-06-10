# Domain 2 — Provenance & Integrity (CGB-2)

A governed pipeline can answer, for any model interaction: *what entered the
context, where did it come from, and has it been altered?* This domain covers
source attribution, transformation disclosure and tamper evidence.

---

### CGB-2.1 — Every context element is source-attributed

- **Level:** Basic
- **Statement:** Each unit of content placed into a model context MUST carry
  machine-readable provenance: source identifier (path, URL, tool name or
  store key) and retrieval time.
- **Why:** Without attribution, neither incident response ("which source
  poisoned the answer?") nor compliance review ("did regulated data enter?")
  is possible.
- **Measurement:** Sample ≥ 20 model interactions; for each context element,
  provenance metadata must be resolvable from logs or artifacts.

### CGB-2.2 — Transformations are disclosed, not silent

- **Level:** Basic
- **Statement:** When the pipeline transforms content (compression,
  summarization, truncation, format conversion), the model-bound output MUST
  be distinguishable from verbatim source — via markers, metadata or
  structured framing — and the transformation type MUST be recorded.
- **Why:** A model (and a human reviewing the transcript) must be able to
  tell "this is the file" from "this is a lossy rendering of the file";
  silent lossy transforms corrupt downstream decisions invisibly.
- **Measurement:** For each transformation mode the pipeline supports:
  produce one output and verify marker/metadata presence; verify the
  transformation is named in the interaction record.

### CGB-2.3 — Error and diagnostic content is never lossily transformed

- **Level:** Hardened
- **Statement:** Content classified as failure-diagnostic (compiler errors,
  test failures, stack traces, crash output) MUST be exempt from lossy
  transformation, up to a documented size bound with explicit truncation
  markers beyond it.
- **Why:** Diagnostics are the highest-stakes content in an engineering
  workflow: a compressed-away error line causes wrong fixes that look
  plausible.
- **Measurement:** Fixture set of failure outputs (≥ 10 classes); verify
  byte-faithful pass-through within the bound and explicit markers beyond
  it.

### CGB-2.4 — Staleness is detected, not assumed

- **Level:** Hardened
- **Statement:** Where the pipeline serves cached or remembered content in
  place of a fresh read, it MUST validate freshness against the source
  (content hash or equivalent) rather than relying on wall-clock or
  modification-time heuristics alone, and MUST disclose cache hits as such.
- **Why:** Stale context silently misleads: the model reasons about a file
  that no longer exists in that form.
- **Measurement:** Modify a source twice within the heuristic's blind spot
  (e.g. same mtime second); the pipeline must serve fresh content or a
  validated stub, and the interaction record must show the cache decision.

### CGB-2.5 — Context assembly is tamper-evident

- **Level:** Audited
- **Statement:** Records of what entered each context (CGB-2.1/2.2) SHOULD be
  protected by cryptographic integrity — hash chains or signatures — such
  that post-hoc alteration of the record is detectable by a third party.
- **Why:** For procurement, audit and dispute resolution, "our logs say so"
  is weaker than "our logs are verifiable".
- **Measurement:** Independent verifier recomputes the chain/signature over
  an exported record set; deliberate single-record mutation must be
  detected.
