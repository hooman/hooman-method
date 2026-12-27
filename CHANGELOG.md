# Changelog

Releases of the Hooman Method. Versions follow [Semantic Versioning](https://semver.org/) as it
applies to rules: a patch fixes wording or records, a minor adds documents or rules without
breaking a governed project, and a major resets the rules. Each release is tagged `vX.Y.Z` and
carries one `.skill` file per skill, built by `tools/package-skill.py` and attested. The release
workflow requires an entry headed `## [X.Y.Z] - YYYY-MM-DD`.

## [Unreleased]

### Added
- **A second skill, `carry-through`,** for work outside a governed project (D-2026-12-27a): standing requests, what to settle before the first change, what "finished" means, and how to prove it. Each rule names the event behind it, in the HexFiend overhaul of 2026-12-26/27. It carries the stamp `v1.5.0`; `hooman-assistant` gets the same one when that is released.
- **`check-docs.py`** checks the new skill's budget (90 lines) and its rule ids, `carry.*`.

## [1.4.1] - 2026-11-29

Freeze-baseline patch release before migrating two older consumer repositories and starting the Heddle pilot (D-2026-11-29i). No rule changes in `SKILL.md`, `references/`, or `hooman-contract.md`.

### Fixed
- **`tools/check-preservation.py`:** skips the leading mutable `**Next action:**` paragraph of `roadmap/*.md` in both base and target (rewritten at every checkpoint and close per `records.2`), while keeping the rest of each roadmap (decisions, milestones) checked and preventing a next-action rewrite from shielding a removed durable sentence.
- **`coding-conventions/swift/swift-conventions.md`:** cleared the stale "pending question Q3" note (Q3 was decided on 2026-11-28) and updated its header date.
- **`roadmap/reboot.md`:** updated the stale next-action line after `v1.4.0` merged and released, and recorded the `v1.4.1` freeze baseline (`D-2026-11-29i`); parked the agent-visible below-threshold off-ramp in `.claude/backlog.md` under T4 / `evolve.1`.

## [1.4.0] - 2026-11-29

Fixes from a chat-side review of `v1.3.0` (audit addendum 2026-11-29, A-29 to A-33), and the principal's answers to its questions Q11 to Q14 (D-2026-11-29d to g).

### Changed
- **The skill's description** also loads it when the user names a project that follows the method, even without a checkout (Q13). rec.1: without a checkout, read the project's `AGENTS.md` from the repository, or say governance is unconfirmed.
- **decisions.1 and subst.2:** the clean-room critique runs before a canonical change or a call on identity, direction, permissions, credentials or access, or an irreversible action; other one-way calls, such as an outward message, need only the plain ask (Q11).
- **evolve.1:** a T4 or T5 override records a review-by date and the friction it expects; with none recorded by then, the rule is a deletion candidate (Q12).
- **subst.5 is back in the core**, since evolve.4 places what a conversation triggers there; `verification.md` keeps subst.1–4.
- **subst.5 labels** regain **inferred**, a judgement from what was inspected. v1.2's three labels had dropped it.
- **proj.5:** a drafted guarded patch lives in the tranche's draft PR description, never only on this machine; the merge guard is "where installed".
- **Reference triggers:** the routing table's wording is the trigger, and each header repeats it. The review stance now loads `checkpoint.md` and `verification.md`.

### Added
- **`check-docs.py` gate:** a reference's header trigger must equal its routing row.
- **`check-preservation.py --ledger-from`:** reads the `## Ledger` table of a PR description; each row needs a kind and a reason and must account for exactly one removal. The `check` workflow runs it on every PR from the event file, and re-runs it when the description is edited; subst.4 says where the ledger lives.

## [1.3.0] - 2026-11-29

One skill, with its detail in references the core routes to by trigger, rules for how the method changes, and gates that keep a split honest. Several rules come from evaluating tw93's Waza skills (MIT, revision unverified), installed only for that evaluation. evolve.* and the preservation tool have no recorded friction and rest on the principal's override of T4 and T5 (2026-11-29). Rules for work beyond one code repository, and review rules, went to findings lines until a pilot produces friction.

### Added
- **A routing table in `SKILL.md`:** each reference, and the trigger that loads it.
- **`references/verification.md`:** verify.3–4 and subst.1–5, moved verbatim.
- **`references/evolve.md` (evolve.1–5):** rules enter from friction; promote only reusable workflow constraints; prune or split with a ledger and move before compressing; place each passage by when it loads; when a scenario earns its own reference or skill.
- **`tools/check-preservation.py`:** lists every sentence of the durable documents an edit removed, and every sentence that left the core for a reference, so each can be matched to a ledger (subst.4); with `--ledger` it fails on anything unaccounted. It sees removals only, not weakening additions. The idea comes from the Waza `health` prune ledger; the code is independent.
- **`check-docs.py` gates:** a cited rule id, range or contract trigger must be defined; each reference needs a row in the routing table, and the ids a row names must be defined in the file it routes to; the new references carry ids, budgets and the revision stamp.

### Changed
- **Moved to `references/verification.md`, verbatim:** verify.3–4 and subst.1–5. Re-entry and stop rules (entry.*, tranche.3–5) stay in the core, because the A3 cold-entry run missed the binding constraints.
- **rec.2:** a closer instruction never loosens decisions.1 or decisions.4 without the principal's explicit call.
- **decisions.1:** run the clean-room critique (subst.2) before a one-way call or canonical change lands.
- **verify.1:** claim a result only from this session's output. Friction: on 2026-11-29 an agent reported a batch fast-forward done before it re-checked it.
- **verify.3:** a regression test counts only once it has been seen failing on the unfixed code.
- **subst.4:** names the ledger and the preservation tool.
- **proj.1:** a growing guide is pruned with a ledger (evolve.3).
- **Budgets:** `SKILL.md` stays at 120 lines; each reference has 70.
- **Open questions:** whose rules win in a project an employer or co-owners govern.

## [1.2.0] - 2026-11-28

The principal's answers to the 2026-11-27 audit (its "Decisions" section). Every rule change below comes from a friction event recorded in Q4.

### Added
- **cp.8:** a change to an existing test is its own commit, with its reason, never inside the fix.
- **proj.5:** a guarded change the agent drafts ships as a patch with a one-command apply script.
- **`LICENSE-CODE`:** MIT for `tools/` and `.github/`. The docs stay CC BY 4.0.

### Changed
- **verify.3:** also check from the diff that a negative control applied.
- **subst.5:** label each material claim verified, primary source, or unverified.
- **cp.2:** a step's evidence note names the commit it checked.
- **decisions.1:** examples of outward actions now include messages, shared documents and calendar events.
- **Open questions:** sessions without Git are named, pending their own version (Q8).

### Fixed
- **The comment-review eval's grade** is confirmed, and F3 is recorded as fixed in capnproto-swift #22.

## [1.1.1] - 2026-11-28

Fixes found by a chat-side review of `v1.1.0` (audit addendum, A-25 to A-28). The rules are unchanged.

### Fixed
- **The `.skill` now includes the principal's contract** as `references/hooman-contract.md`, so contract.1 works in a session without the repository. The packer reads it from the repository root (one copy), and its revision stamp is checked with the skill's.
- **decisions.4** no longer states that a merge guard exists: it backs the rule where installed, and an agent never assumes one.
- **The contract's header** names only the section agents read (the standing triggers).
- **Traceability:** the v1.0 table now lists the escalation watch (v0.8.1 conduct.10) among the rules dropped without an explicit call.

## [1.1.0] - 2026-11-27

### Added
- **`coding-conventions/swift/comment-standard.md`:** what a comment must carry (`cm.*`), the
  Swift assumption classes with the failure each came from (`ca.*`), and the comment-review pass
  (`cr.*`). Its ids and a 110-line budget are checked.
- **Swift conventions v0.2:** compiler settings (note D) and fluency (note E), evidence labels.
- **Releases with `.skill` files:** `tools/package-skill.py` packs each skill reproducibly and
  validates it. The `release` workflow attests the files and attaches them, and the `check`
  workflow runs the gates on every PR.
- **`AGENTS.md`** for this repository (proj.1), and this changelog.
- **The 2026-11-27 full audit** (`audits/hooman-method-audits/full-audit-2026-11-27.md`).

### Changed
- **Design stances:** written in v1.0 terms. Stances replace the Chat/Executor roles, and the
  documents live here, not in `references/`.
- **`check-docs.py`** checks links in every Markdown file.

### Fixed
- **Swift conventions:** note A, since `@Test` does carry `@available`; note B, since
  `FoundationEssentials` isn't importable on macOS.
- **Records:** the stale README and roadmap lines; a broken link; historical banners.

## [1.0.0] - 2026-11-21

**Hooman Method v1.0.0: a fresh start for Git and code projects.** It carries no rules over from v0.8.x. The v0.8.x history remains in git.

Agents now work autonomously across many steps, on tooled surfaces, with pull requests, CI, and hooks available. v1.0 leans on those instead of a hand-carried relay of briefs. The principal sets intent, makes one-way calls, and merges; agents do the work in between and prove it.

### What's in it
- **[Agent rules](https://github.com/hooman/hooman-method/blob/v1.0.0/skills/hooman-assistant/SKILL.md),** organized around four axes: stances, context boundaries, decision rights, and records. They also cover:
  - re-entry: next action first, then the constraints that bind it and what waits on the principal
  - the draft PR as checkpoint
  - executable gates, and named substitutes where no gate is possible
- **[`checkpoint.md`](https://github.com/hooman/hooman-method/blob/v1.0.0/skills/hooman-assistant/references/checkpoint.md):** the draft-PR envelope and checklist template.
- **[`project.md`](https://github.com/hooman/hooman-method/blob/v1.0.0/skills/hooman-assistant/references/project.md):** the minimal project shape. Each project's `AGENTS.md` names the method revision it expects; there are no `references/` copies.
- **[The principal's contract](https://github.com/hooman/hooman-method/blob/v1.0.0/hooman-contract.md),** revised for v1.0.

### Evidence it rests on
- [Design session](https://github.com/hooman/hooman-method/blob/v1.0.0/session-starters/hooman-method-reboot-2026-08-03/design-session-2026-11-21.md), with an independent critique.
- Acceptance runs: [A3, cold re-entry](https://github.com/hooman/hooman-method/blob/v1.0.0/session-starters/hooman-method-reboot-2026-08-03/acceptance-a3-cold-reentry-2026-11-21.md), passed 13/18, and [A8, interruption and resumption](https://github.com/hooman/hooman-method/blob/v1.0.0/session-starters/hooman-method-reboot-2026-08-03/acceptance-a8-interruption-2026-11-21.md), passed.
- [Traceability table](https://github.com/hooman/hooman-method/blob/v1.0.0/session-starters/hooman-method-reboot-2026-08-03/v1.0-traceability-2026-11-21.md), with what is deferred and what is open.

### Retired
- The Chat/Executor relay, briefs and feedback files, and the C-R/C-M/C-A contracts and evidence maps.
- The workspace tree and `references/` projections.
- `hooman-harness` is frozen, with a decision due by 2027-02-21.

### Not yet covered
- knowledge vaults
- voice frontends and replacing the host
- a separate agent identity without merge rights
- another vendor's models (every acceptance run used the same model)
