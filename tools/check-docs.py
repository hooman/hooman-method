#!/usr/bin/env python3
"""Check the small invariants that keep the Hooman docs lean (v1.4)."""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/hooman-assistant/SKILL.md"
CHECKPOINT = "skills/hooman-assistant/references/checkpoint.md"
PROJECT = "skills/hooman-assistant/references/project.md"
VERIFICATION = "skills/hooman-assistant/references/verification.md"
EVOLVE = "skills/hooman-assistant/references/evolve.md"
COMMENTS = "coding-conventions/swift/comment-standard.md"
CARRY = "skills/carry-through/SKILL.md"

# The core loads whenever the skill does; detail goes to a reference (evolve.4), so the
# core's budget never grows past v1.2's 120. References load on their trigger and get a page each.
LINE_BUDGETS = {
    "hooman-contract.md": 90,
    SKILL: 120,
    CHECKPOINT: 70,
    PROJECT: 70,
    VERIFICATION: 70,
    EVOLVE: 70,
    COMMENTS: 110,
    CARRY: 90,
}

# Rule ids must be unique within a file and across files.
RULE_FILES = {
    "hooman-contract.md": r"\*\*(T\d+)\s+—",
    SKILL: r"^-\s+([a-z]+\.\d+)\s+—",
    CHECKPOINT: r"^-\s+((?:cp|tranche)\.\d+)\s+—",
    VERIFICATION: r"^-\s+((?:verify|subst)\.\d+)\s+—",
    EVOLVE: r"^-\s+(evolve\.\d+)\s+—",
    PROJECT: r"^-\s+(proj\.\d+)\s+—",
    COMMENTS: r"^-\s+((?:cm|ca|cr)\.\d+)\s+—",
    CARRY: r"^-\s+(carry\.\d+)\s+—",
}

# The checkpoint template is load-bearing: a resuming agent relies on these fields.
CHECKPOINT_MARKERS = [
    "## Envelope",
    "- **Outcome:**",
    "- **Why:**",
    "- **In scope:**",
    "- **Excluded:**",
    "- **Proof:**",
    "- **Stop conditions:**",
    "- **Authority:**",
    "## Checklist",
    "- [ ] 1. Design: approach written here, before any code",
]

# All skill files carry the same method revision.
VERSIONED = [SKILL, CHECKPOINT, PROJECT, VERIFICATION, EVOLVE]
VERSION_RE = re.compile(r"^v(\d+\.\d+\.\d+) \(\d{4}-\d{2}-\d{2}\)", re.M)

# Rule ids cited in the live documents must be defined in RULE_FILES. Audits and session
# records are historical: they cite ids as they were, so they are not checked.
CITED_IN = ["AGENTS.md", "README.md", "hooman-contract.md", "hooman-method-context.md"]
CITED_GLOBS = ["skills/**/*.md", "design-stance/**/*.md", "coding-conventions/**/*.md"]
# A cited id, or a range such as `subst.1–5` (every id in it is checked), or a contract
# trigger such as `T4`. Wildcards such as `cp.*` name a family and are not checked.
CITE_RE = re.compile(
    r"(?<![\w.])(?:((?:rec|records|entry|stance|decisions|contract|tranche|verify|subst|context"
    r"|cp|proj|review|evolve|shape|carry)\.)(\d+)(?:[–-](\d+))?|(T\d+))\b"
)


def cited(body: str) -> set[str]:
    ids: set[str] = set()
    for prefix, first, last, trigger in CITE_RE.findall(body):
        if trigger:
            ids.add(trigger)
            continue
        end = int(last) if last else int(first)
        ids.update(f"{prefix}{n}" for n in range(int(first), end + 1))
    return ids

# Every reference the skill carries must be routed from SKILL.md, or no agent loads it.
REFERENCES_DIR = "skills/hooman-assistant/references"
VERSION_LINE = re.compile(r"^v\d+\.\d+\.\d+ \(\d{4}-\d{2}-\d{2}\)")
PACKED_REFERENCES = ["hooman-contract.md"]

LINK_RE = re.compile(r"\]\((?!https?://|mailto:|#)([^)#\s]+)")


def text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def check_line_budgets(errors: list[str]) -> None:
    for path, budget in LINE_BUDGETS.items():
        count = len(text(path).splitlines())
        if count > budget:
            errors.append(f"{path}: {count} lines exceeds budget {budget}")


def check_rule_ids(errors: list[str]) -> None:
    all_ids: list[tuple[str, str]] = []
    for path, pattern in RULE_FILES.items():
        found = re.findall(pattern, text(path), re.M)
        if not found:
            errors.append(f"{path}: no rule ids found")
        for rule_id, count in Counter(found).items():
            if count > 1:
                errors.append(f"{path}: duplicate rule id {rule_id}")
        all_ids.extend((rule_id, path) for rule_id in found)
    for rule_id, count in Counter(rule_id for rule_id, _ in all_ids).items():
        if count > 1:
            paths = sorted({p for found_id, p in all_ids if found_id == rule_id})
            errors.append(f"duplicate rule id {rule_id} across {', '.join(paths)}")


def check_checkpoint_template(errors: list[str]) -> None:
    body = text(CHECKPOINT)
    for marker in CHECKPOINT_MARKERS:
        if marker not in body:
            errors.append(f"{CHECKPOINT}: template missing {marker!r}")


def check_versions(errors: list[str]) -> None:
    versions = {}
    for path in VERSIONED:
        m = VERSION_RE.search(text(path))
        if not m:
            errors.append(f"{path}: no 'vX.Y.Z (YYYY-MM-DD)' revision line")
        else:
            versions[path] = m.group(1)
    if len(set(versions.values())) > 1:
        errors.append(f"skill files disagree on revision: {versions}")


def defined_ids() -> set[str]:
    ids: set[str] = set()
    for path, pattern in RULE_FILES.items():
        ids.update(re.findall(pattern, text(path), re.M))
    return ids


def check_cited_ids(errors: list[str]) -> None:
    defined = defined_ids()
    paths = list(CITED_IN)
    for glob in CITED_GLOBS:
        paths.extend(str(p.relative_to(ROOT)) for p in sorted(ROOT.glob(glob)))
    for path in paths:
        for rule_id in sorted(cited(text(path))):
            if rule_id not in defined:
                errors.append(f"{path}: cites {rule_id}, which no rule file defines")


def check_references_routed(errors: list[str]) -> None:
    skill = text(SKILL)
    names = [p.name for p in sorted((ROOT / REFERENCES_DIR).glob("*.md"))] + PACKED_REFERENCES
    for name in names:
        # A routing-table row: the reference first, then a non-empty trigger cell.
        row = re.compile(rf"^\| \[?`{re.escape(name)}`[^|]*\|\s*([^|\s][^|]*)\|", re.M)
        match = row.search(skill)
        if not match:
            errors.append(f"{SKILL}: reference {name} has no row in the routing table")
            continue
        # Each explicit id the row names must be defined in the file it routes to.
        routed = f"{REFERENCES_DIR}/{name}"
        if routed in RULE_FILES:
            defined = set(re.findall(RULE_FILES[routed], text(routed), re.M))
            for rule_id in sorted(cited(match.group(1)) - defined):
                errors.append(f"{SKILL}: routing row for {name} names {rule_id}, not defined there")
        # The routing row is the trigger's one wording: a reference's header says "load when
        # <trigger> (<ids>)" with the same trigger, or the two drift apart unseen (2026-11-29
        # review: the review stance loaded nothing by the table, though headers named it).
        # The packed contract is the principal's document and has no such header.
        if (ROOT / routed).exists():
            stamp = next(p for p in text(routed).split("\n\n") if VERSION_LINE.match(p))
            header = " ".join(stamp.split())
            said = re.search(r"load when (.+?)(?: \(|\.$)", header)
            row_trigger = " ".join(match.group(1).split()).split(" (", 1)[0]
            if not said:
                errors.append(f"{routed}: header has no 'load when' trigger")
            elif said.group(1) != row_trigger:
                errors.append(
                    f"{routed}: header trigger '{said.group(1)}' differs from its routing row "
                    f"'{row_trigger}'"
                )


def markdown_files() -> list[str]:
    """Every Markdown file in the repository. A relative link anywhere can break, and a
    roadmap link into a sibling repository did, unseen, while only five files were checked."""
    return sorted(
        str(p.relative_to(ROOT)) for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )


def check_relative_links(errors: list[str]) -> None:
    for path in markdown_files():
        base = (ROOT / path).parent
        for target in LINK_RE.findall(text(path)):
            if not (base / target).exists():
                errors.append(f"{path}: broken relative link {target}")


def main() -> int:
    errors: list[str] = []
    check_line_budgets(errors)
    check_rule_ids(errors)
    check_checkpoint_template(errors)
    check_versions(errors)
    check_relative_links(errors)
    check_cited_ids(errors)
    check_references_routed(errors)

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print("docs ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
