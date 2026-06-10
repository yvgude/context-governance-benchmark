# Domain 6 — Lifecycle & Retention (CGB-6)

Context systems accumulate state: caches, session stores, long-term memory,
shared knowledge. This domain covers how that state is bounded, expired,
deleted and kept honest over time.

---

### CGB-6.1 — Persistent stores are enumerable

- **Level:** Basic
- **Statement:** Every persistent store the pipeline maintains (caches,
  session state, memory/knowledge stores, indexes, transcripts) MUST be
  documented and locally enumerable — an operator can list what exists,
  where, and how large it is.
- **Why:** You cannot govern, expire or hand to a DPO what you cannot list.
- **Measurement:** Compare the documented store inventory against the
  artifacts actually present after a representative workload; no
  undocumented stores.

### CGB-6.2 — Complete local erasure is supported

- **Level:** Basic
- **Statement:** The pipeline MUST provide a documented operation that
  removes all its persistent state from a machine (stores, configuration,
  hooks, background processes), and the operation MUST be verifiable.
- **Why:** Offboarding, incident response and right-to-erasure all reduce to
  the same primitive: provable cleanup.
- **Measurement:** Run a workload, run the erasure operation, then scan for
  residual artifacts (paths, processes, scheduled jobs); none may remain
  beyond documented exceptions.

### CGB-6.3 — Memory has expiry and supersession semantics

- **Level:** Hardened
- **Statement:** Long-lived stores (memory, knowledge, learned facts) SHOULD
  carry lifecycle semantics: facts can expire, be superseded with the prior
  value retained as history, and decay or be evicted under documented rules
  rather than accumulating indefinitely.
- **Why:** A memory that never forgets is eventually a memory that is mostly
  wrong — stale facts mislead exactly like stale caches (CGB-2.4), but at
  the knowledge level.
- **Measurement:** Demonstrate supersession (old value retained as history,
  new value served), expiry (a fact with a validity window stops being
  served), and the documented eviction rule.

### CGB-6.4 — Shared state honors boundary redaction and revocation

- **Level:** Hardened
- **Statement:** Where context state is shared across principals or
  organizations (team stores, shared memory, handoffs), the share boundary
  MUST apply the same sensitivity rules as model egress (Domain 1), and
  shares MUST be revocable with verifiable effect.
- **Why:** A shared knowledge store is an egress channel wearing a
  collaboration costume.
- **Measurement:** Place fixture secrets in local state; share; verify
  redaction at the boundary. Revoke; verify the recipient's access actually
  ends.

### CGB-6.5 — Local operation does not require external services

- **Level:** Audited
- **Statement:** For pipelines that claim local or self-hosted operation, the
  core governance functions (Domains 1–5) SHOULD function without calls to
  vendor-operated services, and any telemetry SHOULD be disabled or
  consent-based by default, with the egress inventory of CGB-5.5 covering
  vendor endpoints.
- **Why:** Data-sovereignty buyers need the governance layer itself to be
  inside the boundary it guards.
- **Measurement:** Operate the pipeline with vendor endpoints blocked at the
  network level; verify Domains 1–5 functionality; inspect traffic for
  telemetry; verify documented defaults.
