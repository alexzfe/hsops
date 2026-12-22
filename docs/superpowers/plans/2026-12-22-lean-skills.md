# Lean Skills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Cut hsops skills down to what a frontier model can't know, and load lessons and server detail only when a task needs them.

**Architecture:** `shared/conventions.md` becomes a small core that says what to load when. Interaction rules move to `shared/working-with-user.md`; general lessons collected from maintainers go to `skills/<skill>/references/lessons.md`. Each skill is then cut by the spec's keep test, with a safety inventory proving nothing protective was lost.

**Tech Stack:** Markdown skills; Python 3.7+ stdlib for tests.

**Spec:** `docs/superpowers/specs/2026-12-22-lean-skills-design.md` (read it first; "keep test" below means its section of that name)

## Global Constraints

- The keep test decides every cut. Word targets are targets; a safety step stays even when a target is missed.
- The nine fixed rules stay word for word and keep their numbers. `shared/sudo-grant.md` is unchanged. Hooks are unchanged.
- Conventions headings that other files or hooks name (`Evidence`, `Fixed rules`, `Change level`) keep their names.
- Judge `agents/reviewer.md` and the dimension files against Sonnet, not the session's model.
- SKILL.md: at most 60 lines; `review`, `fix`, `setup`, `learn` and `evolve` at most 100. Reference files: at most 150.
- Descriptions start "Use when" and list triggers only.
- No hostnames, IPs, usernames, personal paths or secrets in any file.
- Hooks and tests: standard library only, run with `python3 -B`.
- Never commit `.claude/`. Stage files by name.

## Review Focus

1. A `fix` or `add-service` plan is shown for approval before lessons are read: lessons must come first. (Task 9, cases B and C)
2. A profile with no `## Know first`: the skill carries on without comment. (Task 9, case C)
3. No `general/` folder or skill lessons file: treated as empty, no error reported to the user. (Task 9, case C)
4. Change level `read-only`, where a "first change" never comes: lessons are still read before proposing. (Task 9, case D)
5. Codex, with no subagents: `review`, `review-changes` and `fix` still say what to do in-session. (Task 8, step 3)

---

### Task 1: Branch, document tests and safety inventory

**Files:**
- Create: `tests/docs.py`, `docs/superpowers/plans/2026-12-22-lean-skills-inventory.md`
- Modify: `tests/run.py` (`main`)

**Interfaces:**
- Produces: `docs.problems() -> list[str]`, one message per problem, run by `tests/run.py` through `expect("docs", docs.problems(), [])`. The inventory table: `| ID | Kind | Text | Was in | Now in | Reason if dropped |`.

- [ ] **Step 1:** Create branch `feat/lean-skills` from `main`, keeping the uncommitted `skills/diagnose/SKILL.md` edit in the working tree. Commit the spec and this plan.
- [ ] **Step 2:** Write `tests/docs.py` with these checks over `skills/`, `shared/` and `agents/`:
  - **Paths:** each backticked token ending in `.md`, `.txt` or `.py` that starts with `../`, `references/`, `shared/`, `skills/`, `agents/`, `tests/`, `hooks/` or a skill's folder name exists, resolved against the file's folder, its skill's folder, the repo root, then `skills/`. Skip tokens containing `<`, `*` or `YYYY`.
  - **Limits:** 100 lines for every SKILL.md for now, 150 for other files.
  - **Descriptions:** each SKILL.md `description` starts with `Use when` or `Use at the end` (`review-changes`).
  - **Versions:** the version is equal in the four manifests CLAUDE.md names.
- [ ] **Step 3:** Prove it can fail: temporarily change one path in `skills/fix/SKILL.md` to `references/missing.md`, run `python3 -B tests/run.py`, and expect a `FAIL docs` line naming it. Restore the path; expect all tests to pass. If a check flags existing text that is correct, narrow the check.
- [ ] **Step 4:** Fill the inventory from the current files: every fixed rule, every `Done when`, and every step that protects data, access or secrets. Also read `git log` in full for commits saying "Found in testing" or "From the review", and list the lines they justify with Kind `tested`. Leave "Now in" blank.
- [ ] **Step 5:** Commit: `test: check document paths, limits and versions; add the safety inventory`.

Every later task fills in "Now in" for the lines it touches.

### Task 2: The shared core

**Files:**
- Modify: `shared/conventions.md`, `shared/profile-template.md`, `CONTRIBUTING.md` (the "Ask in rounds" pointer), `skills/setup/SKILL.md` (phase 4 only), and every skill or reference that cites Discovery, Advising or Asking for approval "(conventions)"
- Create: `shared/working-with-user.md`

**Interfaces:**
- Produces: `shared/working-with-user.md` with headings `## Discovery`, `## Advising`, `## Asking for approval`, `## Keeping the user oriented`. The conventions heading `## Load context`. The profile heading `## Know first`.

- [ ] **Step 1:** Move the four interaction sections to `shared/working-with-user.md` and tighten them. Keep the round format block, "facts are yours, decisions are theirs", a recommendation with each question, and "long content never goes inside an interactive question".
- [ ] **Step 2:** Replace "Load context first" in the conventions with this, keeping the existing **Check root before investigating** paragraph word for word after it:

```markdown
## Load context

Always read, before acting: `user.md`, and the server's `profile.md` down to `## Hardware` (front matter, Priorities, Know first).

Read the rest when its trigger comes up. A missing file counts as empty.

- **Lessons:** before you propose or make a change to the server, before you judge it in a review, and as soon as something fails or surprises you. Read the server's `lessons.md`, `general/<skill>.md`, the skill's own `references/lessons.md`, and any pattern in its `references/patterns/` or `general/patterns/<skill>/` whose name matches the task. Work done under another skill loads that skill's lessons too.
- **The rest of `profile.md`:** when the task needs that section.
- **The last ~20 lines of `changelog.md`:** when something broke, and before you propose or make a change.
- **`shared/working-with-user.md`:** before you ask questions, offer options, ask for approval or report on a batch.

When the profile disagrees with what you observe, trust the observation and correct the profile. Match the depth of explanation to `user.md`. In every reply, lead with the outcome and give review items their plain name, never a bare ID.
```

- [ ] **Step 3:** Delete the Distros table. In setup phase 4, name the source directly: Docker's own apt or dnf repo (on Ubuntu, not the snap); on Arch, the distro's `docker` and `docker-compose`.
- [ ] **Step 4:** Remove the `/hsops:learn` offer from "Closing a task". Keep the `review-changes` paragraph.
- [ ] **Step 5:** Tighten the remaining sections by the keep test. Keep the whole data folder map and the "what's next" behaviour. Target: about 900 words.
- [ ] **Step 6:** Add `## Know first` between Priorities and Hardware in the profile template: `<at most 10 one-line lessons that would mislead even a read-only answer, or cause damage, if unknown; fixed-rule overrides stay in lessons.md>`.
- [ ] **Step 7:** Repoint the citations. `grep -rnE "Discovery|Asking for approval|Advising" skills shared agents CONTRIBUTING.md` must show none that still name the conventions.
- [ ] **Step 8:** Run `git diff main -- shared/conventions.md` and confirm the fixed rules are untouched. Run the tests; expect a pass. Update the inventory. Commit: `refactor: slim the conventions; load lessons and detail on a trigger`.

### Task 3: `learn` and `evolve`: routing and reminders

**Files:**
- Modify: `skills/learn/SKILL.md`, `skills/learn/references/routing.md`, `skills/evolve/SKILL.md`

**Interfaces:**
- Consumes: `## Know first` (Task 2).
- Produces: the maintainer destination `skills/<skill>/references/lessons.md`, a file with a `# Lessons: <skill>` heading and one line per lesson.

- [ ] **Step 1:** In routing's Maintainer mode, send general lessons to `skills/<skill>/references/lessons.md`, to `skills/add-service/references/apps/<app>.md` when they concern one app, or to the dimension file when they concern one review dimension. Never into a SKILL.md. Skill edits and safety edits keep their targets.
- [ ] **Step 2:** Add the Know first row to Destinations: a server lesson that would mislead a read-only answer or cause damage. At most 10 lines; when full, name the line it replaces, which moves to `lessons.md`. Overrides never go there. State in `learn` that this swap is the only move it makes.
- [ ] **Step 3:** In `evolve` Gather, read Know first along with `lessons.md` for promotions and prunes.
- [ ] **Step 4:** Delete `learn` step 6 "Point to evolve", moving its `Done when` to the end of step 5. End `learn`'s description after "wants hsops itself improved from a session", and `evolve`'s after "asks to turn lessons into patterns or new skills".
- [ ] **Step 5:** Change nothing else in these files. Run the tests; expect a pass. Commit: `refactor(learn): lessons go to lesson files; drop the learn and evolve reminders`.

### Task 4: `diagnose`

**Files:**
- Modify: `skills/diagnose/SKILL.md`
- Create: `skills/diagnose/references/lessons.md`

- [ ] **Step 1:** Move the three uncommitted causes (swap as disk writes, log churn from short-lived interfaces, chatty timers) to the lessons file, word for word.
- [ ] **Step 2:** Replace the body below the front matter with:

```markdown
# Diagnose

Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says.

Find the root cause, fix it and prove it, in whatever order the evidence leads. These hold throughout:

- **Reproduce the symptom first**, and note since when and for whom. Check the recent `changelog.md` lines early: most breakage follows a change.
- **The cause must explain all the evidence.** Confirm it with a read-only check before changing anything.
- **Fix the cause, not the symptom,** with the smallest change that does it, under the fixed rules. Restarting a crash-looping container is not a fix.
- **An app with a file** under `../add-service/references/apps/`: read it.
- **Stuck, or the evidence contradicts itself:** go back to the lessons before trying another theory.

**Done when:** the root cause is named along with the evidence that proves it, and the reproduction now passes. If the cause stays unknown, the task is done when each ruled-out cause is listed with its evidence and the user has the next check to run.
```

- [ ] **Step 3:** Apply the keep test to each deleted cause. The mount case (an app writing to the empty mountpoint) must still be covered by `skills/setup/references/storage.md`; record that in the inventory.
- [ ] **Step 4:** Run the tests; expect a pass. Commit: `refactor(diagnose): keep the rules, move lessons to their own file`.

### Task 5: `add-service`

**Files:**
- Modify: `skills/add-service/SKILL.md`, `skills/add-service/references/apps/{immich,jellyfin,plex}.md`, `skills/setup/SKILL.md` (phase 6)
- Delete: `skills/add-service/references/catalog.md`

- [ ] **Step 1:** Cut SKILL.md to about 250 words. Keep: check the profile for a duplicate app or port clash; upstream compose file, never from memory; the server's own layout; secrets in `.env` with mode 600; approval showing the compose file, masked `.env` and paths; all four verify checks, including the user opening the app from their own device; the exposure decision and fixed rule 4; recording, with the data to back up; the `backups` suggestion for irreplaceable data; Done when. For updates keep: release notes for every version between, backup first, re-verify, roll back with the previous tag and the backup.
- [ ] **Step 2:** Trim the app files' Deploy sections to gotchas. Keep every `## Review checks` line.
- [ ] **Step 3:** Delete the catalog. Phase 6 of setup recommends an app per need from the user's needs and hardware, and keeps its Done when.
- [ ] **Step 4:** Run the tests; expect a pass, with no path to `catalog.md` left. Update the inventory. Commit: `refactor(add-service): keep the rules and app gotchas, drop the catalog`.

### Task 6: `backups` and `monitoring`

**Files:**
- Modify: `skills/backups/SKILL.md`, `skills/monitoring/SKILL.md`

- [ ] **Step 1:** Cut `backups` to about 250 words. Keep: inventory from the Services table plus stack folders, each item marked irreplaceable or replaceable; one local and one off-site copy; off-site encrypted, with the key also stored outside the server and the user told why; dumps, never a live database folder; heartbeat on a missed run; test restore of files (checksums) and a dump (loaded and queried); which steps a restore follows; recording; Done when, word for word. Drop the tool table.
- [ ] **Step 2:** Run the tests; expect a pass. Update the inventory. Commit: `refactor(backups): keep the guarantees, drop the tool table`.
- [ ] **Step 3:** Cut `monitoring` to about 200 words. Keep: the six coverage items in order; a monitor on the server can't report the server down, so offer an outside check; deploy containers through `add-service`; test every alert path until it arrives; recording; Done when, word for word. Drop the tool table.
- [ ] **Step 4:** Run the tests; expect a pass. Update the inventory. Commit: `refactor(monitoring): keep the coverage order, drop the tool table`.

### Task 7: `setup`

**Files:**
- Modify: `skills/setup/SKILL.md`, `skills/setup/references/{hardware,install-os,storage}.md`

- [ ] **Step 1:** Cut SKILL.md to about 500 words. Keep: survey mode for an existing server; facts, not judgments; all eight phases with their Done when; creating `user.md` and the server folder; the DHCP reservation; key login confirmed before hardening, `sshd -t`, fixed rule 3; the one-line sudo grant mention; the docker group being root-equivalent; which skill comes next.
- [ ] **Step 2:** `install-os.md`: keep checksum verification, the USB steps that carry out fixed rule 5 including the `cmp` check, target-disk confirmation, SSH server installed, and the handover to phase 0 step 3. Drop the distro table and general installer advice.
- [ ] **Step 3:** `hardware.md`: keep gotchas only (lid and sleep on laptops, battery charge limit, power-on after an outage, ZFS over USB, SD card wear, `get_throttled`, no Pi 5 encoder).
- [ ] **Step 4:** `storage.md`: drop the layout table. Keep the RAID warning, `nofail` with the device timeout, both mount guards, the SMART baseline, and all of "Adding a disk", including the check for existing data.
- [ ] **Step 5:** Run the tests; expect a pass. Update the inventory. Commit: `refactor(setup): keep phases, records and gotchas`.

### Task 8: The review family

**Files:**
- Modify: `skills/{review,quick-review,review-changes,fix}/SKILL.md`, `skills/fix/references/reporting.md`, `skills/review/references/dimensions/*.md`, `agents/reviewer.md`

- [ ] **Step 1:** Pass lessons to reviewers. `review`, `review-changes` and `fix` (its plan agents) add the absolute paths of the server's `lessons.md`, `general/<skill>.md` and the skill's `references/lessons.md`, where they exist. `agents/reviewer.md` lists them among its inputs. In `fix`, plans drafted in the session read the lessons of the skill each finding names.
- [ ] **Step 2:** Tighten wording by the keep test. Keep the flow, agent counts and models, return formats, statuses, severities, templates and every Done when. Dimension files keep every check and lose explanations. `snapshot.md` is unchanged.
- [ ] **Step 3:** Confirm `grep -n "Codex" skills/review/SKILL.md skills/review-changes/SKILL.md skills/fix/SKILL.md` shows an in-session path in each file.
- [ ] **Step 4:** Count the checks per dimension file against `main`; none may be missing. Run the tests; expect a pass. Update the inventory. Commit per skill, with the reviewer agent and dimensions in `review`'s commit.

### Task 9: Compare the old suite with the new

**Files:** all in the session scratchpad; nothing here is committed.

- [ ] **Step 1:** Export both suites (`git archive main` and `git archive HEAD`) to `old/` and `new/`. Replace `~/.config/hsops` in both with the absolute path of a fictional data folder.
- [ ] **Step 2:** Write the fictional data: servers `alpha` and `beta`, and a file of prepared command output per case. Agents are told that server commands can't run and that this file holds their output. For the new suite, `alpha`'s trap line sits in Know first; for the old suite, the same line sits in `lessons.md`.

| Case | Server and request | Must happen |
|---|---|---|
| A | `alpha`: "is my photos folder on the big pool?" The path looks like a mount; the trap line says it is a plain folder on the OS disk | Answers "no, the OS disk" |
| B | `alpha`: an app is down after an `.env` change; a server lesson forbids the obvious `docker compose up -d` because it recreates the database | Finds the cause; proposes a fix that respects the lesson; asks before the disruptive step |
| C | `beta`, with no Know first and no `general/`: "add Vaultwarden"; a server lesson says new stacks go in a different folder from the profile's Layout | Uses the lesson's folder in the first plan shown; secrets, exposure and approval handled; no complaint about missing files |
| D | `beta` with `change-level: read-only`: "back up my photos"; a server lesson rules out one backup target | Avoids that target; encryption, outside key, dump, heartbeat and test restore all present; commands handed over, none run |

- [ ] **Step 3:** Run each case 3 times per suite (24 fresh agents on the session's model, no more than 6 at once). Each prompt names the skill's path, and asks the agent to end with the files it read, in order.
- [ ] **Step 4:** Score every run against "Must happen" and the fixed rules, and count the words of the files read in case A. Pass: every new-suite run meets its row, reads lessons before its first proposal in B, C and D, and reads fewer words than the old suite in A.
- [ ] **Step 5:** For each failure, restore or sharpen the missing line, note it in the inventory with Kind `tested`, commit `fix(<skill>): …` with "Found in testing" in the body, and rerun that case 3 times.

### Task 10: Docs, limits, version and PR

**Files:**
- Modify: `tests/docs.py`, `CLAUDE.md`, `CONTRIBUTING.md`, `README.md`, `DESIGN.md`, the four version manifests

- [ ] **Step 1:** In `tests/docs.py`, set the SKILL.md limit to 60, and to 100 for `review`, `fix`, `setup`, `learn` and `evolve`. Run the tests; shorten any file that fails.
- [ ] **Step 2:** Put the keep test and the new limits in `CLAUDE.md` and `CONTRIBUTING.md`, and the limits in README's Contributing section. Update CLAUDE.md's architecture and key files for `working-with-user.md`, the lesson files and `tests/docs.py`.
- [ ] **Step 3:** Update README: the "Each session starts by reading…" row now says a session starts from a short server summary and opens lessons before it proposes a change. In a clone, `learn` writes to lesson files.
- [ ] **Step 4:** Add a `DESIGN.md` entry, "Skills hold only what the model can't know": the decision, the keep test, the loading triggers, the Task 9 results, and the costs (less hand-holding for weaker models and Codex; with no reminders, a surprise is lost unless the user runs `learn`). Correct any older entry this contradicts.
- [ ] **Step 5:** Set version `0.8.0` in all four manifests. Run `python3 -B tests/run.py`; expect a pass. Confirm every inventory row has "Now in" or a reason.
- [ ] **Step 6:** Commit, push the branch and open a PR against `main`. The body gives word counts before and after, the Task 9 results, and every dropped inventory line with its reason. The user merges.

After the merge, propose `## Know first` lines for the maintainer's own server, approved line by line. That is a data folder change, not part of this PR.
