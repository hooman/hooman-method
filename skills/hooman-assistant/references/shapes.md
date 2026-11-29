# Work shapes beyond one code repository

v1.3.0 (2026-11-29) · part of the `hooman-assistant` skill · load when the work spans
repositories, syncs a contract, generates outputs, is analysis rather than code, or is handed
between sessions (shape.1–6).

The core rules assume one code repository. The principal's other work also includes families of
repositories with an upstream contract, analysis kept in Git, and workspaces under another
party's governance. These rules generalise what those projects already do, observed 2026-11-29
and adopted at the principal's request. A shape whose rules outgrow this page splits out
(evolve.5).

## Rules

- shape.1 — **Multi-repository workspace.** One root (an umbrella repository or a workspace
  manifest) holds the cross-repository next action, decisions, and invariants; each member
  repository keeps its own. Re-entry reads the root first, then the member its next action
  names. Tell workspace mode from single-repository mode by the files on disk, not by memory.
- shape.2 — **Upstream contracts.** When one repository is the source of truth for a contract
  (schemas, wire formats, message models), downstream copies are synced from it, never edited
  in place. A change that crosses repositories is one tranche with a draft PR per repository,
  cross-linked, the envelope in the upstream PR, and the merge order stated for the principal:
  upstream first.
- shape.3 — **Generated outputs.** Edit the source and regenerate; never hand-edit a generated
  file. Where a gate can, it checks that the outputs match their source.
- shape.4 — **Analysis kept in Git.** When the records are data, briefs, and assessments rather
  than code, the data files are the truth and every published claim carries provenance
  (subst.5). A role whose independence matters, such as an auditor, a red team, or a critic, gets
  its context boundary from configuration, not from good intentions (context.1). The project's
  mission or impartiality constraint is identity (decisions.1).
- shape.5 — **Hand-offs between sessions.** Work passed between frontends or machines (a chat
  session and a coding session, two hosts) travels through a repository record: an issue, the
  draft PR, or a tracked log, never only a transcript. The receiving session treats it as a
  request to verify, not as authority (context.1).
- shape.6 — **Copies of the method and of shared skills.** A consumer project names the revision
  it expects and links to it (proj.1); an adapter for an agent links or symlinks, never copies
  text. A copy found at an older revision is a stale record (records.3): report it.
