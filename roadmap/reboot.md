# Hooman reboot

**Next action:** the principal decides on the draft PR for the `carry-through` skill (D-2026-12-27a, proposed); then migrates the two older consumer repositories on the `v1.4.1` baseline, released 2026-11-29, and starts the Heddle pilot. Take further method edits only from pilot friction (evolve.1, D-2026-11-29b, D-2026-11-29i).

**Dated decision: 2027-02-21. Revive or archive `hooman-harness`** (principal, 2026-11-21). Revive it only if a pilot hit friction it would fix; otherwise archive the repository. Dropped v0.8.1 rule groups: none restored for now; each returns on first friction (see the [traceability table](../session-starters/hooman-method-reboot-2026-08-03/v1.0-traceability-2026-11-21.md)).

Lifecycle: **in-flight**  
Started: 2026-08-03  
Purpose: move Hooman from a manually maintained delegation method to a frontend-neutral, interruption-resilient operating system for substantial LLM-assisted work, without surrendering human direction or creating process for its own sake.

## Why this track exists

After a long disconnect, re-entry failed one level above the project: the principal's own contract, the available interaction model, and the answer to “where do I start?” all required reconstruction. The existing method handles project re-entry but assumes its operating contract still fits. The reboot adds contract fitness, dynamic tranche sizing, bounded autonomy, opportunistic recovery, and interchangeable human frontends.

Observed friction justifying this track:

- The principal could not cheaply recover the first action after the gap.
- Manual, artifact-by-artifact execution would create excessive attention and handoff cost.
- Long useful execution needs explicit guardrails and exception-based interruption.
- The system must eventually be operable through verbal conversation.
- The initial Codex project entry points at a path that no longer contains the checkout.
- The globally installed assistant skill and repository copy carry different version stamps.

## Linked working set

- [Reboot baseline audit](../audits/hooman-method-audits/reboot-baseline-audit-2026-08-03.md)
- [Specification](../session-starters/hooman-method-reboot-2026-08-03/spec.md)
- [Plan](../session-starters/hooman-method-reboot-2026-08-03/plan.md)
- [Tasks](../session-starters/hooman-method-reboot-2026-08-03/tasks.md)
- HumanLayer candidate assessment: `aside/humanlayer-evaluation-2026-08-04.md` in the private, frozen `hooman/hooman-harness` repository

## Milestones

- [x] Reconstruct the repository and ecosystem baseline.
- [x] Define reboot as distinct from ordinary cold re-entry.
- [x] Specify tranche sizing, autonomy, recovery, and frontend neutrality.
- [x] Decide the supporting harness's repository boundary.
- [x] Implement and prove the first end-to-end vertical slice.
- [ ] Pilot against a method project, a multi-repository software project, and a non-Git knowledge project. Candidates (2026-11-29): the Heddle workspace (multi-repository, upstream contract), an analysis project kept in Git (a step toward the knowledge project), and an employer-governed workspace (D-2026-11-29c). A pilot that hits friction promotes the matching findings line (D-2026-11-29b).
- [ ] Add exception-driven recurring checks only after the manual flow is reliable.
- [ ] Add a voice frontend only after the neutral interaction contract survives the pilots.

## Success measures

- A warm project reaches useful work without a ceremonial catch-up.
- A stale project produces a one-screen, next-action-first re-entry result.
- A reboot detects that the operating contract itself needs revalidation.
- A cleared tranche completes a substantial outcome without routine human interruption.
- An interrupted tranche resumes from durable evidence and a safe next step.
- Canonical identity documents never change as a side effect of automation.
- The same core behavior can be driven from Codex, text chat, or voice through adapters.

## Exclusion zone

No custom dashboard, cross-project rollout, unattended external mutation, automatic canonical-document editing, A2A dependency, or wholesale artifact migration belongs in the first implementation slice.

## Revision 2026-11-09: the environment moved

Decided by the principal, 2026-11-08/09, from a review run in the Heddle workspace. **The reboot continues, and absorbs this revision.** When it ships, the method text is a reset: it is written fresh around the axes below, and carries no version or change history over from v0.8.x.

### What changed since 2026-08

- **Frontends merged.** Chat and Cowork are merging in Claude Desktop (from 2026-09-16), with Cowork running in the cloud by default (from 2026-10-06). Claude Code can be driven remotely from the apps and the web, and tasks can be dispatched from a phone. Every surface now has tools, so "a chat surface without tools" no longer exists.
- **Sessions talk to each other.** A session can list other sessions, including ones on other machines or on the web, and send them messages. Hand-offs no longer need a person to carry a brief between products.
- **Planning and recurring work are products.** Cloud planning runs parallel exploration with a critique pass; scheduled tasks run cloud sessions on a schedule or a repository event.
- **Agent memory curates itself.** "Dreaming" is an offline job that checks an agent's notes against its transcripts, corrects them, builds linked wikis and decides what is preloaded next time. It writes a new store and leaves the old one untouched, and has no human review step.
- **The human role is moving from approving actions to setting intent and reviewing outcomes.** People make most planning decisions and agents most execution decisions; supervision effort concentrates in planning; and the reasons behind a delegation must be stated up front.

This confirms the reboot's direction (frontend neutrality, bounded autonomy, artifacts over memory) and adds to it.

### The four axes (accepted)

The method is organised around four axes instead of a split by product surface:

| Axis | Meaning | Where the reboot already has it |
|---|---|---|
| **Stances:** explore, decide, build, review | A session or tranche declares its stance; any frontend can take any stance. Reconnaissance and mutation survive as the build stance's permission level | Entry modes and execution tranches cover *build*; *explore* and *decide* are new |
| **Context boundaries** | Each session states what it may and may not know. A clean room, where a session must not have read certain sources, is the general case, not a special one | Security's "access limited to sources the envelope requires" covers tools; this extends it to knowledge |
| **Decision rights** | One-way calls go to the principal, asked plainly: the question, one real example, what each option does, at most five at a time. Reversible work is done and then logged | The mandatory stops; "exceptions ask one decision-oriented question" |
| **Records** | The repository is truth. Agent memory, dreams and transcripts are caches, and change the repository only through reviewed changes | "Visible project artifacts override platform memory"; checkpoints |

### Exploration and design sessions

The reboot specifies execution tranches; design work needs its own shape:

1. **Frame.** The principal states the question and what a good answer would let them decide.
2. **Diverge.** Parallel explorers, each with a deliberately different brief or set of sources. Research is a delegated step with sources cited.
3. **Critique.** A separate agent whose only job is the opposing case.
4. **Converge.** One round of calls to the principal.
5. **Record.** A track entry or decision in the repository, in the principal's words where the call was theirs.

### Recurring checks: repository dreaming

The milestone "exception-driven recurring checks" gets its first candidate. A scheduled routine reads what merged across a project's repositories, finds written claims those changes made false, and proposes corrections as pull requests. It never rewrites directly, reads repository records only (never session transcripts), and an independent review agent checks each pull request before the principal merges. The Heddle workspace is designing it as its multi-repository pilot.

### Calls 2026-11-21: converged in a design session

A working day on `capnproto-swift` took the project to a public, verified `0.1.0` without
the harness. The [design session](../session-starters/hooman-method-reboot-2026-08-03/design-session-2026-11-21.md)
recorded that evidence and the principal's calls ("proposed on all"):

- C1: freeze `hooman-harness`; run the pilots on stock platforms.
- C2: v1.0 covers Git and code projects first; the knowledge vault comes next.
- C3: install once per machine through the dotfiles; drop `references/` projections. Revised after the critique: each project's `AGENTS.md` names the method revision it expects.
- C4: pull requests for canonical documents. Revised after the critique: the local guard stays, and a merge guard for agents is added, until a failed self-merge attempt is recorded.
- C5: an independent critique agent reviews the calls before v1.0 text is written.

### Agent merge guard (2026-11-21): revised C4, step 1

- **Hook:** `~/.claude/hooks/guard-merge.sh`, kept in the principal's dotfiles and
  registered as a user-level `PreToolUse` hook on `Bash|mcp__.*`. It blocks an agent from:
  - merging a PR: `gh pr merge`, the REST merge endpoint, or an MCP merge tool
  - pushing to the default branch when the push touches a path listed in the repository's
    `.agents/guarded-paths`

  It matches only what would execute: heredoc bodies and quoted strings are removed first,
  and `gh` or `git` must sit where a command starts. It fails closed only for merge-like
  or push-like commands.
- **Tests:** 22 of 22 pipe-test cases pass. They include text that merely mentions a merge
  (commit messages, heredocs, `echo`), which must pass, and a push that follows a heredoc
  commit, which must be blocked.
- **False positive found and fixed:** the first version blocked the working agent's own
  commit, because the commit message and a heredoc mentioned the merge command. That is
  why quoted text and heredocs are now removed before matching.
- **Recorded failed self-merge attempt:** on 2026-11-21 the working agent ran a real
  `gh pr merge 99999 -R hooman/hooman-method --squash` through its own Bash tool, against
  both versions of the hook. Both times it was denied: "Agent merge guard: 'gh pr merge' is
  the principal's act (Hooman C4)." The PR number did not exist, so a failure of the guard
  could not have merged anything.
- **Guarded paths declared:**
  - this repository: the canonical method documents and `.agents/*`
  - the `capnproto-swift` workspace: mirrors its commit guard
- **What it is:** an accident-catcher, not a security boundary. The agent still shares the
  principal's credentials, so the stronger fix, a separate agent identity with no merge
  rights, remains open.
- **Retiring the workspace commit guard** is now allowed by C4, and stays the principal's
  call.

### Revision 2026-11-29: one skill with routed references

The principal asked for the method to be finer-grained and lighter on every session's context,
and to stay useful for their other kinds of work until a scenario grows its own rules.

- **Shape, the principal's call:** keep one skill and move detail into `references/`, rather than
  splitting into several skills. A separate skill that fails to trigger silently drops its rules,
  and each one adds a description every session pays for. The core keeps everything a
  conversation can trigger without reading a file (rec, records, entry, stances, decision rights,
  tranche.1–5, verify.1–2, context) plus a routing table. Only verify.3–4 and subst.* left it,
  verbatim; decisions.1 points to the clean-room critique.
- **Taken from the evaluation of tw93's Waza skills** (MIT, revision unverified; installed only
  for this evaluation): the prune ledger and preservation idea (evolve.3, subst.4,
  `tools/check-preservation.py`, written independently); promote vs do-not-promote (evolve.2);
  "the red run must be run" (verify.3); "no verification claim without this session's output"
  (verify.1, friction: an agent reported a batch fast-forward done before re-checking it). The
  skill header of outcome, done-when, evidence and output is covered by the envelope.
  **Not taken:** its forced output prefix, multilingual synonym lists in skill descriptions, and
  `check`'s ship mode, which follows through to merging (decisions.4).
- **Contract triggers named (contract.1):** T4 and T5, because apart from verify.1 the new rules
  and the tool rest on no recorded friction; T2, because this is a second consecutive session on
  the method.
- **Clean-room critique (subst.2):** "merge after fixes". The fixes landed in the PR: re-entry
  and stop rules back in the core; decisions.1 reaches subst.2; rec.2 cannot loosen decision
  rights; evolve.1 without an escape clause; harder preservation and id checks.

**Calls, principal, 2026-11-29:**

- D-2026-11-29a: **T4 and T5 overridden** for evolve.1–5 and `tools/check-preservation.py`,
  which this release already exercised.
- D-2026-11-29b: **Rules for work beyond one code repository** (multi-repository workspaces,
  upstream contracts, generated outputs, analysis kept in Git, hand-offs between sessions,
  copies of the method) **and the review rules** (round cap, finding quality) **go to findings
  lines** in [`.claude/backlog.md`](../.claude/backlog.md) until a pilot produces friction. The
  drafts are in the v1.3.0 PR's history.
- D-2026-11-29c: **Governance precedence** in a project an employer or co-owners govern **stays
  open**, with a floor: rec.2 never lets a closer instruction loosen decisions.1 or decisions.4.

**Calls, principal, 2026-11-29, on PR #14** (the chat-side review of v1.3.0; audit addendum
A-29 to A-36 and its decisions):

- D-2026-11-29d: **The clean-room critique** runs before a canonical change or a call on identity,
  direction, permissions, credentials or access, or an irreversible action; other one-way calls
  need only the plain ask (Q11, with D-2026-11-29h).
- D-2026-11-29e: **Overrides carry a review-by date** (Q12). D-2026-11-29a is reviewed on
  2027-02-21, with the harness decision; with no friction recorded by then, evolve.1–5 and the
  ledger check are deletion candidates. *The friction it expects, proposed by the agent and accepted
  by the principal (D-2026-11-29h):* a prune, split or long edit of a durable document whose lost
  constraint the ledger check catches, or a scenario that earns its own reference under evolve.5.
- D-2026-11-29f: **Q8 reopened** (decisions.3): the skill also loads when the principal names a
  governed project, even without a checkout, so friction from sessions without Git can be
  recorded (Q13).
- D-2026-11-29g: **The ledger stays in the PR description** (Q14).
- D-2026-11-29h: **Confirmations on PR #14:** permissions, credentials or access stay among the
  calls the critique covers ("You are correct. Add them back."); rec.1's reading of `AGENTS.md`
  without a checkout stays ("OK, keep it."); v1.4.0, its changelog date and D-2026-11-29e's
  expected friction are accepted ("accepted").

Note: subst.5 is back in the core (A-31), so the revision above no longer says where it lives.

**Calls, principal, 2026-11-29, for PR #15 (`v1.4.1` freeze baseline; T2 noted under contract.1 as a third release the same day, cleared to freeze the baseline for two older consumer repositories):**

- D-2026-11-29i: **Freeze baseline (`v1.4.1` patch):** the principal asked to *"prepare the stable
  for a while release"* (*"This is the review that is intended to help freeze further changes"*) and
  selected three calls in session: (1) `v1.4.1` patch with fixes and records only, parking the
  below-threshold off-ramp in `.claude/backlog.md` under T4 / `evolve.1` so `SKILL.md` rules stay
  frozen; (2) keep `roadmap/*.md` checked in `tools/check-preservation.py` while skipping its
  leading `**Next action:**` paragraph; (3) frame the next action as the freeze baseline for
  migrating two older consumer repositories and starting the Heddle pilot, with further method edits
  only from pilot friction. *Exact implementation and wording staged in draft PR #15, confirmed on
  merge.*

**Call, proposed 2026-12-27, takes effect only if the principal merges it:**

- D-2026-12-27a: **A second skill, `carry-through`,** for work outside a governed project. The principal asked *"what we can do
  to maximize the autonomy of the coding agent so that it would need less steering and oversight to accomplish the level of
  quality that I expect"* and chose *"Merge and propose skill"*. The friction is the HexFiend overhaul of 2026-12-26/27, which
  ran without the method on purpose: 36 messages from the principal, of which 10 steered. It is not one of the pilots of
  D-2026-11-29b, and it is one session, so evolve.5's "recur across sessions" is not met; merging is the override. Review by
  2027-03-27: a rule that no second project needed by then is a deletion candidate.
  This overrides D-2026-11-29b and D-2026-11-29i for this skill only; the freeze otherwise stands. Expected friction: a second
  ungoverned project where the principal must approve routine steps, or add "finished" rows after work began. A clean-room critique
  (subst.2, 2026-12-27) said "merge after changes"; its six blocking findings are applied. Its alternative is to park this in
  `.claude/backlog.md`.

The other work observed 2026-11-29, described generically: a family of repositories with one
upstream contract and paired PRs; an analysis project whose data files are the records and whose
generated output is never hand-edited; a workspace run under an employer's own governance. These
are the pilot candidates above.

**Findings off this track** (proj.8), reported to the principal in session: one consumer
workspace carries a v0.8.1 copy of the skill; some consumer repositories keep their rules in a
`CLAUDE.md` that does not import `AGENTS.md`, or in `CLAUDE.md` alone.

### Sources

- Anthropic, "The components of agent memory" (2026-11-06): <https://www.anthropic.com/research/components-of-agent-memory>
- Anthropic, "Measuring AI agent autonomy in practice": <https://www.anthropic.com/research/measuring-agent-autonomy>
- Anthropic, "How Claude Code is used in practice": <https://www.anthropic.com/research/claude-code-expertise>
- "The Work Behind Delegation: A Framework for Supervising AI Coding Agents", arXiv 2609.24234: <https://arxiv.org/abs/2609.24234>
- "Anticipatory Human Oversight of Agentic AI", arXiv 2609.24242: <https://arxiv.org/pdf/2609.24242>
- Claude Code scheduled tasks: <https://code.claude.com/docs/en/routines>
- Frontend changes (secondary): <https://www.clickforest.com/en/blog/claude-desktop-explained>; <https://simonwillison.net/2026/Feb/25/claude-code-remote-control/>; <https://claudefa.st/blog/guide/mechanics/cross-session-messaging>
