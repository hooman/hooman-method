# Deferred backlog — hooman-method

Small, non-urgent items to tackle when/if a bigger update happens. One entry per
item; mark `[done]` with a date when cleared. Not part of the method's canonical
doc set — Claude-maintained working notes, version-controlled so they survive
across sessions and gaps.

## Open

Findings lines from D-2026-11-29b (`roadmap/reboot.md`): drafted rules without recorded
friction (T4), parked until a pilot hits the friction. Drafts: the v1.3.0 PR's history
(`references/shapes.md`, the review section of `references/verification.md`).

- **Multi-repository workspace:** the root holds the cross-repo next action and decisions;
  re-entry reads the root first; detect workspace mode from files on disk. [open]
- **Upstream contracts:** downstream copies are synced, never edited; a cross-repo change is one
  tranche, a draft PR per repo, the upstream PR holding the envelope and the only checklist and
  stating the merge order. [open]
- **Generated outputs:** edit the source and regenerate, never hand-edit; gate that outputs
  match. [open]
- **Analysis kept in Git:** the data files are the truth; published claims carry provenance
  (subst.5). [open]
- **Hand-offs between sessions:** through a repository record, never only a transcript; the
  receiver verifies. [open]
- **Copies of the method in consumer projects:** name the revision and link or symlink; an older
  copy is a stale record (records.3). [open]
- **Review rounds and finding quality:** at most three review-and-fix rounds per outcome; a
  finding names file, line, trigger, and why guards miss it; a clean review is complete. [open]

- **Agent-visible below-threshold off-ramp:** in a governed repository, `hooman-contract.md`'s
  "Before invoking the method" threshold is read only by the principal, so agents may default to
  full draft-PR ceremony on small informal tasks; parked under T4 / `evolve.1` until a pilot hits
  over-ceremony friction (2026-11-29, D-2026-11-29i). [open]

- **Remove 2026-11-29 evaluation-only skills (housekeeping, unverified):** carried from the
  `v1.4.0` roadmap next-action line so it is not lost when tightening the re-entry surface. [open]

- **Stale revision-stamp check for `tools/check-docs.py`.** Flag a governed doc
  whose `vX.Y.Z (YYYY-MM-DD)` stamp date predates its last git edit: the class of
  miss behind the v0.8.1 reference sweep (2026-06-19), and behind the design
  stances still stamped 2026-06 in the 2026-11-27 audit (A-6). It reads git, so it
  is heavier than the pure-text checks; scope it with the principal before
  building. [open]

## Done

- **Reorder ws.9–11 in `references/workspace.md`.** [done 2026-11-27: obsolete;
  v1.0.0 removed that file]
