---
name: diagnose
description: Use when something on the homeserver is broken, erroring, slow or behaving unexpectedly, such as a service down, a container crash-looping, an app unreachable, a full disk, a slow server or a failed update.
---

# Diagnose

Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says.

Find the root cause, fix it and prove it, in whatever order the evidence leads. These hold throughout:

- **Reproduce the symptom first**, and note since when and for whom. Check the recent `changelog.md` lines early: most breakage follows a change.
- **The cause must explain all the evidence.** Confirm it with a read-only check before changing anything.
- **Fix the cause, not the symptom,** with the smallest change that does it, under the fixed rules. Restarting a crash-looping container is not a fix.
- **An app with a file** under `../add-service/references/apps/`: read it.
- **Stuck, or the evidence contradicts itself:** go back to the lessons before trying another theory.

**Done when:** the root cause is named along with the evidence that proves it, and the reproduction now passes. If the cause stays unknown, the task is done when each ruled-out cause is listed with its evidence and the user has the next check to run.
