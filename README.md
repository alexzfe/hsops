# hsops

Do you have a laptop or an old machine lying around, and have you always wanted to try running a homeserver? This repo is here to help you do that.

hsops is a suite of skills and hooks for Claude Code and Codex that helps you set up, manage and maintain your own self-hosted server. Take a mini PC, an old laptop or a Raspberry Pi from bare hardware to a running server, then deploy apps, diagnose problems, set up monitoring and backups, and get in-depth reviews. hsops keeps notes on your server between sessions and stops before commands that could destroy your data.

## Why use hsops?

| Asking an agent directly | With hsops |
|---|---|
| "Be careful" is an instruction it can forget | A hook stops disruptive commands until Claude has shown your go-ahead, and commands that destroy data prompt you directly (in Claude Code) |
| A backup looks done once it has run | A backup is finished only after a test restore succeeds and a missed run has raised an alert |
| Each session starts by rediscovering your server | Each session starts from a short summary of your server, and opens its lessons before proposing a change |
| A guess can get saved as a fact | A hook sends notes back until Claude names the evidence for them |
| You get whatever stack it suggests | It asks about your needs, lays out the options with their tradeoffs and recommends one, and your choice is final |

## Install

**Claude Code**
```
/plugin marketplace add alexzfe/hsops
/plugin install hsops@hsops
```

**Codex**
```bash
codex plugin marketplace add alexzfe/hsops
codex plugin add hsops@hsops
```

**Developing hsops:** run it from your clone with `claude --plugin-dir /path/to/hsops`, or `codex plugin marketplace add /path/to/hsops`. In a clone, `/hsops:learn` writes general lessons into the suite's lesson files, and `/hsops:evolve` writes patterns, skill edits and new skills once they have a history.

## Getting started

Run `/hsops:setup`, or tell your agent you want to set up a homeserver. It asks about your experience level, how much it may change without asking, and where you're starting from: bare hardware, a fresh OS or an existing server. On an existing server, it records what's already there and changes only what you ask for.

From there it works through hardware checks, SSH, remote access, Docker, storage and choosing apps, and each step ends on a check. You finish with a summary of what's running and how to reach it, and a recommendation for what to set up next.

## Skills

| Skill | What it does |
|---|---|
| `/hsops:setup` | Starts from bare hardware, a fresh OS or an existing server, and covers OS install, hardware checks, SSH, remote access, Docker, storage and choosing apps. |
| `/hsops:add-service` | Deploys and updates apps with Docker Compose. |
| `/hsops:diagnose` | Works from the symptom to an evidence-backed root cause and fix. |
| `/hsops:monitoring` | Sets up alerts that reach you, and tests every one. |
| `/hsops:backups` | Local and off-site copies, finished only once a test restore succeeds. |
| `/hsops:review` | An in-depth review of the whole server across eight dimensions, run as parallel reviewers in Claude Code and ranked by your priorities. |
| `/hsops:quick-review` | A fast look at current health and exposure in one pass, with no agents. |
| `/hsops:review-changes` | A quick look at what a task just changed. Runs by itself after any task that changes the server. |
| `/hsops:fix` | Carries out review recommendations: a plan for each, one approval, then one fix at a time with a check after each. |
| `/hsops:learn` | Turns a session's surprises into lasting knowledge. |
| `/hsops:evolve` | Turns repeated lessons into patterns, skill improvements and new skills. |

hsops doesn't push a fixed stack. It asks about your needs and priorities, lays out the options with their tradeoffs, recommends one, and works with whatever you choose. A short list of fixed rules (in `shared/conventions.md`) protects your data and your access to the server.

## Hooks

hsops ships two hooks that back up its rules. They need `python3` on your workstation. Both are short Python scripts in `hooks/` that use only the standard library. They read the command or file write Claude is about to make, return allow, ask or deny, and make no network connections.

The **guard hook** watches disruptive commands, both on the server (inside `ssh`) and on block devices on your workstation:

- **Commands that destroy data** (`mkfs`, `wipefs`, `dd` to a device, `zfs destroy`, `docker volume rm`, `rm -r` on data paths) show you a confirmation prompt with the exact command.
- **Other disruptive commands** (restarts, reboots, `docker compose down`, firewall and sshd changes, package removal) are stopped once, until Claude has shown your go-ahead and the rollback; the identical command then runs.

To turn it off for one server, add `guard: off` to that server's `profile.md`.

The **evidence hook** keeps guesses out of `~/.config/hsops/`. The first write to each file in a session is sent back once, so Claude names the evidence for each line (your own words, for a preference), and so is any write with hedged lines such as "probably" or "not verified".

In Codex, hooks can't ask yet, so the guard stops every match once instead of prompting you. Codex also asks you to trust the plugin's hooks once, in `/hooks`.

## Passwordless sudo

Some checks need root, such as per-process disk I/O or SMART data. When a task needs root and sudo asks for a password, hsops says so before it starts investigating. You can run the commands yourself, or turn on a timed passwordless sudo grant, modeled on Omarchy's toggle. You pick 15 minutes, 1 hour or 1 day, and paste one command into your own terminal. Your password never passes through Claude.

The command writes `/etc/sudoers.d/99-hsops-nopasswd`, checked with `visudo` first, and Claude confirms it with `sudo -n true`. Sudo stops honoring it at the deadline by itself. It needs classic sudo 1.8.20 or later, so it isn't offered on sudo-rs (Ubuntu's default from 25.10). There is no permanent grant. It also needs a POSIX login shell (not fish) and GNU or busybox `date`. Claude never writes or extends the grant itself. While it's on, **any** process running as your user on the server can run any command as root without a password. The guard hook still checks the disruptive commands Claude runs. Once the deadline passes, the file stays but does nothing. To turn it off early:

```
ssh -t <alias> 'sudo rm -f /etc/sudoers.d/99-hsops-nopasswd'
```

On the server itself, run the part inside the quotes.

If you turn the offer down, it isn't made again in that conversation. To stop it for good, add `- Passwordless sudo offer: off` to `~/.config/hsops/user.md`, or ask Claude to. Remove the line to bring it back. The full details are in `shared/sudo-grant.md`.

## Your data

Everything hsops learns about you and your servers stays on your machine in `~/.config/hsops/`:

```
user.md                    your experience level and preferences
general/<skill>.md         general lessons from your sessions
general/patterns/<skill>/  multi-step recipes from your sessions
general/candidates.md      what is waiting to become a pattern, skill or safety edit
servers/<name>/
  profile.md               hardware, layout, services, priorities
  lessons.md               this server's quirks
  changelog.md             every change made
  reviews/                 past reviews and the status of each recommendation
```

Setup offers to make this folder a git repo. hsops runs on your workstation and reaches the server over SSH. It was designed with Herdr (a terminal multiplexer for coding agents) in mind, and works without it.

## Privacy

hsops has no service and collects nothing. It sends no data anywhere: no telemetry, no accounts, no network calls from its hooks.

- **What it stores:** the files above, on your machine only. A server profile can include hostnames, usernames and the services you run. `user.md` holds your experience level and preferences.
- **What it reads:** while a skill is working, Claude reads your server's logs, configs and command output over SSH. These can contain personal data, such as emails in a mail log. Only the notes hsops writes to the files above are kept.
- **Where data goes:** what Claude reads is part of your Claude Code or Codex session and is handled under that product's own privacy terms. If you set up alerts with the monitoring skill (ntfy, Discord, email), your server sends them, not hsops.
- **Deleting it:** remove `~/.config/hsops/`, or one server's folder in it.

## Background

I'm a hobbyist, and I've greatly enjoyed running a homeserver. It's convenient, it's fun, and I've learned a lot from it. I built hsops to help other people get the same out of theirs, and I think it can help people who are new to self-hosting step into that world.

I drew inspiration from Louis Rossmann and his longform guides to self-hosting: the [video guide](https://www.youtube.com/watch?v=Et5PPMYuOc8) and the [text guide](https://wiki.futo.org/index.php/Introduction_to_a_Self_Managed_Life:_a_13_hour_%26_28_minute_presentation_by_FUTO_software).

## Contributing

When `/hsops:learn` finds a lesson that would help everyone, it offers to draft an issue or PR here. Run `python3 tests/run.py` before a release, and add a line to `tests/guard-cases.txt` for every false alarm or miss reported. Keep each SKILL.md to at most 60 lines (`review`, `fix`, `setup`, `learn` and `evolve`: 100) and each reference file to at most 150; anything bigger should be split into its own file. A line stays only if a model couldn't know it (the keep test in [CONTRIBUTING.md](CONTRIBUTING.md)). Ideas planned for later are in [ROADMAP.md](ROADMAP.md). The reasons behind the structure are in [DESIGN.md](DESIGN.md).

For setup, the pull request workflow and issue guidelines, see [CONTRIBUTING.md](CONTRIBUTING.md). In a clone, `./setup.sh` runs the tests and prints how to load the plugin. [CLAUDE.md](CLAUDE.md) has the commands and architecture for contributors. To report a security problem, see [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
