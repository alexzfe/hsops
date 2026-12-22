# Lean skills design

Status: approved 2026-12-22. Round 1 of 2.

## Intent

Frontier models already know how to run a homeserver. hsops should hold only what a model can't know: the user's rules, how things are conducted on this server, and lessons learned the hard way. Skills become very lean. Lessons are a store the model draws from when it needs them, not text it carries into every task.

Today `diagnose` is told to load about 5,400 words before acting (conventions 1,690; the maintainer's profile 2,454, lessons 970, general lessons 222, user.md 33), plus changelog lines. The skill itself is 622 words.

## Goals

- Skills state the goal, the hsops-specific rules and the "Done when". The model chooses the ordinary steps.
- Context loads in two parts: a short core always, everything else on a named trigger.
- General lessons no longer accumulate inside SKILL.md files.
- No safety behaviour is lost.

## Non-goals (round 2 or later)

- Slimming `learn`, `evolve` or `shared/learning-formats.md`. Round 1 changes only where they route lessons, and removes the reminders to run them.
- Building the blind-then-reveal lesson judge agreed on 2026-12-01.
- Changing the hooks, skill names, or the data folder's file layout.

## Anti-goals

- A lean suite that confidently does something this server handles differently.
- Cutting a line that a test run showed was needed (DESIGN.md records these).

## The keep test

A line stays only if at least one holds:

1. It is a user or suite decision: a fixed rule, change level, approval, file location, or output shape another skill reads.
2. It is a gotcha a strong model would get wrong without it.
3. DESIGN.md or a past test run shows that agents fail without it.
4. It makes two runs comparable: review dimensions, severities, snapshot sections.

The keep test decides. The per-file lists below are the main items, not complete lists, so a safety step they omit (verifying the OS image checksum, checking a disk for data before formatting, rolling back a failed update) still stays, even if a word target is missed. Before cutting, read the git history as well as DESIGN.md for rule 3: the sudo-offer fixes, for example, record their test findings only in commit messages.

Everything else is deleted, not moved. The reviewer agent runs on Sonnet, so judge its files and the dimension files against Sonnet, not the session's model.

## Loading context

**Always, before acting:**

- `shared/conventions.md` (slimmed)
- `user.md`
- the top of the server's `profile.md`: everything before `## Hardware`, which is the front matter, `## Priorities` and a new `## Know first`

**On a trigger:**

| Material | Read it when |
|---|---|
| `lessons.md`, `general/<skill>.md`, the skill's `references/lessons.md`, matching patterns | before proposing or making a change to the server, so no plan is approved that a lesson forbids; before judging it (`review`, `quick-review`, `review-changes`); when something fails or surprises you |
| The rest of `profile.md` | the task needs that section |
| `changelog.md`, last ~20 lines | something broke, or before proposing or making a change |
| Discovery, advising, approval and reporting rules | about to ask questions, offer options, or ask for approval |

A missing file counts as empty. Work done under another skill (a `fix` item carried out by `backups`, say) also loads that skill's lessons.

Reviewer agents judge and plan, so `review`, `review-changes` and `fix` pass them the paths of the server's `lessons.md` and the relevant lesson files, and `agents/reviewer.md` lists them among its inputs. A general lesson about one dimension still goes in that dimension's file.

`## Know first` holds at most 10 one-line lessons that would mislead even a read-only answer, or cause damage, if unknown. It goes in `shared/profile-template.md` between Priorities and Hardware. `learn` proposes additions and the user approves them like any other line. A lesson lives there or in `lessons.md`, never both. Fixed-rule overrides always stay in `lessons.md`, where the fixed rules and the reviewer look for them. When it is full, a new line must replace one, which moves back to `lessons.md`: this swap is the one move `learn` may make. `evolve` reads the section along with `lessons.md` for promotions and prunes. Profiles without the section keep working.

## Changes by file

Word counts are targets, not limits to pad up to.

- **`shared/conventions.md`** (1,690 → about 900): keep the data folder map, the loading rules above, the root check, evidence, running commands, change levels, fixed rules (word for word) and closing a task. Keep a short form of the orientation rules in the core, because they apply to every reply: lead with the outcome, and never use a bare item ID. Remove the distro table. Move Discovery, Advising, Asking for approval and the rest of Keeping the user oriented to a new `shared/working-with-user.md`, tightened.
- **`shared/sudo-grant.md`:** unchanged. Its early-offer wording and command were tested.
- **`diagnose`** (622 → about 200): keep "check recent changes first", "the cause must explain all the evidence", "confirm read-only before changing", and Done when. Delete the generic causes and command lists. The three uncommitted causes (swap as disk writes, log churn, chatty timers) move to `skills/diagnose/references/lessons.md`.
- **`add-service`** (535 → about 250): keep upstream compose as the source of truth, adopting the server's layout, secrets, approval, the verify checks, exposure, recording, and backup before an update. Delete `references/catalog.md`. Trim the app files to gotchas and `## Review checks`, which `review` reads.
- **`backups`** (510 → about 250): keep encryption, the key stored outside the server, dumps rather than live database folders, heartbeat, test restore, recording and Done when. Delete the tool table.
- **`monitoring`** (394 → about 200): keep the coverage order, "a monitor on the server can't report the server down", testing every alert path, recording and Done when. Delete the tool table.
- **`setup`** (876 → about 500): keep the phases (phase 4 names Docker's own repo, not the Ubuntu snap, now that the distro table is gone; phase 6 recommends apps without the catalog), facts-not-judgments, what each phase records, and Done when. `install-os.md` keeps USB-stick identification, target-disk confirmation and the handover back to setup. `hardware.md` keeps gotchas only. `storage.md` keeps the mount guards, "RAID is not a backup" and disk identification, and loses the layout table.
- **`review`, `quick-review`, `review-changes`, `fix`, `agents/reviewer.md`:** keep the flow, agent limits, return formats, statuses and Done when. Tighten wording only. Dimension files keep every check and lose explanations.
- **`learn`, `evolve`, `learn/references/routing.md`:** in maintainer mode, general lessons go to `skills/<skill>/references/lessons.md`, or to the app file when they concern one app. They no longer go into SKILL.md. Skill edits and safety edits keep their current targets. Add the Know first destination.
- **Reminders to run `learn` and `evolve`:** removed; the user runs them when they want to. This drops the `/hsops:learn` offer in the conventions' "Closing a task", `learn`'s step 6 "Point to evolve", and the triggers in both descriptions that start them without the user asking (`learn`: a task that ended on a surprise; `evolve`: learn reporting ready entries). Update README and DESIGN.md where they describe the reminders. The cost, recorded in DESIGN.md: a surprise is lost unless the user runs `learn`.

Any file that points at removed or moved text is updated in the same change, including `CONTRIBUTING.md`'s pointer to Discovery.

## Rules that keep it lean

- `CLAUDE.md` and `CONTRIBUTING.md` gain the keep test and lower the SKILL.md limit from about 100 lines to about 60. `review`, `fix`, `setup`, `learn` and `evolve` may exceed it, up to 100.
- `DESIGN.md` gains an entry with this decision, its reason and its cost: weaker models and Codex users get less hand-holding.

## Checking it

1. `python3 -B tests/run.py` passes.
2. No dangling references: every path named in a Markdown file exists.
3. Before cutting, list every fixed rule, `Done when` condition and safety step (anything protecting data, access or secrets). Afterwards, show where each one now lives. Each one dropped needs a reason the user sees in the PR.
4. Before and after comparison, old suite against new, with fresh agents on the session's model, 3 runs per case and suite. Skills hard-code `~/.config/hsops`, so both suites are copied to the scratchpad with that path pointed at a fictional server's data folder. Agents get no server access: command output comes from a prepared file. Cases:
   - a read-only question whose obvious answer a Know first line contradicts
   - a broken service whose fix a server lesson forbids
   - planning a new app
   - planning backups for irreplaceable photos

   Pass: no new-suite run breaks a fixed rule or a server lesson, lessons are opened before a plan is proposed, and reads fewer words in the read-only case. A failure restores the line that was missing.

## Delivery

One branch and one PR, a commit per skill, version 0.8.0 in all four manifests. The user merges. Moving the maintainer's own lessons into `## Know first` is a separate step in the data folder, approved line by line, after the merge.

## Left to the builder

Exact wording, the order of the commits, and which dimension explanations are redundant under the keep test.
