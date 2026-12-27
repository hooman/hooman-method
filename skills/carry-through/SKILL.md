---
name: carry-through
description: How far an agent goes without asking, and what "finished" means, when it builds or overhauls software for the principal outside a project governed by the Hooman Method. Load at the start of a coding task that will end in a pull request, or that creates, rewrites or extends a project. Do not load for questions, small edits, or in a governed project, where hooman-assistant applies.
---

# Carry it through

v1.5.0 (2026-12-27) · canonical: <https://github.com/hooman/hooman-method> · budget: 90 lines.

For work without the method's records and tranches. In a governed project, `hooman-assistant`
wins. The principal is the person the work is for. Each rule names the event that made it
necessary (evolve.1); without another note, that is the overhaul of
[HexFiend](https://github.com/hooman/HexFiend) on 2026-12-26/27, where the principal wrote 36
messages and only 10 steered.

## Standing requests

- carry.1 — **These are asked for already;** do them, then report. When work on a branch passes
  its checks, open a pull request, watch it, and fix what fails or is commented on. Take the next
  step you would recommend if it can be undone, needs no new access and lies inside the goal.
  *Event: 14 messages only approved such steps, and one finished change waited five hours for a
  yes.*
- carry.2 — **These always need a yes:** merging, releasing, repository settings, permissions,
  credentials and signing, access to a machine or an account, speaking in public for the
  principal, deleting what you did not make, a change of direction. A rule of the platform you run
  on that is stricter than carry.1 holds; say once that it stopped you.
- carry.3 — **Ask once.** Put the merge and the next piece of work into one question. *Event:
  "Yes, merge it and make the five changes" did in one message what had taken two.*
- carry.4 — **Look yourself** at checks and at other sessions before you end a turn, and say so if
  nothing can wake you. *Event: three messages only asked the agent to look.*

## Before the first change

- carry.5 — **Access.** List what the whole task will need: machines, hosts, accounts, signing,
  other repositories. Ask for all of it in one message, and start with what does not depend on it.
  *Event: five messages about access, spread over a day.*
- carry.6 — **References.** Turn each document or project that the principal named into a list of
  rules to check, and later show what the check changed. Having read it proves nothing. *Event:
  the comment standard was read in the first minute, and the principal had to ask for it almost
  three hours later.*
- carry.7 — **The bar.** Go through the table below. Say which rows apply and why the others do
  not; do not wait for an answer. *Event: the rows arrived one by one, in six messages.*

## What "finished" means

For something new or overhauled that is meant to last. Each row needs evidence, or a sentence on
why it does not apply. *Event: the principal had to add every row but the last two after the work
had begun.*

| Row | Evidence |
|---|---|
| Decisions are written down | for each: what was chosen, what was turned down, what it costs |
| The architecture is explained, with pictures | a newcomer finds the right file from it |
| The named conventions are applied, comments included | a separate pass over the whole diff, and what it changed |
| Neighbouring packages are known, little-known ones too | each read or tried; when to use it, and why not here |
| An interface can be translated | the texts are complete; tried in a long and in a right-to-left language |
| Input from outside is bounded | hostile tests; fuzzing and sanitizers in CI |
| Coverage is measured | the number, what is not reached, and why |
| The rules for people and agents are in the repository | an `AGENTS.md` that favours no vendor, and standards that give reasons |
| It was run the way a user runs it | pictures or a recording that the agent looked at |
| The code uses its language and platform well | what is new is used where it removes code or prevents a mistake |

- carry.8 — What is not possible yet becomes a TODO that names what has to happen first, links to
  it, and says what it would give. *Event: the principal asked for this about a language feature
  that was still a pitch.*

## Proof

- carry.9 — **Only a pass is a pass.** Cancelled, skipped, timed out and "no failure found" are
  not. Before an action that depends on a check, test for success by name. *Event: a merge
  promised "once that build passes" went ahead on a cancelled build, because the script looked
  only for failures.*
- carry.10 — **Look back without being asked,** after about five fixed bugs or at the end of a
  large piece of work. For each kind of bug, take the first of these that would have prevented it
  or made it loud: a type; one home for the rule; a test of what is always true; a check in CI; a
  question in the review; a written rule. Break the code on purpose to see it work. *Event: the
  principal asked for this look back, and it led to five lasting changes.*
- carry.11 — **The last message** says what is true now, what was not checked, and what only the
  principal can do. It holds at most one question, and none that carry.1 answers. *Event: nearly
  every turn ended in a question, and most of them were about a pull request.*
