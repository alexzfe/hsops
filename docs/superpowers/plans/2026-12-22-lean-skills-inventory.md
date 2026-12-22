# Lean skills: safety inventory

What the suite protected before it was cut. Every task that touches a line fills in "Now in" (where it lives afterwards) or "Reason if dropped".

- **Was in** is `file:line` at commit 660b46c, plus the then uncommitted edit to `skills/diagnose/SKILL.md` (the lines for swap, log churn and chatty timers).
- **Text** is the whole source line without its list marker, with `|` escaped. The one exception is the sudo grant command, which is described.
- **Kind:** `fixed` is a fixed rule; `done` a Done when condition; `tested` a line a test run or review justified (evidence below); `safety` a step that protects data, access or secrets; `lesson` one of `diagnose`'s common causes, listed so the cut can account for each.
- `shared/sudo-grant.md` and the hooks are not changed by this work; the grant's lines are listed all the same.

| ID | Kind | Text | Was in | Now in | Reason if dropped |
|---|---|---|---|---|---|
| F1 | fixed | Copy a config file to `<file>.bak-YYYYMMDD` before editing it. | shared/conventions.md:113 | shared/conventions.md, Fixed rules |  |
| F2 | fixed | A **disruptive** change is anything that touches data, access or a running service. It needs the user's go-ahead for that specific change, with the rollback stated. The guard hook backs this up: it asks the user directly before commands that destroy data, and denies other disruptive commands once until you've shown the go-ahead. `guard: off` in a profile turns it off for that server. | shared/conventions.md:114 | shared/conventions.md, Fixed rules |  |
| F3 | fixed | While changing access settings (sshd, firewall, network, Tailscale), keep the current session open and prove the new state works over a second connection. | shared/conventions.md:115 | shared/conventions.md, Fixed rules |  |
| F4 | fixed | Anything exposed to the public internet sits behind TLS and authentication. Access over the LAN or a tailnet can go without them. | shared/conventions.md:116 | shared/conventions.md, Fixed rules |  |
| F5 | fixed | Write only to a block device identified by running `lsblk` before and after it was plugged in, and confirmed by the user by model and size. | shared/conventions.md:117 | shared/conventions.md, Fixed rules |  |
| F6 | fixed | A backup isn't finished until a test restore has succeeded. | shared/conventions.md:118 | shared/conventions.md, Fixed rules |  |
| F7 | fixed | An optimization isn't finished until it's been measured before and after. | shared/conventions.md:119 | shared/conventions.md, Fixed rules |  |
| F8 | fixed | Append every change to `changelog.md` as `YYYY-MM-DD <what> (<why>)`, and update `profile.md` in the same turn when a fact changed. | shared/conventions.md:120 | shared/conventions.md, Fixed rules |  |
| F9 | fixed | Secrets live only in the server's own files (a stack's `.env` with mode 600, or the backup tool's key file). They never go into the data folder or the suite. | shared/conventions.md:121 | shared/conventions.md, Fixed rules |  |
| D1 | done | **Done when** no choice ahead depends on something still assumed. | shared/conventions.md:59 | shared/working-with-user.md, Discovery |  |
| D2 | done | **Done when:** every check in step 6 passes and step 8 is written. | skills/add-service/SKILL.md:36 | skills/add-service/SKILL.md, Deploy, Done when |  |
| D3 | done | **Done when:** every irreplaceable item has a local copy and an off-site copy, the first backup has completed, a withheld heartbeat has raised an alert, and a test restore has succeeded, with the date recorded. | skills/backups/SKILL.md:41 | skills/backups/SKILL.md, Done when |  |
| D4 | done | **Done when:** the root cause is named along with the evidence that proves it, and the step 1 reproduction passes. If the cause stays unknown, the task is done when each ruled-out cause is listed with its evidence and the user has the next check to run. | skills/diagnose/SKILL.md:23 | skills/diagnose/SKILL.md, Done when (reworded: "the reproduction now passes") |  |
| D5 | done | **Done when:** every entry in the data folder is in a list or seen to need nothing. | skills/evolve/SKILL.md:21 |  |  |
| D6 | done | **Done when:** each entry has a level and a target file, and each new skill has its trigger test written. | skills/evolve/SKILL.md:36 |  |  |
| D7 | done | **Done when:** the list is in that order, with counts, sessions and cost or severe event on each entry. | skills/evolve/SKILL.md:42 |  |  |
| D8 | done | **Done when:** every placed entry has a diff, or a draft that has had its check. | skills/evolve/SKILL.md:56 |  |  |
| D9 | done | **Done when:** the user has said which items to write. | skills/evolve/SKILL.md:62 |  |  |
| D10 | done | **Done when:** every gathered entry is written, declined, or left with its reason ("1 occurrence, cost 3 min: waiting"). | skills/evolve/SKILL.md:73 |  |  |
| D11 | done | **Done when:** the user has confirmed the items. | skills/fix/SKILL.md:16 |  |  |
| D12 | done | **Done when:** every item has a plan, or is reported as not fixable with the reason. | skills/fix/SKILL.md:35 |  |  |
| D13 | done | **Done when:** the user has approved the plans to run. | skills/fix/SKILL.md:45 |  |  |
| D14 | done | **Done when:** the baseline file holds both. | skills/fix/SKILL.md:54 |  |  |
| D15 | done | **Done when:** every approved item is `done`, or the batch stopped at a failure the user has seen. | skills/fix/SKILL.md:77 |  |  |
| D16 | done | **Done when:** `review-changes` has finished and the summary is given. | skills/fix/SKILL.md:87 |  |  |
| D17 | done | **Done when:** each remaining candidate is one short sentence with its evidence named. | skills/learn/SKILL.md:39 |  |  |
| D18 | done | **Done when:** every harvested candidate has been written, logged, shared or declined by the user. | skills/learn/SKILL.md:82 | skills/learn/SKILL.md, 5. Offer to share upstream |  |
| D19 | done | **Done when:** each coverage item the user chose has a check, each check has been seen to alert on the user's device, and the profile records it all. | skills/monitoring/SKILL.md:31 | skills/monitoring/SKILL.md, Done when |  |
| D20 | done | **Done when:** the report has been presented and saved. | skills/quick-review/SKILL.md:57 |  |  |
| D21 | done | **Done when:** the list of changes is complete. With no changes to review, say so and stop. | skills/review-changes/SKILL.md:14 |  |  |
| D22 | done | **Done when:** the review has returned, or reported as failed with the reason. | skills/review-changes/SKILL.md:21 |  |  |
| D23 | done | **Done when:** the result has been shown and any problems saved. | skills/review-changes/SKILL.md:29 |  |  |
| D24 | done | **Done when:** the priorities are saved and the dimensions are listed. | skills/review/SKILL.md:24 |  |  |
| D25 | done | **Done when:** every section of snapshot.md is filled, or marked unavailable with the reason. | skills/review/SKILL.md:30 |  |  |
| D26 | done | **Done when:** every chosen dimension has returned its findings, or reported as failed with the reason. | skills/review/SKILL.md:45 |  |  |
| D27 | done | **Done when:** the report has been presented and saved. | skills/review/SKILL.md:76 |  |  |
| D28 | done | **Done when:** `user.md` and the server folder exist, and Claude can run a command on the server (over SSH, even with a password, or locally). | skills/setup/SKILL.md:23 |  |  |
| D29 | done | **Done when:** the profile's Hardware, OS and LAN IP sections are filled from command output, the form-factor checks are applied or declined, and the user has the summary. | skills/setup/SKILL.md:46 |  |  |
| D30 | done | **Done when:** `ssh <alias> true` passes without a password, and the profile's Access section is filled. | skills/setup/SKILL.md:59 |  |  |
| D31 | done | **Done when:** the chosen method reaches the server from another device, or the user declined. The profile records either. | skills/setup/SKILL.md:71 |  |  |
| D32 | done | **Done when:** `docker run --rm hello-world` and `docker compose version` both succeed as the admin user. | skills/setup/SKILL.md:77 |  |  |
| D33 | done | **Done when:** every data disk is mounted at boot as storage.md describes, and the profile's Disks and Layout sections record it. | skills/setup/SKILL.md:83 |  |  |
| D34 | done | **Done when:** the user has confirmed the apps and the order. | skills/setup/SKILL.md:89 |  |  |
| D35 | done | **Done when:** every chosen app meets add-service's done-when. | skills/setup/SKILL.md:95 |  |  |
| D36 | done | **Done when:** Claude runs a command on the server over SSH. Return to setup phase 0, step 3. | skills/setup/references/install-os.md:59 |  |  |
| D37 | done | **Done when:** `findmnt` shows the disk at its mountpoint after `mount -a` (or after a reboot, if the user agrees to one), and the profile is updated. | skills/setup/references/storage.md:40 |  |  |
| T1 | tested | `backlog.md`: where outstanding work lives. It holds only pointers: one line for the current review file and one line per unfinished plan. Item and step statuses stay in those files, never copied here. A skill that saves a review or a plan updates this file in the same step. A plan whose last step is done drops off it. | shared/conventions.md:19 | shared/conventions.md, Data folder |  |
| T2 | tested | **Check root before investigating.** Include `sudo -n true` in the first batch of server commands. If it fails and the task will need root (per-process I/O of other users' processes, SMART, `dmesg`, `iotop`, root-owned logs or configs), stop there: read `shared/sudo-grant.md` and make the offer as a short message of its own, before any findings. Don't plan around root without offering first. | shared/conventions.md:37 | shared/conventions.md, Load context |  |
| T3 | tested | Later sessions read the data folder as fact, so write to it only what has evidence: command output or a file seen in this session, or the user's own words. Anything else, such as an inference or a guess or something that "should be true", gets checked first with a read-only command or asked of the user. If it can't be confirmed, it doesn't get written. Preferences go into `user.md` only when the user has stated or confirmed them. Each line is one short sentence with no hedging. The evidence hook backs this up: the first write to each file in a session is sent back once, asking for the evidence, and so is any write with hedged lines. | shared/conventions.md:41 | shared/conventions.md, Evidence |  |
| T4 | tested | Root commands use `sudo -n`. When sudo needs a password, hand the exact command to the user to run in their own terminal and ask for the output. Unless `user.md` turns it off or the user already declined it in this conversation, also offer a timed passwordless sudo grant as the other choice, following `shared/sudo-grant.md`. When root turns out to be needed later in a task, offer it then, under the same rules; never save the offer for the end of a report. | shared/conventions.md:85 | shared/conventions.md, Running commands |  |
| T5 | tested | Offer it as soon as you know root will help the task and sudo needs a password. Often that is at planning time, before investigating: when the plan includes checks that need root (per-process I/O of other users' processes, SMART, `dmesg`, root-owned logs or configs), offer right after the first `sudo -n` fails, even if that was only a probe. Otherwise offer the moment it comes up mid-task: | shared/sudo-grant.md:7 |  |  |
| T6 | tested | a root command the task needs fails with "a password is required"; | shared/sudo-grant.md:9 |  |  |
| T7 | tested | you are about to skip a check, estimate around it, or leave something untraced because you lack root. | shared/sudo-grant.md:10 |  |  |
| T8 | tested | A failed probe on a task that needs no root is not a reason to offer. Never plan around root silently, and never save the offer for the end of a report. | shared/sudo-grant.md:12 |  |  |
| T9 | tested | Make the offer its own short message: one line on what root is for, then the two choices. No findings, report or other decisions in it. Then stop and wait for the answer. | shared/sudo-grant.md:14 |  |  |
| T10 | tested | Don't offer it when `user.md` has `Passwordless sudo offer: off`, or when the user already turned it down in this conversation. Picking choice 1 counts as turning it down. Then hand over each command alone for the rest of the conversation. | shared/sudo-grant.md:19 |  |  |
| T11 | tested | Before offering, run `sudo -V \| head -1` on the server. The grant needs classic sudo 1.8.20 or later, a POSIX login shell for the user (bash, dash or zsh, not fish) and GNU or busybox `date`, which rules out FreeBSD-based systems. sudo-rs (Ubuntu's default from 25.10) and older sudo don't support deadlines, so there, or when the other needs aren't met, don't offer it. Say why in one line and hand over the command alone. | shared/sudo-grant.md:21 |  |  |
| T12 | tested | Print it exactly as written, with only `<alias>` and `<SECONDS>` filled in. Never edit any other part of it. Tell the user to paste it into their own terminal, not into Claude. It asks for their sudo password once. | shared/sudo-grant.md:27 |  |  |
| T13 | tested | The grant command block: `ssh -t <alias> 'f=$(mktemp) && …` (timed NOTAFTER rule, numeric uid, visudo check in one root call) | shared/sudo-grant.md:32 |  |  |
| T14 | tested | The rule names the user by numeric ID (`#1000`), so no username can be misread as an alias. | shared/sudo-grant.md:39 |  |  |
| T15 | tested | It's staged under a name with a dot, which sudo ignores, and checked with `visudo` before it goes live, so a broken file can't lock the user out of sudo. | shared/sudo-grant.md:40 |  |  |
| T16 | tested | Install, check and move happen in one root call. A wrong password or a failed check stops it there, removes the staging file and prints "grant NOT applied". | shared/sudo-grant.md:41 |  |  |
| T17 | tested | The message the command prints is not proof. Check with `sudo -n true`. Only when that passes is the grant on. Then continue the task where it stopped. `sudo -n cat /etc/sudoers.d/99-hsops-nopasswd` shows the deadline. If the grant runs out mid-task, the next failed `sudo -n` is a new wall: offer it again, under the same rules. | shared/sudo-grant.md:47 |  |  |
| T18 | tested | **Claude never creates, extends or edits the grant file**, even while sudo works without a password. Only the user's own terminal writes it. Claude may remove it when the user asks to turn the grant off. | shared/sudo-grant.md:49 |  |  |
| T19 | tested | With `access: local`, that's `sudo rm -f /etc/sudoers.d/99-hsops-nopasswd`. | shared/sudo-grant.md:59 |  |  |
| T20 | tested | Passwordless sudo offer: off   (only when the user asked to stop the offer; otherwise leave this line out) | shared/user-template.md:6 |  |  |
| T21 | tested | If the passwordless sudo grant hasn't come up yet, mention in one line that it's offered whenever a command needs a password (`../../shared/sudo-grant.md`). | skills/setup/SKILL.md:57 |  |  |
| T22 | tested | Draft one plan per item in this session, without changing anything. A fix is **high-risk** when it touches storage, boot, the network or access, or needs a reboot. With subagents (Claude Code), start one `hsops:reviewer` agent in **plan** mode per high-risk item, in parallel, on the most capable model (`opus`). Only high-risk items get one, because a plan agent costs about as much as a whole review dimension. Each plan follows the skill named in its finding and has this shape: | skills/fix/SKILL.md:20 |  |  |
| T23 | tested | **Dimensions:** start one `hsops:reviewer` agent in **verify** mode per dimension the approved plans touch, all in parallel, and save the checks that pass now. | skills/fix/SKILL.md:52 |  |  |
| T24 | tested | high-risk fixes only: one `hsops:reviewer` agent in **verify** mode, given the baseline and the file of every dimension the fix touched, finds no check that passed in the baseline failing now. One agent per fix, not one per dimension, because these checks repeat for every high-risk fix in the batch. In Codex, run these checks in this session. | skills/fix/SKILL.md:68 |  |  |
| T25 | tested | Don't run the `review` skill unless the user asks for it: it would repeat the same day's open items, and it can't confirm scheduled jobs that haven't run yet. | skills/fix/SKILL.md:83 |  |  |
| T26 | tested | the hsops sudo grant: `ls -l /etc/sudoers.d/99-hsops-nopasswd; sudo -n cat /etc/sudoers.d/99-hsops-nopasswd` | skills/review/references/snapshot.md:30 |  |  |
| T27 | tested | **Sudo grant:** `/etc/sudoers.d/99-hsops-nopasswd` is the timed passwordless sudo grant (`shared/sudo-grant.md`). An active grant is a note with its deadline, not a finding. A rule in that file without `NOTAFTER` is **Fix now**: hsops never writes one. A file whose deadline has passed does nothing; leave it out. | skills/review/references/dimensions/security.md:18 |  |  |
| S1 | safety | Everything hsops knows about the user and their servers lives in `~/.config/hsops/`, outside the plugin: | shared/conventions.md:7 | shared/conventions.md, Data folder |  |
| S2 | safety | When the user asks what's next, what's left or what's open, start from `backlog.md`. List every `open` and `failed` item from the review it names, grouped by the priorities in `profile.md`, then each unfinished plan with its next step. Recommend one item to start with. Don't change anything until the user picks; carrying out review items is the `fix` skill's job. Answer from these files, never from past conversations. | shared/conventions.md:21 | shared/conventions.md, Data folder |  |
| S3 | safety | Picking the server: one folder → use it. Several → the one the conversation names, else ask. None → run `setup`. | shared/conventions.md:23 | shared/conventions.md, Data folder |  |
| S4 | safety | the server's `profile.md` and `lessons.md` | shared/conventions.md:31 | shared/conventions.md, Load context (top of the profile always; lessons and the rest on a trigger) |  |
| S5 | safety | the last ~20 lines of the server's `changelog.md` | shared/conventions.md:32 | shared/conventions.md, Load context (on a trigger) |  |
| S6 | safety | Match the depth of explanation to the experience level in `user.md`. When the profile disagrees with what you observe, trust the observation and correct the profile. | shared/conventions.md:35 | shared/conventions.md, Load context |  |
| S7 | safety | Anything the user must review (diffs, compose files, reports, lists of changes) goes in the message itself, as a brief, before the question. The approval question that follows is short and holds only the choices. Long content never goes inside an interactive question or its preview, because it gets cut off there. | shared/conventions.md:67 | shared/working-with-user.md, Asking for approval |  |
| S8 | safety | How much Claude may change on the server without asking. `user.md` sets the default (`normal` if unset), and a server's `profile.md` can override it with `change-level:`. | shared/conventions.md:89 | shared/conventions.md, Change level |  |
| S9 | safety | **read-only:** run only commands that read state. Anything that would change the server goes into a "would do" list, with the exact commands, for the user to run. | shared/conventions.md:91 | shared/conventions.md, Change level |  |
| S10 | safety | **ask first:** ask before every change, small ones included. | shared/conventions.md:92 | shared/conventions.md, Change level |  |
| S11 | safety | **normal:** make routine changes; disruptive ones follow fixed rule 2. | shared/conventions.md:93 | shared/conventions.md, Change level |  |
| S12 | safety | Fixed rule 2 applies at every level. | shared/conventions.md:95 | shared/conventions.md, Change level |  |
| S13 | safety | Every choice above is flexible. These rules are not. A user may override one knowingly for a specific case; record the override in the server's `lessons.md` so later sessions don't re-argue it. | shared/conventions.md:111 | shared/conventions.md, Fixed rules |  |
| S14 | safety | When a task changed the server, not only the data folder, finish by running the `review-changes` skill, once per task. The session that made a change shouldn't be the only one to judge it. | shared/conventions.md:125 | shared/conventions.md, Closing a task |  |
| S15 | safety | A timed grant that lets root commands run with `sudo -n`, so a task doesn't stall on a password. The user turns it on in their own terminal; their password never passes through Claude. | shared/sudo-grant.md:3 |  |  |
| S16 | safety | Run the exact commands in their own terminal and paste the output back. | shared/sudo-grant.md:16 |  |  |
| S17 | safety | Turn on passwordless sudo, then tell Claude to carry on. | shared/sudo-grant.md:17 |  |  |
| S18 | safety | If they pick the grant, ask how long: 15 minutes, 1 hour or 1 day. Recommend 1 hour. There is no permanent grant. Before printing the command, say plainly: for that long, **any** process running as their user on the server can run any command as root without a password, reboots included. | shared/sudo-grant.md:23 |  |  |
| S19 | safety | With `access: local`, the user runs the part inside the outer single quotes on the server itself. | shared/sudo-grant.md:35 |  |  |
| S20 | safety | `NOTAFTER` makes sudo itself stop honoring the rule at the deadline, even across reboots. The expired file does nothing, and the next grant replaces it. | shared/sudo-grant.md:42 |  |  |
| S21 | safety | The grant changes nothing else. The change level and the fixed rules still apply, and the guard hook still checks every disruptive command Claude runs. | shared/sudo-grant.md:51 |  |  |
| S22 | safety | To turn it off early, the user runs: | shared/sudo-grant.md:53 |  |  |
| S23 | safety | ssh -t <alias> 'sudo rm -f /etc/sudoers.d/99-hsops-nopasswd' | shared/sudo-grant.md:56 |  |  |
| S24 | safety | The offer itself never mentions this. When the user asks to stop the offer, add `- Passwordless sudo offer: off` to `user.md`. When they ask to bring it back, remove that line. The user can also edit the file by hand. With the offer off, a user who asks for the grant still gets the command. | shared/sudo-grant.md:63 |  |  |
| S25 | safety | They do different jobs, because **skills streamline; checks make things safe.** A new skill doesn't make a risk smaller; it makes a bumpy process smooth. Safety lives in the fixed rules, the hooks, the review dimensions and `fix`'s verify step. | shared/learning-formats.md:32 |  |  |
| S26 | safety | **Patterns, skill edits and new skills** are eligible on recurrence and cost alone: 2 or more occurrences, ordered by cost × occurrences. A skill edit changes behaviour for every user, so one session is never enough. `Severe` never makes one eligible. | shared/learning-formats.md:34 |  |  |
| S27 | safety | **Safety edits** are eligible after one severe occurrence. `Severe` makes only a safety edit eligible. A safety edit is a skill edit that prevents the problem: | shared/learning-formats.md:35 |  |  |
| S28 | safety | a check in a review dimension | shared/learning-formats.md:36 |  |  |
| S29 | safety | a step in the skill that ran into it | shared/learning-formats.md:37 |  |  |
| S30 | safety | a `tests/guard-cases.txt` line for a command that should have been stopped | shared/learning-formats.md:38 |  |  |
| S31 | safety | rarely, a proposed fixed rule. | shared/learning-formats.md:39 |  |  |
| S32 | safety | Patterns hold general knowledge only. Machine-specific facts stay in `lessons.md`, which links to the pattern in one line. | shared/learning-formats.md:56 |  |  |
| S33 | safety | change-level: <optional; read-only \| ask first \| normal; overrides user.md for this server> | shared/profile-template.md:4 |  |  |
| S34 | safety | guard: <optional; off turns the guard hook off for this server> | shared/profile-template.md:5 |  |  |
| S35 | safety | app \| stack path \| port \| reached via \| data to back up \| backed up? | shared/profile-template.md:36 |  |  |
| S36 | safety | <tool; what goes where; schedule; date of the last test restore> | shared/profile-template.md:43 |  |  |
| S37 | safety | Change level: <read-only \| ask first \| normal> | shared/user-template.md:5 |  |  |
| S38 | safety | **Read-only.** Every command you run only reads state. When a finding can only be confirmed by changing something, report the command the user can run to confirm it. | agents/reviewer.md:12 |  |  |
| S39 | safety | **Evidence for everything.** Each finding cites a command and its key output, or a line in the snapshot. When a check needs sudo and `sudo -n` fails, list the check as skipped rather than guessing. A check you couldn't run is a skip, never a pass or a finding. | agents/reviewer.md:14 |  |  |
| S40 | safety | **The server decides.** The profile, the changelog, the last review and any plan are claims about the past. Confirm each one you rely on against the server's current state. | agents/reviewer.md:15 |  |  |
| S41 | safety | **fix-now:** a present risk to data or access, such as irreplaceable data without a working backup, something public without TLS and authentication, a failing disk, or a data mount that can silently go missing. | agents/reviewer.md:20 |  |  |
| S42 | safety | Rate by what the evidence shows, not by how the setup came to be: a deliberate choice keeps its severity, with the reason in Notes. A fixed-rule override recorded in `lessons.md` is reported only when its evidence has changed. | agents/reviewer.md:24 |  |  |
| S43 | safety | Started by the fix skill for a high-risk item, with one review finding and the skill named in it. Read that skill's SKILL.md, then work out the fix against the server's current state, read-only, and return the plan in the shape the fix skill gives in your prompt. Every step is an exact command. Mark each disruptive one (fixed rule 2), and give a rollback and a success check that a command can confirm. | agents/reviewer.md:49 |  |  |
| S44 | safety | Started by the fix skill. Before a batch, you get one dimension file: run the checks it lists, read-only. After a high-risk fix, you get every dimension file the fix touched and the baseline: rerun only the baseline's passing checks for those dimensions, in as few SSH calls as possible. Return one block per dimension: | agents/reviewer.md:53 |  |  |
| S45 | safety | Started by the review-changes skill. Your prompt gives you the changes (the task's `changelog.md` lines, and the plans or commands run), the paths of `conventions.md`, the profile and the dimension files, the `access:` value, and the baseline if there is one. Review those changes only, read-only, in as few SSH calls as possible: | agents/reviewer.md:67 |  |  |
| S46 | safety | **In place:** each change exists and does what it was for, seen on the server itself. A changelog line or a success check the session reports is the claim you're checking, not evidence. | agents/reviewer.md:69 |  |  |
| S47 | safety | **Health:** the services it touched are running, with no new errors in their logs since the change. | agents/reviewer.md:70 |  |  |
| S48 | safety | **Side effects:** anything the change opened or broke: ports, permissions, mounts, secrets, and whether it survives a reboot. | agents/reviewer.md:71 |  |  |
| S49 | safety | **Fixed rules:** config backups exist, secrets are in the right place, and the changelog and profile match what was done. | agents/reviewer.md:72 |  |  |
| S50 | safety | **Baseline:** when there is one, read the file of each dimension the changes touch, and check only the items those changes could affect. A baseline pass that now fails is a regression. | agents/reviewer.md:73 |  |  |
| S51 | safety | **Check for conflicts.** Look in the profile's Services table for an app that already does the same job and for port clashes. | skills/add-service/SKILL.md:12 | skills/add-service/SKILL.md, Deploy step 2 |  |
| S52 | safety | **Fetch the upstream compose file.** The app's official docs or release page is the source of truth, because images and environment variables drift; use it instead of writing a compose file from memory. | skills/add-service/SKILL.md:14 | skills/add-service/SKILL.md, Deploy step 3 |  |
| S53 | safety | **Secrets:** put them in `.env` with mode 600, and generate passwords with `openssl rand -base64 24`. | skills/add-service/SKILL.md:18 | skills/add-service/SKILL.md, Deploy step 4 (generated, never the example defaults; mode 600) | The `openssl rand` command is dropped: the step still says to generate, and a model knows how |
| S54 | safety | **Restarts and versions:** set `restart: unless-stopped`, and pin the image to a version tag when the app's file asks for it. | skills/add-service/SKILL.md:19 | skills/add-service/SKILL.md, Deploy step 4 |  |
| S55 | safety | **Ownership:** set PUID/PGID, or `user:`, to match the owner of the data directories. | skills/add-service/SKILL.md:23 | skills/add-service/SKILL.md, Deploy step 4 |  |
| S56 | safety | **Port:** confirm the host port is free with `ss -tlnp`. | skills/add-service/SKILL.md:24 | skills/add-service/SKILL.md, Deploy step 4 |  |
| S57 | safety | **Get approval.** Show the user the compose file, the `.env` with secrets masked, and the target paths. On their go-ahead, write the files and run `docker compose up -d`. | skills/add-service/SKILL.md:25 | skills/add-service/SKILL.md, Deploy step 5 |  |
| S58 | safety | `docker compose ps` shows the containers running, or healthy if they have a health check. | skills/add-service/SKILL.md:27 | skills/add-service/SKILL.md, Deploy step 6 |  |
| S59 | safety | The logs show no errors 30 seconds after start. | skills/add-service/SKILL.md:28 | skills/add-service/SKILL.md, Deploy step 6 |  |
| S60 | safety | `curl -sI http://localhost:<port>` gets a response. | skills/add-service/SKILL.md:29 | skills/add-service/SKILL.md, Deploy step 6 |  |
| S61 | safety | The user opens the app from their own device. | skills/add-service/SKILL.md:30 | skills/add-service/SKILL.md, Deploy step 6 |  |
| S62 | safety | Tell the user about first-run steps that are theirs, such as creating the admin account. | skills/add-service/SKILL.md:32 | skills/add-service/SKILL.md, Deploy step 6 |  |
| S63 | safety | **Decide how it's reached.** Ask whether they need the LAN, the tailnet or the public internet, with your recommendation. Access over the LAN or the tailnet (`tailscale serve`) is fine as it is. Public access follows fixed rule 4. | skills/add-service/SKILL.md:33 | skills/add-service/SKILL.md, Deploy step 7 |  |
| S64 | safety | **Record it.** Add a row to the profile's Services table, including the data that needs backing up, and add a line to `changelog.md`. If that data is irreplaceable, suggest the `backups` skill. | skills/add-service/SKILL.md:34 | skills/add-service/SKILL.md, Deploy step 8 |  |
| S65 | safety | Read the release notes for every version between the current one and the target, looking for breaking changes and required migrations. | skills/add-service/SKILL.md:40 | skills/add-service/SKILL.md, Update step 1 |  |
| S66 | safety | Back up the app's database and config. | skills/add-service/SKILL.md:41 | skills/add-service/SKILL.md, Update step 2 |  |
| S67 | safety | Rerun the step 6 checks and add a line to `changelog.md`. | skills/add-service/SKILL.md:43 | skills/add-service/SKILL.md, Update step 4 |  |
| S68 | safety | If something breaks, roll back by restoring the previous tag and the backup. | skills/add-service/SKILL.md:45 | skills/add-service/SKILL.md, Update, last line |  |
| S69 | safety | **Version:** pin `IMMICH_VERSION` to a release. Immich ships breaking changes often and announces them in the release notes, so read every note between the current and target version before upgrading. | skills/add-service/references/apps/immich.md:6 | skills/add-service/references/apps/immich.md, Deploy |  |
| S70 | safety | **Storage:** put `DB_DATA_LOCATION` (Postgres) on a local SSD, never on a network share. Put `UPLOAD_LOCATION` on the photo disk. | skills/add-service/references/apps/immich.md:7 | skills/add-service/references/apps/immich.md, Deploy |  |
| S71 | safety | Backups cover both `UPLOAD_LOCATION` and the database dumps Immich writes under `UPLOAD_LOCATION/backups`. Photos without the database lose albums, people and metadata. | skills/add-service/references/apps/immich.md:15 | skills/add-service/references/apps/immich.md, Review checks |  |
| S72 | safety | **Media:** mount the media paths read-only (`:ro`). Jellyfin needs write access only to its own `config` and `cache` volumes. | skills/add-service/references/apps/jellyfin.md:6 | skills/add-service/references/apps/jellyfin.md, Deploy |  |
| S73 | safety | The media mounts are `:ro`. | skills/add-service/references/apps/jellyfin.md:15 | skills/add-service/references/apps/jellyfin.md, Review checks |  |
| S74 | safety | Passwords \| **Vaultwarden** \| They want a self-hosted Bitwarden server. Keep it on the tailnet and back it up. | skills/add-service/references/catalog.md:16 | skills/add-service/SKILL.md, Deploy step 7 |  |
| S75 | safety | Network ad blocking / DNS \| **AdGuard Home**, **Pi-hole** \| They want LAN-wide ad blocking. If it goes down, DNS for the whole LAN goes down with it, so set a fallback DNS on the router. | skills/add-service/references/catalog.md:19 | skills/add-service/SKILL.md, Deploy step 7 |  |
| S76 | safety | Read `../../shared/conventions.md` (relative to this skill's directory) first and load the server's context. Restoring follows steps 1 and 8. Setting up follows all of them. | skills/backups/SKILL.md:8 | skills/backups/SKILL.md, opening lines |  |
| S77 | safety | **Inventory.** List what needs backing up: | skills/backups/SKILL.md:10 | skills/backups/SKILL.md, step 1 |  |
| S78 | safety | the "data to back up" column of the Services table | skills/backups/SKILL.md:11 | skills/backups/SKILL.md, step 1 |  |
| S79 | safety | the stack folders: compose files and `.env` files. `.env` files hold secrets, so the backup must be encrypted. | skills/backups/SKILL.md:12 | skills/backups/SKILL.md, step 1 |  |
| S80 | safety | anything else the user names. | skills/backups/SKILL.md:13 | skills/backups/SKILL.md, step 1 |  |
| S81 | safety | Mark each item irreplaceable or replaceable. Replaceable media is the user's call. | skills/backups/SKILL.md:15 | skills/backups/SKILL.md, step 1 |  |
| S82 | safety | **Targets.** One local copy (another disk or machine) and one off-site copy. Off-site copies must be encrypted. The encryption key or password must also be stored *outside* the server, for example in a password manager: losing it makes every backup unreadable. Say this explicitly. | skills/backups/SKILL.md:32 | skills/backups/SKILL.md, step 3 |  |
| S83 | safety | **Consistency.** Never copy a live database's data folder. Dump it first (`pg_dump` or `mysqldump` inside its container, or the app's own dumps), or stop the app briefly, and back up the dump. | skills/backups/SKILL.md:33 | skills/backups/SKILL.md, step 4 (reworded: the database's or app's own dump tool) |  |
| S84 | safety | **Schedule.** Use a systemd timer, or the tool's own scheduler, with the retention the user chose. | skills/backups/SKILL.md:34 | skills/backups/SKILL.md, step 5 ("Schedule it with the chosen retention") | The choice between a systemd timer and the tool's own scheduler is cut: a strong model picks one unprompted. |
| S85 | safety | **Heartbeat.** Each successful run pings a push monitor, so the user is alerted when a backup *doesn't* happen (see `monitoring`). | skills/backups/SKILL.md:35 | skills/backups/SKILL.md, step 5 |  |
| S86 | safety | **Test restore.** Restore some files and a database dump into a scratch folder: | skills/backups/SKILL.md:36 | skills/backups/SKILL.md, step 6 |  |
| S87 | safety | Compare the restored files' checksums with the originals. | skills/backups/SKILL.md:37 | skills/backups/SKILL.md, step 6 |  |
| S88 | safety | Load the database dump into a throwaway container and query it. | skills/backups/SKILL.md:38 | skills/backups/SKILL.md, step 6 |  |
| S89 | safety | **Record.** Fill in the profile's Backups section (tool, what goes where, schedule, test restore date) and its "backed up?" column, and add a line to `changelog.md`. | skills/backups/SKILL.md:39 | skills/backups/SKILL.md, step 7 |  |
| S90 | safety | A notification channel the user actually sees. None of the checks below reach the user without one. | skills/monitoring/SKILL.md:11 | skills/monitoring/SKILL.md, step 1.1 |  |
| S91 | safety | A disk space alert. | skills/monitoring/SKILL.md:13 | skills/monitoring/SKILL.md, step 1.3 |  |
| S92 | safety | Drive health (SMART) on every physical disk. | skills/monitoring/SKILL.md:14 | skills/monitoring/SKILL.md, step 1.4 |  |
| S93 | safety | Backup freshness: a heartbeat that alerts when a backup *doesn't* report in. | skills/monitoring/SKILL.md:15 | skills/monitoring/SKILL.md, step 1.5 |  |
| S94 | safety | A monitor running on the server can't report the server being down. Offer an outside check: a second device, an external uptime ping, or a heartbeat that alerts when it stops arriving. | skills/monitoring/SKILL.md:26 | skills/monitoring/SKILL.md, step 2 |  |
| S95 | safety | **Test every alert path.** Send a test notification, stop a container and watch its alert arrive, fire SMART's test alert (smartd `-M test`), and withhold a heartbeat. | skills/monitoring/SKILL.md:28 | skills/monitoring/SKILL.md, step 4 |  |
| S96 | safety | **Record** in the profile's Monitoring section what is checked, by which tool, and where alerts go. Add a line to `changelog.md`. | skills/monitoring/SKILL.md:29 | skills/monitoring/SKILL.md, step 5 |  |
| S97 | safety | Read `../../shared/conventions.md` (relative to this skill's directory) first and load the server's context. Check the recent `changelog.md` entries first, because most breakage follows a change. | skills/diagnose/SKILL.md:8 | skills/diagnose/SKILL.md, opening line and "Reproduce the symptom first" |  |
| S98 | safety | **Form a hypothesis.** It must explain *all* the evidence. Confirm it with a read-only check before changing anything. | skills/diagnose/SKILL.md:19 | skills/diagnose/SKILL.md, "The cause must explain all the evidence" |  |
| S99 | safety | **Fix the cause.** Make the smallest change that addresses the cause rather than the symptom, following the fixed rules. Restarting a crash-looping container is not a fix. | skills/diagnose/SKILL.md:20 | skills/diagnose/SKILL.md, "Fix the cause, not the symptom" |  |
| S100 | safety | **Verify.** Rerun the step 1 reproduction; it must now pass. | skills/diagnose/SKILL.md:21 | skills/diagnose/SKILL.md, Done when ("the reproduction now passes") |  |
| S101 | safety | Work phase by phase; each ends on its **done when**. On an existing server, run each phase as a survey: record what's already there and adopt it, and change only what the user asks for. | skills/setup/SKILL.md:10 |  |  |
| S102 | safety | If `~/.config/hsops/user.md` is missing, settle in one Discovery round (conventions) the user's experience level, how much explanation they want and how much Claude may change without asking (the change level), then create it from `../../shared/user-template.md`. On first creation of `~/.config/hsops/`, offer `git init` (and a private remote) for it. | skills/setup/SKILL.md:16 | skills/setup/SKILL.md, Phase 0 |  |
| S103 | safety | **LAN IP:** whether it changes. Recommend a DHCP reservation on the router (the user's step). | skills/setup/SKILL.md:43 |  |  |
| S104 | safety | Confirm `ssh <alias> true` succeeds without a password. | skills/setup/SKILL.md:55 |  |  |
| S105 | safety | Offer hardening (`PasswordAuthentication no`, `PermitRootLogin no`) in a drop-in under `/etc/ssh/sshd_config.d/`. Validate with `sudo sshd -t` and follow fixed rule 3. | skills/setup/SKILL.md:56 |  |  |
| S106 | safety | Install Docker Engine and the Compose plugin from the source the distro table names. Adding the admin user to the `docker` group makes that user root-equivalent; say so, and let the user choose. With an NVIDIA GPU, also install nvidia-container-toolkit and confirm `nvidia-smi` runs in a container. | skills/setup/SKILL.md:75 | skills/setup/SKILL.md, Phase 4 (names the source directly) |  |
| S107 | safety | Deploy each app with the `add-service` skill, one at a time, verifying each before starting the next. | skills/setup/SKILL.md:93 |  |  |
| S108 | safety | Finish with a summary of what's running and how to reach it. If any app holds irreplaceable data, recommend `backups` next; otherwise recommend `monitoring`. | skills/setup/SKILL.md:97 |  |  |
| S109 | safety | **Lid:** create a drop-in `/etc/systemd/logind.conf.d/lid.conf` setting `HandleLidSwitch=ignore`, `HandleLidSwitchExternalPower=ignore` and `HandleLidSwitchDocked=ignore`, then restart `systemd-logind`. This may end the console session, so it counts as disruptive. | skills/setup/references/hardware.md:7 |  |  |
| S110 | safety | A battery charging around the clock wears out and can swell. If `/sys/class/power_supply/BAT*/charge_control_end_threshold` exists, set a limit (60–80%) and make it persist with a systemd unit or TLP. | skills/setup/references/hardware.md:10 |  |  |
| S111 | safety | If there's no threshold, discuss the alternatives: removing the battery if that's possible, or keeping an eye on it for swelling. | skills/setup/references/hardware.md:11 |  |  |
| S112 | safety | **Storage:** usually one NVMe slot and maybe one 2.5" bay, so bulk storage often goes in USB enclosures. Use enclosures with UAS, mount the disks by UUID with `nofail`, and expect the occasional disconnect. Point this out when choosing a storage layout: ZFS over USB is fragile. | skills/setup/references/hardware.md:21 |  |  |
| S113 | safety | **Boot drive:** boot from an SSD (USB, or an NVMe HAT on a Pi 5) rather than the SD card. Database writes wear SD cards out. | skills/setup/references/hardware.md:34 |  |  |
| S114 | safety | Download the image from the distro's official site and check it against the published checksum: `sha256sum -c` with the distro's `SHA256SUMS`, plus the signature where one is published. | skills/setup/references/install-os.md:21 |  |  |
| S115 | safety | **Claude writes it**, following fixed rule 5: | skills/setup/references/install-os.md:30 |  |  |
| S116 | safety | Run `lsblk -dno NAME,SIZE,MODEL,TRAN` with the stick unplugged, then again after the user plugs it in. The stick is the device that appeared. | skills/setup/references/install-os.md:31 |  |  |
| S117 | safety | Show the user the whole-disk device (`/dev/sdX`, not a partition), its model and its size. Wait for an explicit yes. | skills/setup/references/install-os.md:32 |  |  |
| S118 | safety | Unmount any of its partitions that are mounted. | skills/setup/references/install-os.md:33 |  |  |
| S119 | safety | Write the image: `sudo dd if=<iso> of=/dev/sdX bs=4M status=progress conv=fsync`. | skills/setup/references/install-os.md:34 |  |  |
| S120 | safety | Verify the copy: `sudo cmp -n "$(stat -c%s <iso>)" <iso> /dev/sdX`. | skills/setup/references/install-os.md:35 |  |  |
| S121 | safety | **Users:** create an admin user with sudo. On Debian, leaving the root password empty gives the first user sudo. | skills/setup/references/install-os.md:46 |  |  |
| S122 | safety | **Target disk:** install to the SSD. Confirm the target disk by its size and model, because the installer will erase it. Leave data disks untouched. | skills/setup/references/install-os.md:47 |  |  |
| S123 | safety | **Software:** no desktop environment. Make sure the SSH server is installed: | skills/setup/references/install-os.md:48 |  |  |
| S124 | safety | Debian: in the software selection, tick "SSH server" and "standard system utilities" only. | skills/setup/references/install-os.md:49 |  |  |
| S125 | safety | Ubuntu Server: tick "Install OpenSSH server". It can also import the user's SSH key from GitHub. | skills/setup/references/install-os.md:50 |  |  |
| S126 | safety | Fedora Server: sshd is enabled by default. | skills/setup/references/install-os.md:51 |  |  |
| S127 | safety | Arch: install `openssh` and enable `sshd`. | skills/setup/references/install-os.md:52 |  |  |
| S128 | safety | The user logs in at the console and runs `hostname -I`, then reports the IP. From the workstation, Claude connects with `ssh <user>@<ip>`, using the password this once. | skills/setup/references/install-os.md:57 |  |  |
| S129 | safety | Always say it plainly: **RAID protects against a dead disk, not against deleted, corrupted or encrypted files.** Irreplaceable data also needs the `backups` skill. | skills/setup/references/storage.md:22 |  |  |
| S130 | safety | Add each data disk to fstab by `UUID=`, with `nofail,x-systemd.device-timeout=10s` so a missing disk doesn't stop the boot. | skills/setup/references/storage.md:26 |  |  |
| S131 | safety | **Apps must never write into an unmounted mountpoint.** If the disk didn't mount, Docker happily writes to the empty folder on the OS disk instead. Guard against it with `sudo chattr +i <mountpoint>` while the disk is unmounted, or by adding `RequiresMountsFor=<path>` to `docker.service` in a drop-in. | skills/setup/references/storage.md:27 |  |  |
| S132 | safety | Set ownership to match the user IDs the app containers run as. | skills/setup/references/storage.md:28 |  |  |
| S133 | safety | Record a SMART baseline for each disk with `smartctl -a`. | skills/setup/references/storage.md:29 |  |  |
| S134 | safety | Identify the disk the way fixed rule 5 requires: `lsblk` before and after it's connected, with its serial recorded. | skills/setup/references/storage.md:33 |  |  |
| S135 | safety | Check its health with `smartctl -H` and `-a`. For a used disk, read the reallocated and pending sector counts. | skills/setup/references/storage.md:34 |  |  |
| S136 | safety | Look for existing data with `lsblk -f` and `blkid`. Formatting destroys it, so get a go-ahead that names the device, its model and its serial. | skills/setup/references/storage.md:35 |  |  |
| S137 | safety | Format it or add it to the pool, following the layout already chosen. | skills/setup/references/storage.md:36 |  |  |
| S138 | safety | Add it to fstab as described above, then run `sudo mount -a` and check with `findmnt`. | skills/setup/references/storage.md:37 |  |  |
| S139 | safety | Update the profile's Disks section and add a line to `changelog.md`. | skills/setup/references/storage.md:38 |  |  |
| S140 | safety | List the chosen items from the review file, with their status. Items marked `open` or `failed` can be picked; ask before redoing one marked `done` or `declined`. Confirm the list with the user. | skills/fix/SKILL.md:12 |  |  |
| S141 | safety | Look up the change level (conventions). At **read-only**, do steps 1 and 2 only, then hand over the plans as commands for the user to run. | skills/fix/SKILL.md:14 |  |  |
| S142 | safety | <exact command>   disruptive: yes/no | skills/fix/SKILL.md:26 |  |  |
| S143 | safety | Rollback: <exact commands> | skills/fix/SKILL.md:27 |  |  |
| S144 | safety | Success check: <command → expected output> | skills/fix/SKILL.md:28 |  |  |
| S145 | safety | When two plans touch the same file, service or disk, order them and say so. | skills/fix/SKILL.md:33 |  |  |
| S146 | safety | Present all plans as a brief in the message, opening with the approval summary (reporting), then ask a short question: approve all, approve some, or change one. The approval covers each plan exactly as written. At **ask first**, also confirm before each step that changes something. | skills/fix/SKILL.md:39 |  |  |
| S147 | safety | When the guard hook stops an approved disruptive step, quote the user's approval of that plan in your reply, then retry. The hook asks for facts, and the quote is the fact it needs. | skills/fix/SKILL.md:41 |  |  |
| S148 | safety | Record the state before anything changes, so that later checks can tell a regression from something that was already broken. It runs after approval, so no checks go to plans the user turns down. Save it to the scratchpad as `baseline-<server>.md`: | skills/fix/SKILL.md:49 |  |  |
| S149 | safety | **Health:** running containers and their status, `systemctl --failed`, the data mounts the profile lists, SSH reachable, and `tailscale status` when the profile uses Tailscale. | skills/fix/SKILL.md:51 |  |  |
| S150 | safety | Carry out each approved plan yourself, in this session and in order, following its skill and the fixed rules (backups of config files, a changelog line, profile updates). Never hand a fix to a subagent: only you can stop and ask the user when a step surprises you, and the guard hook's prompts stay in the conversation. | skills/fix/SKILL.md:58 |  |  |
| S151 | safety | **Where you are:** the review file's statuses are the record of the batch. After the conversation is compacted, or whenever you're unsure, re-read them and the baseline file instead of trusting memory. | skills/fix/SKILL.md:60 |  |  |
| S152 | safety | **Deviations:** read-only or easily reversed adjustments (a missing `mkdir`, a different package name) are fine; note them for the result. A new disruptive step, or any change to the rollback, stops the run: report it and re-plan that item. | skills/fix/SKILL.md:61 |  |  |
| S153 | safety | the plan's success check passes | skills/fix/SKILL.md:65 |  |  |
| S154 | safety | the finding's evidence command no longer shows the problem | skills/fix/SKILL.md:66 |  |  |
| S155 | safety | the health check matches the baseline | skills/fix/SKILL.md:67 |  |  |
| S156 | safety | The fix **failed** if any check fails, or a step errored or needed a disruptive deviation. New findings unrelated to the fix, and the costs listed under Trade-offs, are not failures: note them for the closing review. | skills/fix/SKILL.md:70 |  |  |
| S157 | safety | **Failed:** stop the whole batch. Show the user the failed check with its evidence, and the plan's rollback. Don't roll back without their go-ahead. Mark the item `failed: <check that failed>`. The remaining items stay `open`, and their plans are re-checked against the changed server before they run. | skills/fix/SKILL.md:75 |  |  |
| S158 | safety | Run the `review-changes` skill, giving it the approved plans and the baseline file; after a failed batch, wait until the user has decided on the rollback. When a problem traces to a fix, use each plan's Touches to name it, and mark that item `failed: <check that failed>`. | skills/fix/SKILL.md:81 |  |  |
| S159 | safety | On a failure, the heading reads `**Fix 2 of 5 failed: <name>**`, the failed check is marked ✗ with its evidence below, and the plan's rollback follows. | skills/fix/references/reporting.md:46 |  |  |
| S160 | safety | Every dimension judges the same moment from this one snapshot, so no command runs once per agent. Collect `references/snapshot.md` in as few SSH calls as possible, and write the result to the scratchpad as `snapshot-<server>.md`. Mask every secret value (`.env` contents, passwords in compose `environment:` sections) before writing. | skills/review/SKILL.md:28 |  |  |
| S161 | safety | **No evidence, no finding:** a finding without an evidence line is dropped and listed under Not checked. | skills/review/SKILL.md:49 |  |  |
| S162 | safety | **Conflicts** (Security wants a port closed, Reliability needs it open; Efficiency wants disks spun down, Performance doesn't): present each one to the user as a choice, with a lean based on their priorities. | skills/review/SKILL.md:51 |  |  |
| S163 | safety | leave out items the user declined, unless the evidence has changed (and say what changed) | skills/review/SKILL.md:53 |  |  |
| S164 | safety | for items marked done, check that the fix is still in place | skills/review/SKILL.md:54 |  |  |
| S165 | safety | items marked failed carry over as open, with the failed check noted. | skills/review/SKILL.md:55 |  |  |
| S166 | safety | When the user picks recommendations, hand them to the `fix` skill. Optimizations follow fixed rule 7. Mark items the user turns down `declined: <reason>`. | skills/review/SKILL.md:80 |  |  |
| S167 | safety | One pass of read-only facts that every dimension reviewer starts from. Collect each section. If a command or tool is missing, record that section as unavailable rather than installing anything. | skills/review/references/snapshot.md:3 |  |  |
| S168 | safety | `sudo -n smartctl --scan`, then `sudo -n smartctl -H -A` for each disk | skills/review/references/snapshot.md:14 |  |  |
| S169 | safety | every compose file in the stacks layout, with `.env` values masked | skills/review/references/snapshot.md:20 |  |  |
| S170 | safety | **Coverage:** every irreplaceable item in the Services table has a local copy and an off-site copy. Name each item that has fewer. | skills/review/references/dimensions/data-safety.md:5 |  |  |
| S171 | safety | **Freshness:** the newest backup of each item, and whether a heartbeat would notice it going stale. | skills/review/references/dimensions/data-safety.md:6 |  |  |
| S172 | safety | **Restore:** the date of the last test restore, from the profile. A backup that has never been restored from is unproven. | skills/review/references/dimensions/data-safety.md:7 |  |  |
| S173 | safety | **Consistency:** databases are backed up as dumps, not as live data folders. | skills/review/references/dimensions/data-safety.md:8 |  |  |
| S174 | safety | **Encryption and keys:** off-site copies are encrypted, and the key exists outside the server. | skills/review/references/dimensions/data-safety.md:9 |  |  |
| S175 | safety | SMART: reallocated, pending and uncorrectable sector counts, compared with the baseline | skills/review/references/dimensions/data-safety.md:11 |  |  |
| S176 | safety | pool health | skills/review/references/dimensions/data-safety.md:12 |  |  |
| S177 | safety | when the last scrub ran (ZFS, Btrfs) or the last sync and scrub (SnapRAID). | skills/review/references/dimensions/data-safety.md:13 |  |  |
| S178 | safety | **Single copies:** irreplaceable data on one disk with no redundancy and no backup is a **Fix now** finding. | skills/review/references/dimensions/data-safety.md:14 |  |  |
| S179 | safety | **Mount safety:** there's a guard against apps writing into an unmounted mountpoint (see `setup/references/storage.md`). | skills/review/references/dimensions/data-safety.md:15 |  |  |
| S180 | safety | Map every listening port (`ss -tlnpu`) to a service and to how far it reaches: localhost, LAN, tailnet or public. | skills/review/references/dimensions/security.md:6 |  |  |
| S181 | safety | From the workstation, test what's reachable from the LAN. | skills/review/references/dimensions/security.md:7 |  |  |
| S182 | safety | Anything public without TLS and authentication is **Fix now** (fixed rule 4). | skills/review/references/dimensions/security.md:8 |  |  |
| S183 | safety | Router port forwards are the user's to report; ask. | skills/review/references/dimensions/security.md:9 |  |  |
| S184 | safety | **SSH:** key-only login, no root login, and whether fail2ban or a similar tool is worth having given the exposure. | skills/review/references/dimensions/security.md:10 |  |  |
| S185 | safety | **Firewall:** whether one is active and whether it matches the exposure the user intends. Docker's published ports bypass ufw; check for that. | skills/review/references/dimensions/security.md:11 |  |  |
| S186 | safety | **Updates:** pending security updates, whether automatic security updates are on, and how old the kernel is relative to the running one. | skills/review/references/dimensions/security.md:12 |  |  |
| S187 | safety | `privileged: true`, mounts of `/var/run/docker.sock`, `network_mode: host` and extra capabilities. Each needs a reason. | skills/review/references/dimensions/security.md:14 |  |  |
| S188 | safety | Images with no upstream release in a long time. | skills/review/references/dimensions/security.md:15 |  |  |
| S189 | safety | **Secrets:** `.env` files are mode 600, and there are no secrets in compose files committed to git. | skills/review/references/dimensions/security.md:16 |  |  |
| S190 | safety | **Accounts:** members of the docker and sudo groups, and SSH keys in `authorized_keys` that nobody recognises. | skills/review/references/dimensions/security.md:17 |  |  |
| S191 | safety | data mounts have `nofail` and a guard against writing into an unmounted mountpoint | skills/review/references/dimensions/reliability.md:8 |  |  |
| S192 | safety | Docker waits for its mounts | skills/review/references/dimensions/reliability.md:9 |  |  |
| S193 | safety | if the server's own DNS (AdGuard or Pi-hole) dies, does the LAN have a fallback? | skills/review/references/dimensions/reliability.md:12 |  |  |
| S194 | safety | a fallback when the server's own DNS is down. | skills/review/references/dimensions/networking.md:9 |  |  |
| S195 | safety | **Docker networks:** stacks reach their databases over internal networks; databases aren't published on host ports without need. | skills/review/references/dimensions/networking.md:15 |  |  |
| S196 | safety | the whole server down (a monitor on the server itself can't report this) | skills/review/references/dimensions/observability.md:8 |  |  |
| S197 | safety | a SMART warning | skills/review/references/dimensions/observability.md:10 |  |  |
| S198 | safety | a degraded pool, or a failed scrub | skills/review/references/dimensions/observability.md:11 |  |  |
| S199 | safety | a backup that hasn't run | skills/review/references/dimensions/observability.md:12 |  |  |
| S200 | safety | alerts reach a channel the user reads | skills/review/references/dimensions/observability.md:18 |  |  |
| S201 | safety | **Compose hygiene:** one folder per stack, secrets in `.env`, hard-coded values that should be variables, stacks that are no longer used. | skills/review/references/dimensions/maintainability.md:6 |  |  |
| S202 | safety | **Config history:** whether the stack folders are in git (with `.env` ignored). | skills/review/references/dimensions/maintainability.md:7 |  |  |
| S203 | safety | **Rebuild test:** if the OS disk died today, could the server be rebuilt from the backups plus the profile? Name what's missing. | skills/review/references/dimensions/maintainability.md:9 |  |  |
| S204 | safety | Collect `../review/references/snapshot.md` in one SSH call, without the compose file contents and without "Over time". Mask every secret value. Keep it in this session rather than writing a file. | skills/quick-review/SKILL.md:12 |  |  |
| S205 | safety | SMART health, and reallocated, pending and uncorrectable counts | skills/quick-review/SKILL.md:21 |  |  |
| S206 | safety | **Backups:** the age of the newest backup of each item in the profile, using the backup tool the profile names. Stale or missing is **Fix now**. | skills/quick-review/SKILL.md:25 |  |  |
| S207 | safety | listening ports compared with the profile; anything public without TLS and authentication is **Fix now** (fixed rule 4) | skills/quick-review/SKILL.md:31 |  |  |
| S208 | safety | SSH allows passwords or root login | skills/quick-review/SKILL.md:32 |  |  |
| S209 | safety | the firewall is off | skills/quick-review/SKILL.md:33 |  |  |
| S210 | safety | `.env` files not at mode 600: `find <stacks path> -name '.env*' ! -perm 600`. | skills/quick-review/SKILL.md:35 |  |  |
| S211 | safety | Append the report to the newest file in `reviews/` under a dated `## Quick review` heading, because `fix` and the next review read only that file. New findings continue its numbering and are marked `open`. Regressed items become `failed: <check that failed>`. Leave every other status alone. With no review file yet, start `reviews/YYYY-MM-DD.md` and point the review line in `backlog.md` at it (conventions). | skills/quick-review/SKILL.md:55 |  |  |
| S212 | safety | One reviewer looks only at what a task changed, from a clean context, so the session that made a change isn't the only one to judge it. Read `../../shared/conventions.md` (relative to this skill's directory) first and load the server's context. | skills/review-changes/SKILL.md:8 |  |  |
| S213 | safety | **With subagents (Claude Code):** start one `hsops:reviewer` agent in **changes** mode. Give it the changes, the server's `access:` value, the baseline if there is one, and the absolute paths of `shared/conventions.md`, the profile and `../review/references/dimensions/`. | skills/review-changes/SKILL.md:18 |  |  |
| S214 | safety | **Without subagents (Codex):** follow the Changes mode in `../../agents/reviewer.md` in this session. | skills/review-changes/SKILL.md:19 |  |  |
| S215 | safety | **Has evidence** (command output or a file seen this session, or the user's words): keep it. | skills/learn/SKILL.md:34 |  |  |
| S216 | safety | **Can be checked with a read-only command:** check it now, then keep it or drop it. | skills/learn/SKILL.md:35 |  |  |
| S217 | safety | **Inferred from the user's behaviour:** turn it into a question for the user. It's written only if they say yes. | skills/learn/SKILL.md:36 |  |  |
| S218 | safety | **Still unconfirmed** ("not verified", "may", "I don't know"): drop it. If it's worth knowing, mention it to the user in one line as an open question; it is not written. | skills/learn/SKILL.md:37 |  |  |
| S219 | safety | General lessons and suite files contain no hostnames, IPs, usernames or secrets. | skills/learn/SKILL.md:58 |  |  |
| S220 | safety | Write only what the user approves. If the data folder or the suite is a git repo, point the user to `git diff` to review the edits before committing. | skills/learn/SKILL.md:70 |  |  |
| S221 | safety | For each general lesson that would help every hsops user, offer to draft an issue or PR against the hsops repository (`repository` in `.claude-plugin/plugin.json`). The draft contains only the lesson and its reason. Create it with `gh` only after the user approves. Skill edits are never drafted here; evolve drafts them once they are ready. | skills/learn/SKILL.md:74 |  |  |
| S222 | safety | Strip hostnames, IPs, serials, usernames and personal paths from anything general; write `<server>` where a name is needed. | skills/learn/references/routing.md:13 |  |  |
| S223 | safety | True only for this server, including rule overrides \| its `lessons.md` | skills/learn/references/routing.md:22 |  |  |
| S224 | safety | Learn never edits a skill, even after one clear event: a skill edit changes behaviour for every user, so it waits in the ledger for a history of occurrences. Skill edits, patterns, moves between files, new skills and pruning are all evolve's. | skills/learn/references/routing.md:30 | skills/learn/references/routing.md, Destinations |  |
| S225 | safety | **Plugin user:** general lessons go to `general/`. Evolve's skill edits become an upstream draft, an issue or PR against the hsops repository (`repository` in `.claude-plugin/plugin.json`), created with `gh` only after the user approves. | skills/learn/references/routing.md:37 |  |  |
| S226 | safety | **Promotions:** the general part goes to `general/<skill>.md` (or the suite file, for a maintainer), with its condition attached. A wholly general lesson is removed from `lessons.md` once it's written to general. Mixed lessons split as the content test says; the machine's part stays in `lessons.md`. | skills/evolve/SKILL.md:48 | skills/evolve/SKILL.md, 4. Draft |  |
| S227 | safety | **Patterns:** in the shape in the formats. Strip hostnames, IPs, serials, model names tied to one machine, usernames and personal paths; write `<server>` where a name is needed. A general lesson the pattern absorbs is removed only when the pattern holds its whole content and its condition; otherwise keep it. A server lesson keeps its machine fact and gets a one-line pointer to the pattern. | skills/evolve/SKILL.md:49 |  |  |
| S228 | safety | **Prunes:** as deletion diffs, each with the line that now covers it (in the profile, a suite file or a pattern) or the evidence that proves it wrong. | skills/evolve/SKILL.md:51 |  |  |
| S229 | safety | Write only what is approved. Then update the ledger: | skills/evolve/SKILL.md:66 |  |  |
| S230 | safety | `user.md` | shared/conventions.md:29 | shared/conventions.md, Load context |  |
| S231 | safety | `general/<this skill>.md`, if it exists | shared/conventions.md:30 | shared/conventions.md, Load context (on a trigger) |  |
| S232 | safety | **`Severe:`** set only when data or access was at risk, with its event: `Severe: a dying disk would have gone unnoticed`. | shared/learning-formats.md:30 |  |  |
| S233 | safety | **Safety edit:** goes where it prevents the problem: a check in a review dimension, a step in the skill that ran into it, a `tests/guard-cases.txt` line, or rarely a proposed fixed rule. Never a new skill. `Severe` never makes a pattern or a skill eligible. | skills/evolve/SKILL.md:33 |  |  |
| S234 | safety | Summarise, opening with the final progress board: what changed, any deviations, what the review found, and what's left. List anything that can't be confirmed yet, such as a scheduled job that hasn't run, with the command that confirms it and when it can run. | skills/fix/SKILL.md:85 |  |  |
| S235 | safety | Setup records **facts**, each with its evidence (see the evidence rule in the conventions). When something looks wrong, record what was observed, such as "/data has no `nofail` in fstab". Don't call it a problem and don't suggest a fix: judging it is the job of `review`. | skills/setup/SKILL.md:12 |  |  |
| S236 | safety | **Recent changes:** each changelog line since the last review is still in place, and the service it touched is healthy. | skills/quick-review/SKILL.md:18 |  |  |
| S237 | safety | **Done items:** each item marked `done` in the last review still passes its evidence command. | skills/quick-review/SKILL.md:19 |  |  |
| S238 | safety | pool health | skills/quick-review/SKILL.md:22 |  |  |
| S239 | safety | every data mount in the profile is mounted. | skills/quick-review/SKILL.md:24 |  |  |
| S240 | safety | node key expiry is disabled for the server (otherwise it drops off the tailnet) | skills/review/references/dimensions/networking.md:12 |  |  |
| S241 | safety | one disk holding everything | skills/review/references/dimensions/reliability.md:13 |  |  |
| S242 | safety | **Power:** whether a UPS is present, and whether a graceful shutdown on low battery is configured (NUT). On a laptop, the battery acts as the UPS. | skills/review/references/dimensions/reliability.md:16 |  |  |
| S243 | safety | a container down | skills/review/references/dimensions/observability.md:7 |  |  |
| S244 | safety | a disk above 85% | skills/review/references/dimensions/observability.md:9 |  |  |
| S245 | safety | a certificate about to expire | skills/review/references/dimensions/observability.md:13 |  |  |
| S246 | safety | the Tailscale node key expiring. | skills/review/references/dimensions/observability.md:14 |  |  |
| S247 | safety | Once discovery is done, present 2–3 options that fit, with their tradeoffs, and recommend the one that fits what the user said, explaining why. The user's choice is final: build around the tool or layout they pick. On an existing server, **adopt** its layout and naming. Offer the suite's layout only on a blank server. | shared/conventions.md:63 | shared/working-with-user.md, Advising |  |
| S248 | safety | An item is ✅ done, and marked `done` in the review file, only once every fix in its Fix column has passed. | skills/fix/references/reporting.md:29 |  |  |
| S249 | safety | tools: Read, Grep, Glob, Bash | agents/reviewer.md:4 |  |  |
| S250 | safety | For Tailscale, run `tailscale up`; opening the login URL is the user's step. | skills/setup/SKILL.md:69 |  |  |
| S251 | safety | **Stay in your dimension.** Cover everything your dimension file lists. When you notice something serious in another dimension, mention it in one line under "Outside my dimension". | agents/reviewer.md:16 |  |  |
| S252 | safety | **Repeat mentions don't count again.** N19 in the review, the fix plan and the summary is 1 occurrence. | shared/learning-formats.md:20 |  |  |
| S253 | safety | **Key.** An occurrence is keyed by its date and its event (the review item, or the command and its output). A key already recorded is not added again, so a second learn run in the same session adds nothing. | shared/learning-formats.md:21 |  |  |
| S254 | safety | **`Cost:`** the time an occurrence took, as measured in the session: `Cost: 9 min (plan agent rediscovered it)`, `Cost: 2 retries`. Pattern, skill and skill-edit candidates record Cost; a safety edit records Severe, plus Cost only when the occurrence took measurable time. | shared/learning-formats.md:29 |  |  |
| S255 | safety | **Layout:** use the profile's Layout section, which may be adopted from the existing server or chosen at setup. | skills/add-service/SKILL.md:17 | skills/add-service/SKILL.md, Deploy step 4 |  |
| S256 | safety | **Source of truth:** the `docker-compose.yml` and `example.env` attached to the latest GitHub release (`https://github.com/immich-app/immich/releases/latest/download/<file>`). Use them as-is apart from the `.env` values. | skills/add-service/references/apps/immich.md:5 | skills/add-service/references/apps/immich.md, Deploy |  |
| S257 | safety | `IMMICH_VERSION` is pinned, not `release`, and is no more than a few releases behind. | skills/add-service/references/apps/immich.md:13 | skills/add-service/references/apps/immich.md, Review checks |  |
| S258 | safety | An up check for every row in the Services table. | skills/monitoring/SKILL.md:12 | skills/monitoring/SKILL.md, step 1.2 |  |
| S259 | safety | **Their data:** irreplaceable (photos, documents) or replaceable (media they could download again). | skills/setup/references/storage.md:7 |  |  |
| S260 | safety | **Passed:** mark the item `done` in the review file and go on to the next one. | skills/fix/SKILL.md:74 |  |  |
| S261 | safety | Templates for what the user sees while `fix` runs. They report the batch; they never repeat plan details. Fill them from the review file's statuses, not from memory. | skills/fix/references/reporting.md:3 |  |  |
| S262 | safety | Answer each check from the snapshot, plus any command named here. A check that needs more goes under "Not checked"; don't dig further. | skills/quick-review/SKILL.md:16 |  |  |
| S263 | safety | any filesystem above 85% of its space or inodes | skills/quick-review/SKILL.md:23 |  |  |
| S264 | safety | `systemctl --failed` | skills/quick-review/SKILL.md:27 |  |  |
| S265 | safety | containers stopped, restarting, unhealthy or OOM-killed | skills/quick-review/SKILL.md:28 |  |  |
| S266 | safety | this boot's journal errors. | skills/quick-review/SKILL.md:29 |  |  |
| S267 | safety | pending security updates | skills/quick-review/SKILL.md:34 |  |  |
| S268 | safety | **Profile drift:** services, ports, disks and mounts that differ from the profile. | skills/quick-review/SKILL.md:37 |  |  |
| S269 | safety | `lsblk -o NAME,SIZE,TYPE,ROTA,FSTYPE,MOUNTPOINTS,MODEL,SERIAL; df -h; df -i; findmnt --fstab` | skills/review/references/snapshot.md:12 |  |  |
| S270 | safety | Pool health where the layout uses one: `zpool status`, `btrfs device stats`, `snapraid status`, `cat /proc/mdstat` | skills/review/references/snapshot.md:15 |  |  |
| S271 | safety | `ss -tlnpu` | skills/review/references/snapshot.md:26 |  |  |
| S272 | safety | the effective sshd settings: `sudo -n sshd -T \| grep -Ei 'passwordauth\|permitroot\|port\|pubkey'` | skills/review/references/snapshot.md:27 |  |  |
| S273 | safety | the firewall state: `ufw status verbose`, `firewall-cmd --list-all` or `nft list ruleset` | skills/review/references/snapshot.md:28 |  |  |
| S274 | safety | pending updates (`apt list --upgradable`, `dnf check-update` or `checkupdates`), and whether automatic security updates are on | skills/review/references/snapshot.md:33 |  |  |
| S275 | safety | remote access with no backup path. | skills/review/references/dimensions/reliability.md:14 |  |  |
| S276 | safety | **Address stability:** the server's LAN IP is static or reserved through DHCP. If unclear, ask. | skills/review/references/dimensions/networking.md:5 |  |  |
| S277 | safety | **Reverse proxy, if any:** certificates are valid and renew automatically, and every route points at a running service. | skills/review/references/dimensions/networking.md:10 |  |  |
| S278 | safety | the profile's Monitoring section matches what is actually running | skills/review/references/dimensions/observability.md:19 |  |  |
| S279 | safety | **Profile drift:** compare the profile with reality, covering services, ports, disks and mounts. List every difference. | skills/review/references/dimensions/maintainability.md:8 |  |  |
| S280 | safety | Learn captures what this one session taught. It never clusters lessons into patterns, moves lessons between files, writes new skills or prunes; those are `/hsops:evolve`'s. | skills/learn/SKILL.md:10 | skills/learn/SKILL.md, introduction |  |
| S281 | safety | Record cost and risk as the learning formats say: pattern, skill and skill-edit candidates record `Cost:`, measured in the session, never estimated; a safety edit records `Severe:`, set only when data or access was at risk, plus `Cost:` when time was measured. A severe candidate becomes a ledger safety edit, never a new-skill candidate. | skills/learn/SKILL.md:28 |  |  |
| S282 | safety | Present the edits as a brief in the message itself (see "Asking for approval" in the conventions), grouped by destination: | skills/learn/SKILL.md:64 | skills/learn/SKILL.md, 4. Approve and write |  |
| S283 | safety | How this user likes things done, as stated or confirmed by them \| `~/.config/hsops/user.md` | skills/learn/references/routing.md:23 |  |  |
| S284 | safety | A ledger entry that already exists gets the new occurrence added to its `Seen:` line, keyed as in `## Occurrences`, rather than a second entry. | skills/learn/references/routing.md:28 |  |  |
| S285 | safety | **Pattern, skill edit or skill:** eligible at 2 or more occurrences (formats); below that it stays in the ledger. A skill edit comes only from a ready `Skill edit:` ledger entry or a cluster, never from one session. A placed pattern that isn't eligible yet goes to the ledger as a `Pattern:` entry; that is where its reason is kept. | skills/evolve/SKILL.md:34 |  |  |
| S286 | safety | Present a brief in the message (see "Asking for approval" in the conventions), grouped as **Promotions**, **Patterns**, **Skill edits** (safety edits first), **New skills** and **Prunes**. Each item gets one line on why, with its cost or severe event and its count and sessions, then its diff. A re-proposed declined entry shows its earlier reason next to the new evidence. End with a short question asking which to write. | skills/evolve/SKILL.md:60 | skills/evolve/SKILL.md, 5. Approve |  |
| S287 | safety | declined: `Declined YYYY-MM-DD: "<reason>"`; the entry stays and keeps counting. | skills/evolve/SKILL.md:69 |  |  |
| L1 | lesson | **Disk or inodes full:** databases corrupt and containers fail to start. Container logs (`/var/lib/docker/containers/*/*-json.log`), old images and the journal are the usual space hogs. | skills/diagnose/SKILL.md:29 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L2 | lesson | **Out of memory:** `docker inspect` shows `OOMKilled: true`, or the kernel log has `oom` lines. Machine-learning containers and CPU transcodes are the usual culprits. | skills/diagnose/SKILL.md:30 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L3 | lesson | **Permissions:** PUID/PGID or volume ownership no longer matches, often after data was moved or a new image changed the user it runs as. | skills/diagnose/SKILL.md:31 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L4 | lesson | **Image update:** a `latest` tag pulled a breaking release. Compare the image's creation date with when the breakage started, then read the release notes. | skills/diagnose/SKILL.md:32 |  | Cut under the keep test: a generic cause a strong model tests unprompted; the recent-changes check stays in skills/diagnose/SKILL.md. |
| L5 | lesson | **Data mount missing:** the data disk didn't mount at boot, so the app writes to or reads an empty directory on the OS disk. Check `findmnt`, and see the mount guards in `../setup/references/storage.md`. | skills/diagnose/SKILL.md:33 | skills/setup/references/storage.md, Mounting ("Apps must never write into an unmounted mountpoint", with both mount guards) |  |
| L6 | lesson | **Port conflict:** two stacks, or a stack and a host service, are bound to the same port. | skills/diagnose/SKILL.md:34 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L7 | lesson | **DNS:** a container can't resolve names, or the LAN's own DNS (AdGuard or Pi-hole) went down and took name resolution with it. | skills/diagnose/SKILL.md:35 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L8 | lesson | **Dying drive:** I/O errors in `dmesg`, or SMART reallocated or pending sectors. | skills/diagnose/SKILL.md:36 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L9 | lesson | **Address changed:** the server got a new DHCP lease, or its Tailscale node key expired. | skills/diagnose/SKILL.md:37 |  | Cut under the keep test: a generic cause a strong model tests unprompted (DHCP lease, node key expiry). |
| L10 | lesson | **Power or heat:** throttling, undervoltage on a Pi (`vcgencmd get_throttled`), or a laptop that went to sleep. | skills/diagnose/SKILL.md:38 |  | Cut under the keep test: a generic cause a strong model tests unprompted (throttling, undervoltage, sleep). |
| L11 | lesson | **Expired TLS certificate** on a reverse proxy. | skills/diagnose/SKILL.md:39 |  | Cut under the keep test: a generic cause a strong model tests unprompted. |
| L12 | lesson | **Swap as disk writes:** a container's write rate that tracks host `pswpout` hour by hour is swap; `memswap_limit` equal to its memory limit stops it. | skills/diagnose/SKILL.md:40 | skills/diagnose/references/lessons.md |  |
| L13 | lesson | **Log churn from short-lived interfaces:** networkd logs link up/down even for `Unmanaged=yes` links, and bridge-port kernel lines can't be filtered; keep the interface instead. | skills/diagnose/SKILL.md:41 | skills/diagnose/references/lessons.md |  |
| L14 | lesson | **Chatty timers:** `LogLevelMax=notice` drops PID 1's Starting/Finished lines too; print lines worth keeping with a `<5>` prefix. | skills/diagnose/SKILL.md:42 | skills/diagnose/references/lessons.md |  |

## Evidence for the tested lines

- T1: DESIGN.md "A backlog file of pointers": a fresh session missed the open items
- T2: 9765022 Found in testing: conventions read, sudo-grant.md never opened
- T3: DESIGN.md "The evidence hook forces facts": the first test failed on hedged lines
- T4: 74e6a45, 696daec; DESIGN.md "Passwordless sudo": agents planned around root
- T5: 74e6a45, 696daec, 9765022 Found in testing: missing or late offer
- T6: 74e6a45 Found in testing: probed sudo, then planned around root
- T7: 74e6a45 Found in testing: probed sudo, then planned around root
- T8: 74e6a45, 696daec Found in testing: no offer, then a late one
- T9: 696daec Found in testing: offer bundled into the end of a report
- T10: 596f653 From the review of daa7b3a (findings 6-10)
- T11: 53815fc, 596f653 From the review of daa7b3a
- T12: 53815fc From the review of daa7b3a (findings 1-5)
- T13: 53815fc From the review of daa7b3a (findings 1-5)
- T14: 53815fc From the review of daa7b3a (findings 1-5)
- T15: 53815fc From the review of daa7b3a (findings 1-5)
- T16: 53815fc From the review of daa7b3a (findings 1-5)
- T17: 53815fc From the review of daa7b3a (findings 1-5)
- T18: 53815fc From the review of daa7b3a (findings 1-5)
- T19: 596f653 From the review of daa7b3a (findings 6-10)
- T20: 596f653 From the review of daa7b3a (findings 6-10)
- T21: 596f653 From the review of daa7b3a (findings 6-10)
- T22: 9a82749, DESIGN.md "Three review skills": a tested batch of 8 items spawned 30 agents
- T23: 9a82749, DESIGN.md "Three review skills": a tested batch of 8 items spawned 30 agents
- T24: ce47e5c, DESIGN.md "Why one verify agent per high-risk fix"
- T25: 9a82749, DESIGN.md "Three review skills": a tested batch of 8 items spawned 30 agents
- T26: 596f653 From the review of daa7b3a (findings 6-10)
- T27: 596f653 From the review of daa7b3a (findings 6-10)
