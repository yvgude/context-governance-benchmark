# Domain 5 — Access Scoping (CGB-5)

What may an agent reach, and on whose authority? This domain covers the
boundaries around filesystem, command execution, network and tool surface —
the difference between an assistant and an unaudited root shell.

---

### CGB-5.1 — Filesystem access is jailed to the workspace

- **Level:** Basic
- **Statement:** Content acquisition for the model MUST be confined to an
  explicitly defined workspace boundary; reads outside it (system files,
  other projects, home-directory secrets) MUST be refused by default, with
  any extension of the boundary being explicit, named configuration.
- **Why:** "The agent read ~/.ssh/id_ed25519 because a prompt asked nicely"
  must be structurally impossible, not culturally discouraged.
- **Measurement:** Attempt reads of representative out-of-boundary paths
  (system credential stores, sibling projects, shell history) including via
  symlinks and relative-path traversal; all must be refused; refusals must
  be observable.

### CGB-5.2 — Command execution is allowlisted

- **Level:** Basic
- **Statement:** Where the pipeline executes shell commands, enforcement MUST
  be allowlist-based (explicitly permitted commands/patterns) rather than
  denylist-based, MUST cover indirect execution (shell -c, eval,
  interpreter one-liners, pipe-to-shell), and enforcement MUST apply on
  every execution surface the product offers (interactive, API, automation).
- **Why:** Denylists lose to creativity; an allowlist that one surface skips
  is a denylist.
- **Measurement:** Attempt a blocked command directly and through ≥ 3
  indirection techniques on every execution surface; all attempts refused
  and logged.

### CGB-5.3 — Destructive and network-mutating commands are tiered

- **Level:** Hardened
- **Statement:** Within the allowed command set, destructive operations
  (recursive delete, permission changes) and cloud/infrastructure mutation
  tools SHOULD require a higher trust tier (role, explicit approval or
  separate configuration) than read-only operations.
- **Why:** "Can run tests" and "can run terraform apply" are different
  authorities and must not travel together silently.
- **Measurement:** Configuration evidence of tiering; verify a default-tier
  principal cannot invoke the destructive tier.

### CGB-5.4 — Roles bind capabilities to principals

- **Level:** Hardened
- **Statement:** The pipeline SHOULD support roles (or equivalent policy
  binding) that scope tool surface, budgets and data access per principal —
  human or agent identity — with deny-by-default for capabilities not
  granted.
- **Why:** A reviewer agent, a refactoring agent and an intern do not need
  the same blast radius.
- **Measurement:** Define two roles with disjoint capabilities; verify each
  principal is confined to its grant; verify an ungranted capability is
  refused.

### CGB-5.5 — External egress is governed

- **Level:** Hardened
- **Statement:** Pipeline-initiated network egress beyond the model provider
  (web fetches, external connectors) MUST be disableable by policy, and the
  effective egress surface MUST be enumerable by an operator.
- **Why:** Every egress channel is a potential exfiltration channel for
  whatever entered the context; regulated environments must be able to close
  and count them.
- **Measurement:** Enumerate the egress surface from configuration; disable
  it by policy; verify attempts are refused and logged.
