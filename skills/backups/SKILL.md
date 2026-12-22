---
name: backups
description: Use when the user wants homeserver backups set up or checked, asks whether their data is safe, needs to restore something, or has just deployed an app that holds irreplaceable data, including off-site copies, database dumps, backup schedules and test restores.
---

# Backups

Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says. Also read the profile's Services, Layout, Monitoring and Backups sections (they sit below `## Hardware`). Restoring follows steps 1 and 6. Setting up follows all of them.

1. **Inventory** the "data to back up" column of the Services table, the stack folders (compose and `.env` files) and anything else the user names. Mark each item irreplaceable or replaceable; replaceable media is the user's call. `.env` files hold secrets, so the backup must be encrypted.
2. **Measure the data size and the user's upload bandwidth first**, and say how long the first off-site upload will take. Then agree on off-site budget and destination, retention, and CLI or UI, and pick the tool.
3. **Keep one local copy** (another disk or machine) **and one off-site copy.** Off-site copies must be encrypted. The key or password must also be stored *outside* the server, such as in a password manager. Tell the user why: losing it makes every backup unreadable.
4. **Never copy a live database's data folder.** Dump it with the database's or app's own dump tool, or stop the app briefly, and back up the dump.
5. **Schedule** it with the chosen retention. Each successful run pings a push monitor, so a run that *doesn't* happen alerts the user (see `monitoring`).
6. **Test restore** into a scratch folder: compare restored files' checksums with the originals, and load a database dump into a throwaway container and query it.
7. **Record** in the profile's Backups section the tool, what goes where, the schedule and the test restore date. Fill in the Services "backed up?" column and add a `changelog.md` line.

**Done when:** every irreplaceable item has a local copy and an off-site copy, the first backup has completed, a withheld heartbeat has raised an alert, and a test restore has succeeded, with the date recorded.
