---
name: monitoring
description: Use when adding or extending monitoring on the homeserver, such as uptime checks, alerts and phone notifications, dashboards, host and container metrics, disk and SMART health, or backup heartbeats.
---

# Monitoring

Read `../../shared/conventions.md` (relative to this skill's directory) first and load context as it says. Also read the profile's Services, Monitoring and Backups sections and its Disks line (they sit below `## Hardware`), and build on what already exists.

1. **Agree on coverage** with the user, in this priority order:
   1. A notification channel the user actually sees. No other check reaches them without one.
   2. An up check for every row in the Services table.
   3. A disk space alert.
   4. Drive health (SMART) on every physical disk.
   5. Backup freshness: a heartbeat that alerts when a backup *doesn't* report in.
   6. Host and container metrics with history.
2. **Choose tools with the user**, asking how much they want to run and learn, and whether they want dashboards, and allowing for how many servers the data folder's `servers/` holds. A monitor running on the server can't report the server being down, so offer an outside check: a second device, an external uptime ping, or a heartbeat that alerts when it stops arriving.
3. **Deploy** containers with `add-service`; install host daemons such as smartd natively.
4. **Test every alert path** until it arrives: a test notification, a stopped container, SMART's test alert (smartd `-M test`) and a withheld heartbeat.
5. **Record** in the profile's Monitoring section what is checked, by which tool, and where alerts go. Add a `changelog.md` line.

**Done when:** each coverage item the user chose has a check, each check has been seen to alert on the user's device, and the profile records it all.
