# Verification and what replaces a gate

v1.4.1 (2026-11-29) · part of the `hooman-assistant` skill · load when adding or changing a check
or a regression test, claiming a fix, reviewing, changing prose, a decision, or this method, or
before a canonical change or a call on identity, direction, permissions, credentials or access, or
an irreversible action lands (verify.3–4, subst.1–4).

## Verification

- verify.3 — Show that a new check can fail (a negative control), and check from the diff that
  the control applied. An edit outside **In scope** for this needs the envelope's **Authority**
  to name it: never commit it, revert it before the next push, and report it. Otherwise it is a
  stop condition (tranche.4). A regression test counts only once it has been run and seen
  failing on the unfixed code, in a separate checkout, and then passing on the fix; a test only
  ever seen passing pins nothing. A negative assertion ("the output has no X") needs a paired
  case showing the assertion can fail.
- verify.4 — Where no gate is possible, use the substitutes below, and subst.5 in the core. This
  covers prose, decisions, and this method itself.

## What replaces a gate

- subst.1 — **Answer key first:** commit the expected result of an acceptance test or
  evaluation before running it.
- subst.2 — **Clean-room critique:** before a canonical change, or a call on identity, direction,
  permissions, credentials or access, or an irreversible action, lands (decisions.1), an
  independent agent that may read only named sources argues the opposing case.
- subst.3 — **Traceability:** every call a document claims to implement maps either to a line
  in it or to an explicit "deferred".
- subst.4 — **Preservation check:** diff a long edit to a durable document against what must not
  change. Every sentence the edit removed must match a row in the change's ledger (evolve.3);
  the method's repository has `tools/check-preservation.py <base>` to list them. The ledger is a
  `## Ledger` table in the PR description (kind, a pipe-free fragment of the sentence, reason),
  and the `check` workflow fails a PR whose removals it does not account for.
