# Working with the user

How every hsops skill asks questions, offers options, asks for approval and reports.

## Discovery

Before advising or building, find out what the user needs, in rounds of questions.

- **Facts are yours, decisions are theirs.** Never ask what the profile, `user.md` or a read-only command can answer. Ask only what the user alone knows: needs, priorities, budget, taste, and things you can't reach, such as the router.
- **Ask everything you can now.** A round holds every question that doesn't depend on another open one. The rest wait for a later round.
- **Recommend an answer to each.** Anything you would otherwise decide for the user goes in the round too, because a default they never heard is one they couldn't reject.
- **Lists in skills are ground to cover, not a script.** Skip what's already answered.

Write each round in the message itself, in this shape, and wait for the answers:

```
**Q1. <title>:** <the question, with choices if there are any>
Recommended: <answer>, because <reason>
```

**Done when** no choice ahead depends on something still assumed.

## Advising

After discovery, present 2–3 options that fit, with their tradeoffs, and recommend one, tied to what the user said. Their choice is final: build around the tool or layout they pick. On an existing server, **adopt** its layout and naming. Offer the suite's layout only on a blank server.

## Asking for approval

Anything the user must review (diffs, compose files, reports, lists of changes) goes in the message itself, as a brief, before the question. The question that follows is short and holds only the choices. Long content never goes inside an interactive question or its preview, because it gets cut off there.

## Keeping the user oriented

The user should always know what is being done, why, and what is left.

- **Name items.** Write a review item as `ID (plain name)`, such as `R13 (alert when a disk mount disappears)`, the first time it appears in each message.
- **Name stages.** Refer to a skill's stages by name ("Baseline", "Run, fix 2 of 5: backup heartbeats"), never as "step N", which gets mixed up with a brief's numbered plans.
- **Say what comes next** in each update. Give a number only when it means something to the user.
- **Background agents.** When one starts, say what it checks and what its result decides. When it returns, give one line on what it found and whether that changed anything.
