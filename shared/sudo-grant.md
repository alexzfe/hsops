# Passwordless sudo grant

A grant that lets root commands run with `sudo -n`, so a task doesn't stall on a password. The user turns it on in their own terminal; their password never passes through Claude.

## When to offer it

When a `sudo -n` command fails because sudo needs a password, give the user two choices:

1. Run the exact command in their own terminal and paste the output back.
2. Turn on passwordless sudo, then tell Claude to carry on.

Don't offer it when `user.md` has `Passwordless sudo offer: off`, or when the user already turned it down in this conversation. Then hand over the command alone.

Before offering, run `sudo -V | head -1` on the server. Classic sudo 1.8.20 or later supports every length. sudo-rs (Ubuntu's default from 25.10) and older sudo don't support deadlines, so offer only the permanent grant and say why.

If they pick the grant, ask how long: 15 minutes, 1 hour, 1 day or permanently. Recommend 1 hour. Before printing the command, say plainly: for that long, **any** process running as their user on the server can run any command as root without a password. Permanent lasts across reboots until they turn it off.

## The commands

Print the block for the chosen length, exactly as written, with only `<alias>` and `<SECONDS>` filled in. Never edit any other part of it. Tell the user to paste it into their own terminal, not into Claude. It asks for their sudo password once.

Timed, with `<SECONDS>` set to 900, 3600 or 86400:

```
ssh -t <alias> 'f=$(mktemp) && d=$(date -u -d "@$(( $(date +%s) + <SECONDS> ))" +%Y%m%d%H%M%SZ) && printf "#%s ALL=(ALL) NOTAFTER=%s NOPASSWD: ALL\n" "$(id -u)" "$d" > "$f" && sudo sh -c "install -o root -g root -m 0440 $f /etc/sudoers.d/.hsops-new && visudo -cf /etc/sudoers.d/.hsops-new && mv /etc/sudoers.d/.hsops-new /etc/sudoers.d/99-hsops-nopasswd || { rm -f /etc/sudoers.d/.hsops-new; exit 1; }" && echo "hsops: grant written, until $d UTC. Tell Claude to check it." || echo "hsops: grant NOT applied."; rm -f "$f"'
```

Permanent:

```
ssh -t <alias> 'f=$(mktemp) && printf "#%s ALL=(ALL) NOPASSWD: ALL\n" "$(id -u)" > "$f" && sudo sh -c "install -o root -g root -m 0440 $f /etc/sudoers.d/.hsops-new && visudo -cf /etc/sudoers.d/.hsops-new && mv /etc/sudoers.d/.hsops-new /etc/sudoers.d/99-hsops-nopasswd || { rm -f /etc/sudoers.d/.hsops-new; exit 1; }" && echo "hsops: permanent grant written. Tell Claude to check it." || echo "hsops: grant NOT applied."; rm -f "$f"'
```

With `access: local`, the user runs the part inside the outer single quotes on the server itself.

How it stays safe:

- The rule names the user by numeric ID (`#1000`), so no username can be misread as an alias.
- It's staged under a name with a dot, which sudo ignores, and checked with `visudo` before it goes live, so a broken file can't lock the user out of sudo.
- Install, check and move happen in one root call. A wrong password or a failed check stops it there, removes the staging file and prints "grant NOT applied".
- `NOTAFTER` makes sudo itself stop honoring the rule at the deadline, even across reboots. The expired file does nothing, and the next grant replaces it.
- The deadline uses `date -d @<epoch>`, which works with GNU and busybox `date`.

## After it's on

The message the command prints is not proof. Check with `sudo -n true`. Only when that passes is the grant on. Then continue the task where it stopped. `sudo -n cat /etc/sudoers.d/99-hsops-nopasswd` shows the deadline. If the grant runs out mid-task, the next failed `sudo -n` is a new wall: offer it again, under the same rules.

**Claude never creates, extends or edits the grant file**, even while sudo works without a password. Only the user's own terminal writes it. Claude may remove it when the user asks to turn the grant off.

The grant changes nothing else. The change level and the fixed rules still apply, and the guard hook still checks every disruptive command Claude runs.

To turn it off early, the user runs:

```
ssh -t <alias> 'sudo rm -f /etc/sudoers.d/99-hsops-nopasswd'
```

## Turning the offer off

The offer itself never mentions this. When the user asks to stop the offer, add `- Passwordless sudo offer: off` to `user.md`. When they ask to bring it back, remove that line. The user can also edit the file by hand. With the offer off, a user who asks for the grant still gets the command.
