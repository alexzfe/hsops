# hsops conventions

Shared reference for every hsops skill and the `reviewer` agent.

## Data folder

Everything hsops knows about the user and their servers lives in `~/.config/hsops/`, outside the plugin:

- `user.md`: experience level and preferences, across all servers (shape: `shared/user-template.md`).
- `general/<skill>.md`: general lessons this user's sessions taught, one file per skill.
- `general/patterns/<skill>/<topic>.md`: multi-step recipes the sessions taught (shape: `shared/learning-formats.md`).
- `general/candidates.md`: the ledger of what is waiting to become a pattern, a skill or a safety edit (shape: `shared/learning-formats.md`).
- `servers/<server>/`, one folder per machine:
  - `profile.md`: facts about the box, plus the user's priorities (shape: `shared/profile-template.md`).
  - `lessons.md`: what this particular server has taught.
  - `changelog.md`: one dated line per change made.
  - `reviews/YYYY-MM-DD.md`: saved reviews, with the status of each recommendation.
  - `plans/YYYY-MM-DD-<topic>.md`: multi-session plans the user asked to save, with the status of each step.
  - `backlog.md`: pointers to outstanding work, one line for the current review file and one per unfinished plan. Statuses stay in those files, never copied here. A skill that saves a review or a plan updates this file in the same step. A plan whose last step is done drops off it.

When the user asks what's next, what's left or what's open, answer from these files, never from past conversations. Start from `backlog.md`: list every `open` and `failed` item from the review it names, grouped by the priorities in `profile.md`, then each unfinished plan with its next step. Recommend one item to start with, and change nothing until the user picks. Review items are carried out by the `fix` skill.

Picking the server: one folder → use it. Several → the one the conversation names, else ask. None → run `setup`.

## Load context

Always read, before acting: `user.md`, and the server's `profile.md` down to `## Hardware` (front matter, Priorities, Know first). Don't open the whole profile for this: run `sed '/^## Hardware/,$d'` on it, or read its first 40 lines with the file-reading tool, since `sed` can stop on a permission prompt.

Read the rest when its trigger comes up. A missing file counts as empty.

- **Lessons:** before you propose or make a change to the server, before you judge it in a review, and as soon as something fails or surprises you. Read the server's `lessons.md`, `general/<skill>.md`, the suite's `skills/<skill>/references/lessons.md`, and any pattern whose name matches the task, in the suite's `skills/<skill>/references/patterns/` or the data folder's `general/patterns/<skill>/`. Work done under another skill loads that skill's lessons too. `quick-review` and `review-changes` read `review`'s lesson files.
- **The rest of `profile.md`:** when the task needs a section, find it by its heading and read that section only. Read the whole file only when a skill asks for the full profile.
- **The last ~20 lines of `changelog.md`:** when something broke, and before you propose or make a change.
- **`shared/working-with-user.md`:** before you ask questions, offer options, ask for approval, start a background agent, or report on work with several stages.

When the profile disagrees with what you observe, trust the observation and correct the profile. Match the depth of explanation to `user.md`. In every reply, lead with the outcome and give review items their plain name, never a bare ID.

**Check root before investigating.** Include `sudo -n true` in the first batch of server commands. If it fails and the task will need root (per-process I/O of other users' processes, SMART, `dmesg`, `iotop`, root-owned logs or configs), stop there: read `shared/sudo-grant.md` and make the offer as a short message of its own, before any findings. Don't plan around root without offering first.

## Evidence

Later sessions read the data folder as fact, so write only what has evidence: command output or a file seen in this session, or the user's own words. Check an inference or a guess first, with a read-only command or by asking the user. If it can't be confirmed, don't write it. Preferences go into `user.md` only when the user has stated or confirmed them. Each line is one short sentence with no hedging. The evidence hook sends back the first write to each file in a session, and any write with hedged lines, once.

## Running commands

The profile's `access:` field decides how commands reach the server:

- `ssh <alias>`: Claude is on the user's workstation. Run `ssh <alias> '<cmd>'`, batching read-only checks into one call.
- `local`: Claude is on the server itself. Run commands directly.

Root commands use `sudo -n`. When sudo needs a password, hand the exact command to the user to run in their own terminal and ask for the output. Unless `user.md` turns it off or the user already declined it in this conversation, also offer a timed passwordless sudo grant as the other choice, following `shared/sudo-grant.md`. When root turns out to be needed later in a task, offer it then, under the same rules; never save the offer for the end of a report.

## Change level

How much Claude may change on the server without asking. `user.md` sets the default (`normal` if unset), and `change-level:` in a server's `profile.md` overrides it.

- **read-only:** run only commands that read state. Anything that would change the server goes into a "would do" list, with the exact commands, for the user to run.
- **ask first:** ask before every change, small ones included.
- **normal:** make routine changes; disruptive ones follow fixed rule 2.

Fixed rule 2 applies at every level.

## Fixed rules

Every choice above is flexible. These rules are not. A user may override one knowingly for a specific case; record the override in the server's `lessons.md` so later sessions don't re-argue it.

1. Copy a config file to `<file>.bak-YYYYMMDD` before editing it.
2. A **disruptive** change is anything that touches data, access or a running service. It needs the user's go-ahead for that specific change, with the rollback stated. The guard hook backs this up: it asks the user directly before commands that destroy data, and denies other disruptive commands once until you've shown the go-ahead. `guard: off` in a profile turns it off for that server.
3. While changing access settings (sshd, firewall, network, Tailscale), keep the current session open and prove the new state works over a second connection.
4. Anything exposed to the public internet sits behind TLS and authentication. Access over the LAN or a tailnet can go without them.
5. Write only to a block device identified by running `lsblk` before and after it was plugged in, and confirmed by the user by model and size.
6. A backup isn't finished until a test restore has succeeded.
7. An optimization isn't finished until it's been measured before and after.
8. Append every change to `changelog.md` as `YYYY-MM-DD <what> (<why>)`, and update `profile.md` in the same turn when a fact changed.
9. Secrets live only in the server's own files (a stack's `.env` with mode 600, or the backup tool's key file). They never go into the data folder or the suite.

## Closing a task

When a task changed the server, not only the data folder, finish by running the `review-changes` skill, once per task. The session that made a change shouldn't be the only one to judge it.
