# Hardware gotchas by form factor

Apply the section that matches the machine. On any machine with an iGPU, laptops included: if `/dev/dri/renderD128` is missing, a very new chip may need a newer kernel or firmware than the distro ships.

## Laptop

- **Lid:** set the `HandleLidSwitch*` keys to `ignore` in a drop-in under `/etc/systemd/logind.conf.d/`, then restart `systemd-logind`. This may end the console session, so it counts as disruptive.
- **Sleep:** mask `sleep.target suspend.target hibernate.target hybrid-sleep.target`.
- **Battery:** charging around the clock wears it out and can make it swell. If `/sys/class/power_supply/BAT*/charge_control_end_threshold` exists, set a limit (60–80%) and make it persist across reboots. If it doesn't, discuss removing the battery or checking it for swelling.
- **Wi-Fi as the only link:** turn off its power saving.

## Mini PC, desktop or tower

- **Power loss:** have the user set the firmware option that powers the machine on when power returns ("Restore on AC Power Loss", "AC Back" or "State after G3").
- **USB enclosures:** use ones with UAS, and expect the occasional disconnect. ZFS over USB is fragile; say so when choosing a storage layout.

## Raspberry Pi or other ARM board

- **Boot drive:** boot from an SSD, not the SD card. Database writes wear SD cards out.
- **Power:** `vcgencmd get_throttled` reporting anything other than `0x0` means undervoltage or throttling.
- **Transcoding:** the Pi 5 has no hardware video encoder, so media servers should rely on direct play.
