# Passwordless sudo grant

A timed grant that lets root commands run with `sudo -n`, so a task doesn't stall on a password. The user turns it on in their own terminal; their password never passes through Claude.

## When to offer it

When a `sudo -n` command fails because sudo needs a password, give the user two choices:

1. Run the exact command in their own terminal and paste the output back.
2. Turn on passwordless sudo, then tell Claude to carry on.

Don't offer it when `user.md` has `Passwordless sudo offer: off`, or when the user already turned it down in this conversation. Then hand over the command alone.

If they pick the grant, ask how long: 15 minutes, 1 hour, 1 day or permanently. Recommend 1 hour. Before printing the command, say plainly: for that long, **any** process running as their user on the server can run any command as root without a password. Permanent lasts across reboots until they turn it off.

## The command

Print it for the chosen length, with `<SECONDS>` set to 900, 3600 or 86400, and tell the user to paste it into their own terminal, not into Claude. It asks for their sudo password once.

```
ssh -t <alias> 'd=$(date -u -d "@$(( $(date +%s) + <SECONDS> ))" +%Y%m%d%H%M%SZ) && f=$(mktemp) && printf "%s ALL=(ALL) NOTAFTER=%s NOPASSWD: ALL\n" "$(id -un)" "$d" > "$f" && sudo install -o root -g root -m 0440 "$f" /etc/sudoers.d/.hsops-new && sudo visudo -cqf /etc/sudoers.d/.hsops-new && sudo mv /etc/sudoers.d/.hsops-new /etc/sudoers.d/99-hsops-nopasswd && echo "Passwordless sudo is on until $d (UTC)."; rm -f "$f"; sudo rm -f /etc/sudoers.d/.hsops-new'
```

For permanently, drop `d=...` and `NOTAFTER=%s ` (and `"$d"`). With `access: local`, the user runs the part inside the quotes on the server itself.

How it stays safe: the rule is checked with `visudo` before it goes live, so a broken file can't lock the user out of sudo. Sudo ignores files with a dot in the name, so the staging file is never read. `NOTAFTER` makes sudo itself stop honoring the rule at the deadline, even across reboots. The expired file does nothing, and the next grant replaces it. The deadline uses `date -d @<epoch>`, which works with GNU and busybox `date`.

## After it's on

Check it with `sudo -n true`, then continue the task where it stopped. `sudo -n cat /etc/sudoers.d/99-hsops-nopasswd` shows the deadline. If the grant runs out mid-task, the next failed `sudo -n` is a new wall: offer it again, under the same rules.

The grant changes nothing else. The change level and the fixed rules still apply, and the guard hook still checks every disruptive command.

To turn it off early, the user runs:

```
ssh -t <alias> 'sudo rm -f /etc/sudoers.d/99-hsops-nopasswd'
```

## Turning the offer off

The offer itself never mentions this. When the user asks to stop the offer, add `- Passwordless sudo offer: off` to `user.md`. When they ask to bring it back, remove that line. The user can also edit the file by hand. With the offer off, a user who asks for the grant still gets the command.
