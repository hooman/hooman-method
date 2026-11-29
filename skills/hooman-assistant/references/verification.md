# Verification and what replaces a gate

v1.3.0 (2026-11-29) · part of the `hooman-assistant` skill · load when adding or changing a
check, claiming a fix, reviewing, or changing prose, a decision, or this method (verify.3–4,
subst.1–5, review.1–2).

## Verification

- verify.3 — Show that a new check can fail (a negative control), and check from the diff that
  the control applied. An edit outside **In scope** for this needs the envelope's **Authority**
  to name it: never commit it, revert it before the next push, and report it. Otherwise it is a
  stop condition (tranche.4). A regression test counts only once it has been run and seen
  failing on the unfixed code, in a separate checkout, and then passing on the fix; a test only
  ever seen passing pins nothing. A negative assertion ("the output has no X") needs a paired
  case showing the assertion can fail.
- verify.4 — Where no gate is possible, use the substitutes below. This covers prose, decisions,
  and this method itself.

## What replaces a gate

- subst.1 — **Answer key first:** commit the expected result of an acceptance test or
  evaluation before running it.
- subst.2 — **Clean-room critique:** before a one-way call or a canonical change lands, an
  independent agent that may read only named sources argues the opposing case.
- subst.3 — **Traceability:** every call a document claims to implement maps either to a line
  in it or to an explicit "deferred".
- subst.4 — **Preservation check:** diff a long edit to a durable document against what must not
  change. Every sentence the edit removed must match a row in the change's ledger (evolve.3);
  the method's repository has `tools/check-preservation.py <base>` to list them.
- subst.5 — **Provenance:** external facts carry a source and a date. Label each material claim
  verified (with tool and date), primary source, or unverified.

## Review

From the evaluation of tw93's Waza `check` skill, adopted by the principal's override of T4
(pending in the v1.3.0 PR, 2026-11-29).

- review.1 — One outcome gets at most three review-and-fix rounds. From the second, review only
  the new diff and the re-checks it needs, and never report a finding twice. A third round that
  still finds new problems stops the patching: question the approach, and ask (tranche.4, in
  the core).
- review.2 — A finding names the file and line, the input or state that triggers it, and why
  existing guards do not catch it; without these, drop it or mark it advisory. A clean review
  that states what it covered is a complete result; never pad one.
