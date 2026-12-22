# Routing

Where each candidate from learn's harvest is written. Formats are in `../../../shared/learning-formats.md`.

## Content test

Decide each lesson by what it is about, not by how sure you feel:

- **How software behaves** (a tool, a daemon, a file format, a hardware class): general.
- **This machine's paths, hardware, layout or choices:** the server's `lessons.md`.
- **Mixed:** split it. The general part goes up with its condition attached, and the machine's part stays in `lessons.md`. For example, "some NVMe drives reject namespace 1 for self-tests; use the broadcast namespace (-d nvme,0xffffffff)" is general, while "this server's data disk is one of them" stays on the server.

Strip hostnames, IPs, serials, usernames and personal paths from anything general; write `<server>` where a name is needed.

The brief shows each lesson's pick, general or server, so the user can flip it.

## Destinations

| Candidate | Destination |
|---|---|
| A fact about the server | its `profile.md` |
| True only for this server, including rule overrides | its `lessons.md` |
| A server lesson that would mislead even a read-only answer, or cause damage, if unknown; never a rule override | `## Know first` in its `profile.md` (between Priorities and Hardware), instead of `lessons.md` |
| How this user likes things done, as stated or confirmed by them | `~/.config/hsops/user.md` |
| True for any homeserver | `~/.config/hsops/general/<skill>.md`, for the skill that was running when the lesson mattered |
| A sighting of a lesson already on file | that lesson's line: add the occurrence to its tag, never a near-duplicate line |
| A skill-edit candidate, a skill candidate, or a severe candidate as a safety edit | `~/.config/hsops/general/candidates.md`, the ledger |

Lessons from `review`, `quick-review` and `review-changes` are all filed under `review`, in `general/` and in the suite.

`## Know first` holds at most 10 one-line lessons. When it is full, name the line the new one replaces; that line moves to `lessons.md`. A lesson lives in one of the two, never both.

A ledger entry that already exists gets the new occurrence added to its `Seen:` line, keyed as in `## Occurrences`, rather than a second entry.

Learn never edits a skill, even after one clear event: a skill edit changes behaviour for every user, so it waits in the ledger for a history of occurrences. Skill edits, patterns, moves between files, new skills and pruning are all evolve's. The one move learn makes is the Know first swap.

## Maintainer mode

The user is a maintainer when this skill's directory is inside a git checkout of hsops and not in a plugin cache: `git -C <skill dir> rev-parse --show-toplevel` succeeds, and the path doesn't contain `/cache/`.

- **Maintainer:** general lessons go into the suite, one line per lesson, never into a `SKILL.md`: `skills/<skill>/references/lessons.md` (headed `# Lessons: <skill>`), for the skill that was running when the lesson mattered; `skills/add-service/references/apps/<app>.md` instead when it concerns one app; the dimension file in `skills/review/references/dimensions/` only when it is about what that review dimension should check, otherwise that lessons file. Evolve's approved skill edits and safety edits go into the files they target.
- **Plugin user:** general lessons go to `general/`. Evolve's skill edits become an upstream draft, an issue or PR against the hsops repository (`repository` in `.claude-plugin/plugin.json`), created with `gh` only after the user approves.
