---
name: add-service
description: Use when installing, adding, updating or moving a self-hosted app or container on the homeserver with Docker Compose (Immich, Jellyfin, Plex, Nextcloud, Vaultwarden and others), or when choosing which app fits a need.
---

# Add or update a service

Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says.

## Deploy

1. **Choose the app** if the user named a need; suggest media automation (Sonarr, Radarr) only when asked. If `references/apps/<app>.md` exists, read its Deploy section.
2. **Check the profile's Services table** (read it: it sits below `## Hardware`) for an app that already does the job and for port clashes.
3. **Start from the upstream compose file** in the app's docs or release, never from memory. On ARM, confirm each image has an arm64 build.
4. **Adapt it to this server:** the profile's Layout; secrets generated, never the example file's defaults, in `.env` with mode 600; `restart: unless-stopped`; a pinned version tag when the app's file asks for it; PUID/PGID or `user:` matching the data's owner; a free host port; GPU acceleration from the profile where the app can use it (for `/dev/dri`, add the render group's numeric GID).
5. **Get approval.** Show the compose file, the `.env` with secrets masked and the target paths; write and start only after the user's go-ahead.
6. **Verify all four:**
   - `docker compose ps` shows the containers running, or healthy if they have a health check.
   - The logs show no errors 30 seconds after start.
   - The port answers on the server.
   - The user opens the app from their own device.

   Name the first-run steps that are theirs, such as creating the admin account.
7. **Decide how it's reached.** Ask whether they need LAN, tailnet or public access, with your recommendation. LAN and tailnet (`tailscale serve`) are fine as they are; public follows fixed rule 4. Vaultwarden stays on the tailnet and is backed up. AdGuard Home and Pi-hole need a fallback DNS on the router, or the LAN loses DNS when they're down.
8. **Record it:** a Services row, including the data to back up, and a `changelog.md` line. If that data is irreplaceable, suggest the `backups` skill.

**Done when:** all four checks pass and the record is written.

## Update

1. Read the release notes for every version between the current one and the target, for breaking changes and migrations.
2. Back up the app's database and config.
3. Bump the tag, pull and restart.
4. Rerun the four checks and add a `changelog.md` line.

If something breaks, roll back with the previous tag and the backup.
