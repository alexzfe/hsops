---
name: setup
description: Use when the user wants to set up, build or start a homeserver from any starting point (bare hardware with no OS, a fresh Linux install, or an existing server to onboard), turn a mini PC, laptop, Raspberry Pi or old desktop into a server, or when no hsops server profile exists yet.
---

# Setup

Bootstraps one server and leaves behind its profile. Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says; its fixed rules govern every change below.

Work phase by phase; each ends on its **done when**. On an existing server, run each phase as a survey: record what's already there and adopt it, and change only what the user asks for.

Setup records **facts**, each with its evidence. When something looks wrong, record what was observed, such as "/data has no `nofail` in fstab". Don't call it a problem and don't suggest a fix: judging it is the job of `review`.

## Phase 0: Starting point

1. If `~/.config/hsops/user.md` is missing, settle in one Discovery round (`shared/working-with-user.md`) the user's experience level, how much explanation they want and how much Claude may change without asking (the change level), then create it from `../../shared/user-template.md`. When you first create `~/.config/hsops/`, offer `git init` (and a private remote) for it.
2. Ask where the user is starting from. **Bare hardware** (no OS yet): follow `references/install-os.md`, then return here at step 3. **Fresh OS:** continue. **Existing server:** continue in survey mode.
3. Create `servers/<name>/` from `../../shared/profile-template.md`, plus empty `lessons.md` and `changelog.md`. Set `access:`; Claude normally runs on the user's workstation, so this is usually `ssh <alias>`.

**Done when:** `user.md` and the server folder exist, and Claude can run a command on the server (over SSH, even with a password, or locally).

## Phase 1: Hardware and OS

In one read-only batch, gather what the profile's Hardware and OS sections and LAN IP line ask for, disk serials and filesystem types included, plus the chassis type and any battery. They give the form factor: apply its section in `references/hardware.md`.

Then tell the user what the hardware means for them: transcoding, RAM headroom, which disks hold the OS and data and which are unused (no filesystem or partitions; one that has them may hold data), and plainly where it falls short of their goals. If the LAN IP can change, recommend a DHCP reservation on the router (the user's step).

**Done when:** the profile's Hardware, OS and LAN IP sections are filled from command output, the form-factor checks are applied or declined, and the user has the summary.

## Phase 2: SSH

Skip whatever is already done.

1. Set up key login from the workstation, with a `Host <alias>` block in its `~/.ssh/config`.
2. Confirm `ssh <alias> true` succeeds without a password. Don't start step 3 until it does.
3. Offer hardening (`PasswordAuthentication no`, `PermitRootLogin no`) in a drop-in under `/etc/ssh/sshd_config.d/`. Validate with `sudo sshd -t` and follow fixed rule 3.
4. If the passwordless sudo grant hasn't come up yet, mention in one line that it's offered whenever a command needs a password (`../../shared/sudo-grant.md`).

**Done when:** `ssh <alias> true` passes without a password, and the profile's Access section is filled.

## Phase 3: Remote access (optional)

Ask whether the user needs to reach the server from outside the home. If so, agree on a method, such as Tailscale or self-hosted WireGuard. For Tailscale, opening the login URL is the user's step.

**Done when:** the chosen method reaches the server from another device, or the user declined. The profile records either.

## Phase 4: Docker

Install Docker Engine and the Compose plugin from Docker's own apt or dnf repo (on Ubuntu, not the snap); on Arch, use the distro's packages. Adding the admin user to the `docker` group makes that user root-equivalent; say so, and let the user choose. With an NVIDIA GPU, also install nvidia-container-toolkit and confirm `nvidia-smi` runs in a container.

**Done when:** `docker run --rm hello-world` and `docker compose version` both succeed as the admin user.

## Phase 5: Storage

Follow `references/storage.md`.

**Done when:** every data disk is mounted at boot as storage.md describes, and the profile's Disks and Layout sections record it.

## Phase 6: Choose apps

Ask what the user wants the server for. Recommend an app for each need, given their hardware, and agree on an order. Suggest media automation (Sonarr, Radarr) only when asked.

**Done when:** the user has confirmed the apps and the order.

## Phase 7: Deploy

Deploy the apps with the `add-service` skill, one at a time, verifying each before starting the next.

**Done when:** every chosen app meets add-service's done-when.

Finish with a summary of what's running and how to reach it. If any app holds irreplaceable data, recommend `backups` next; otherwise recommend `monitoring`.
