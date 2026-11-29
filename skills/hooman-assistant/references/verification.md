# Verification and what replaces a gate

v1.2.0 (2026-11-28) · part of the `hooman-assistant` skill · load when adding or changing a
check, claiming a fix, reviewing, or changing prose, a decision, or this method (verify.3–4,
subst.1–5).

## Verification

- verify.3 — Show that a new check can fail (a negative control), and check from the diff that
  the control applied. An edit outside **In scope** for this needs the envelope's **Authority**
  to name it: never commit it, revert it before the next push, and report it. Otherwise it is a
  stop condition (tranche.4).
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
  change.
- subst.5 — **Provenance:** external facts carry a source and a date. Label each material claim
  verified (with tool and date), primary source, or unverified.
