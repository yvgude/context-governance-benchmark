# CGB Governance

## Versioning

- Spec versions: `MAJOR.MINOR` (e.g. v1.0, v1.1, v2.0).
- **MINOR** — clarifications, measurement-method improvements, new optional
  controls. Existing control IDs and levels never change meaning.
- **MAJOR** — controls added/removed/re-leveled, scoring changes. Annual at
  most.
- Control IDs (`CGB-d.n`) are permanent: a removed control's ID is retired,
  never reused.
- Pre-release drafts carry `-draft`. Assessments against drafts must say so.

## Release lifecycle

1. **Draft** — editors publish; anyone may file issues/MRs.
2. **Review** — the named review board works through every domain;
   objections are resolved or recorded as dissent in the release notes.
3. **Final** — tagged release; the review board members are named on the
   spec. Subsequent edits go to the next version.

v1.0-final requires **≥ 3 named external reviewers** (security, compliance
or platform-engineering practitioners with no commercial stake in a single
context-tooling vendor exceeding employment/contracting disclosure).

## Change process (RFC-light)

- Editorial fixes (typos, formatting): direct MR.
- Substantive changes (control wording, measurement, scoring): issue with
  the `rfc` label stating *problem → proposed text → impact on existing
  assessments*; ≥ 14 days open for comment; editor merges with a decision
  note. Dissent is recorded, not erased.

## Revision cadence

The catalog is reviewed annually (target: Q2). Between revisions, errata are
collected in the issue tracker and batched into the next MINOR.

## Roles

| Role | Authority |
|---|---|
| **Editors** | Maintain text, run the process, hold merge rights. |
| **Review board** | Approve releases; names appear on the spec. |
| **Contributors** | Issues, MRs, RFCs — attribution in release notes. |

Conflicts of interest (vendor employment, paid engagements) are disclosed
next to each reviewer's name.

## Provenance

Initiated 2026 by the LeanCTX maintainers. The spec text is tool-neutral by
hard rule (CI-enforced wordlist); the initiators' own conformance claims
live in their separate self-assessment, subject to the same scoring rules
as anyone else's.
