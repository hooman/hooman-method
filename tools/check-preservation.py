#!/usr/bin/env python3
"""List the sentences of the durable documents that an edit removed (subst.4).

Compares the guarded Markdown documents at a base revision with the same set now. A sentence
counts as kept when the same text, whitespace-normalised, still appears in any of them, so
moving a rule into a reference file or re-wrapping a paragraph passes. Every sentence reported
lost must match a row in the change's preservation ledger: deleted or edited, with a reason.

Paragraphs are joined before splitting, because the documents are hard-wrapped and a moved
line that re-wraps would otherwise look lost. Headings, table rules, code fences and blank
lines are not counted, and neither are revision stamps (`vX.Y.Z (YYYY-MM-DD) ...`), which every
release changes, nor the leading `**Next action:**` paragraph of `roadmap/*.md` (stripped from
both base and target, because `records.2` rewrites it at every checkpoint and close while the
rest of each roadmap stays checked and a mutable next-action line must not shield a removed
durable sentence). A sentence from another document does not count as kept merely because the
README quotes it.

A sentence that left the skill's core (`SKILL.md`) but survives in a reference is reported as
DEMOTED: it is kept, but loads less often, which a ledger must also justify.

With --ledger FILE, each non-blank line of FILE is text that marks an accounted-for sentence
(lost or demoted) when it occurs in it; the exit status is then 1 only for sentences no line
accounts for. Without it, every lost sentence fails.

With --ledger-from FILE, the ledger is the `## Ledger` table of a Markdown file, such as a pull
request's description: one row per passage, `| kind | fragment | reason |`, where the fragment is
pipe-free text taken from the sentence (12 characters or more), and kind is keep, move, edit or
delete. Each row must account for exactly one removal: a row that matches several, or none, fails.
Rows inside code fences are ignored. The `check` workflow passes the PR description this way, so
the ledger travels with the change it accounts for.

Limits: it sees removals and demotions only. A sentence added next to a rule can still weaken
it, so a review of the diff's additions stays necessary.

Usage:
    tools/check-preservation.py BASE [--head REV] [--ledger FILE] [--ledger-from FILE]

BASE and REV are git revisions. Without --head, the working tree is compared. Read-only: it
runs `git ls-tree` and `git show` and writes nothing. Exit 0 when nothing is lost, 1 when
sentences are lost, 2 on a usage or git error.

The idea comes from the prune ledger and moved-line check in tw93's Waza `health` skill (MIT);
this is an independent implementation. Adopted by the principal's override of T5, 2026-11-29.
"""

from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# The documents whose wording is durable: the guarded paths' Markdown, and the README.
DOCUMENTS = (
    "AGENTS.md",
    "README.md",
    "hooman-contract.md",
    "hooman-method-context.md",
    "roadmap/*.md",
    "skills/*.md",
    "design-stance/*.md",
    "coding-conventions/*.md",
)

CORE = "skills/hooman-assistant/SKILL.md"
QUOTING = {"README.md"}
STAMP = re.compile(r"^v\d+\.\d+\.\d+ \(\d{4}-\d{2}-\d{2}\)")
NEXT_ACTION = re.compile(r"^\*\*Next action:\*\*")
SKIP_LINE = re.compile(r"^\s*(#|```|\|?\s*:?-{3,}|$)")
SENTENCE_END = re.compile(r"(?<=[.;!?])\s+(?=[A-Z`*(\"“])")
ITEM_START = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")


def git(*args: str) -> str:
    result = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def selected(paths: list[str]) -> list[str]:
    # fnmatch's * crosses '/', so "skills/*.md" covers every skill file at any depth.
    return sorted(p for p in paths if any(fnmatch.fnmatch(p, g) for g in DOCUMENTS))


def files_at(rev: str | None) -> dict[str, str]:
    if rev is None:
        tracked = git("ls-files").splitlines()
        untracked = git("ls-files", "--others", "--exclude-standard").splitlines()
        paths = selected(tracked + untracked)
        return {p: (ROOT / p).read_text(encoding="utf-8") for p in paths if (ROOT / p).is_file()}
    paths = selected(git("ls-tree", "-r", "--name-only", rev).splitlines())
    return {p: git("show", f"{rev}:{p}") for p in paths}


def strip_next_action(text: str) -> str:
    """Drop a roadmap track's leading `**Next action:**` paragraph (proj.2), and nothing else."""
    out: list[str] = []
    state = "seek"  # seek -> drop | done
    for line in text.splitlines():
        stripped = line.lstrip()
        if state == "seek":
            if not stripped or stripped.startswith("#"):
                out.append(line)
                continue
            if NEXT_ACTION.match(stripped):
                state = "drop"
                continue
            state = "done"
        elif state == "drop":
            if (
                not stripped
                or SKIP_LINE.match(line)
                or ITEM_START.match(line)
                or stripped.startswith("|")
            ):
                state = "done"
            else:
                continue
        out.append(line)
    return "\n".join(out)


def sentences(text: str) -> list[str]:
    """Normalised sentences: paragraphs and list items joined, then split at sentence ends."""
    blocks: list[list[str]] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            blocks.append([])
            continue
        if in_fence or SKIP_LINE.match(line):
            blocks.append([])
            continue
        if ITEM_START.match(line) or line.lstrip().startswith("|") or not blocks:
            blocks.append([])
        blocks[-1].append(line.strip())
    found = []
    for block in blocks:
        joined = " ".join(block).strip()
        joined = ITEM_START.sub("", joined)
        for part in SENTENCE_END.split(joined):
            norm = " ".join(part.split())
            if len(norm) >= 12 and not STAMP.match(norm):
                found.append(norm)
    return found


KINDS = {"keep", "move", "edit", "delete"}


def ledger_rows(markdown: str, errors: list[str]) -> list[str]:
    """Fragments from the `## Ledger` table: `| kind | fragment | reason |` (evolve.3)."""
    rows, inside, fenced = [], False, False
    for line in markdown.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            inside = line.strip() == "## Ledger"
            continue
        if not inside or not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or set(cells[1]) <= set("-: ") or cells[0].lower() == "kind":
            continue
        fragment = " ".join(cells[1].split())
        if cells[0].lower() not in KINDS:
            errors.append(f"ledger row '{fragment}': kind '{cells[0]}' is not one of {sorted(KINDS)}")
        elif len(fragment) < 12:
            errors.append(f"ledger row '{fragment}': fragment shorter than 12 characters")
        elif not cells[2]:
            errors.append(f"ledger row '{fragment}': no reason")
        else:
            rows.append(fragment)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("base", help="the base revision, e.g. origin/main")
    parser.add_argument("--head", help="compare this committed revision instead of the tree")
    parser.add_argument("--ledger", type=Path, help="lines that account for lost sentences")
    parser.add_argument("--ledger-from", type=Path, help="a Markdown file with a ## Ledger table")
    args = parser.parse_args()
    try:
        before = files_at(args.base)
        after = files_at(args.head)
    except RuntimeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    def durable(path: str, text: str) -> str:
        return strip_next_action(text) if path.startswith("roadmap/") else text

    before = {p: durable(p, t) for p, t in before.items()}
    after = {p: durable(p, t) for p, t in after.items()}

    def flat(paths) -> str:
        return " ".join(" ".join(after[p].split()) for p in paths)

    everywhere = flat(after)
    unquoted = flat(p for p in after if p not in QUOTING)
    core_now = flat(p for p in after if p == CORE)
    found: list[tuple[str, str, str]] = []
    for path, text in before.items():
        corpus = everywhere if path in QUOTING else unquoted
        for sentence in sentences(text):
            if sentence not in corpus:
                found.append(("LOST", path, sentence))
            elif path == CORE and sentence not in core_now:
                found.append(("DEMOTED", path, sentence))

    ledger = []
    if args.ledger:
        ledger = [line.strip() for line in args.ledger.read_text(encoding="utf-8").splitlines()]
        ledger = [line for line in ledger if line]
    row_errors: list[str] = []
    table: list[str] = []
    if args.ledger_from:
        table = ledger_rows(args.ledger_from.read_text(encoding="utf-8"), row_errors)
        ledger += table
    open_items = 0
    for kind, path, sentence in found:
        accounted = any(entry in sentence for entry in ledger)
        open_items += not accounted
        mark = " (ledger)" if accounted else ""
        print(f"{kind}{mark} {path}: {sentence}")
    # A table row accounts for exactly one removal: a fragment that matches several could absorb
    # an unrelated loss, and one that matches none is a stale row (2026-11-29 critique).
    for fragment in table:
        hits = sum(fragment in sentence for _, _, sentence in found)
        if hits != 1:
            row_errors.append(f"ledger row '{fragment}' accounts for {hits} removals, not 1")
    for error in row_errors:
        print(f"LEDGER {error}")
    lost = sum(kind == "LOST" for kind, _, _ in found)
    print(
        f"{lost} lost, {len(found) - lost} demoted across {len(before)} document(s) at "
        f"{args.base}; {open_items} not in a ledger"
    )
    return 1 if open_items or row_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
