# Storage

## Choosing a layout

The disks and RAM are already in the profile. Ask (Discovery, `shared/working-with-user.md`) which data is irreplaceable (photos, documents) and which they could download again, what disks they plan to add and whether one at a time, and how much complexity they're willing to take on. Then recommend a layout that fits.

Always say it plainly: **RAID protects against a dead disk, not against deleted, corrupted or encrypted files.** Irreplaceable data also needs the `backups` skill. If SnapRAID is an option, say that its parity covers only what the last sync saw. Btrfs RAID5/6 is not trusted with data.

**Before formatting any disk, at first setup as well,** take it through steps 1–3 of "Adding a disk" below: identification, health, existing data and the go-ahead.

## Mounting

- Add each data disk to fstab by `UUID=`, with `nofail,x-systemd.device-timeout=10s` so a missing disk doesn't stop the boot.
- **Apps must never write into an unmounted mountpoint.** If the disk didn't mount, Docker happily writes to the empty folder on the OS disk instead. Guard against it with `sudo chattr +i <mountpoint>` while the disk is unmounted, or by adding `RequiresMountsFor=<path>` to `docker.service` in a drop-in.
- Set ownership to match the user IDs the app containers run as.
- Record a SMART baseline for each disk with `smartctl -a`.

## Adding a disk

1. Identify the disk the way fixed rule 5 requires: `lsblk` before and after it's connected, with its serial recorded. For an internal disk already in the machine there is no before and after: identify it by model, size and serial, and have the user confirm all three.
2. Check its health with `smartctl -H` and `-a`. For a used disk, read the reallocated and pending sector counts.
3. Look for existing data with `lsblk -f` and `blkid`. Formatting destroys it, so get a go-ahead that names the device, its model and its serial.
4. Format it or add it to the pool, following the layout already chosen.
5. Add it to fstab as described above, then run `sudo mount -a` and check with `findmnt`.
6. Update the profile's Disks section and add a line to `changelog.md`.

**Done when:** `findmnt` shows the disk at its mountpoint after `mount -a` (or after a reboot, if the user agrees to one), and the profile is updated.
