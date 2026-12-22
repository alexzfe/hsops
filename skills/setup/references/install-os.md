# Installing the OS

For a machine with no OS yet. The user does the physical steps at the server; Claude does the parts on the workstation and guides the rest.

## 1. Choose a distro

Agree on one with the user (Discovery, `shared/working-with-user.md`): how much they want to tinker, how long each release should last, and how new the hardware is, since very new chips may need a newer kernel than Debian stable's. Use the server or minimal edition, with no desktop, even on a laptop.

## 2. Get the image

Download it from the distro's official site and check it against the published checksum with `sha256sum -c`, plus the signature where one is published.

On a Raspberry Pi, use Raspberry Pi Imager instead of steps 2 and 3, with a 64-bit Lite image. Its OS customisation presets the hostname, user, SSH key and Wi-Fi, so the first boot is already headless.

## 3. Make the USB stick

The user writes it with a graphical tool, or **Claude writes it**, following fixed rule 5:

1. Run `lsblk -dno NAME,SIZE,MODEL,TRAN` with the stick unplugged, then again after the user plugs it in. The stick is the device that appeared.
2. Show the user the whole-disk device (`/dev/sdX`, not a partition), its model and its size. Wait for an explicit yes.
3. Unmount any of its partitions that are mounted.
4. Write the image: `sudo dd if=<iso> of=/dev/sdX bs=4M status=progress conv=fsync`.
5. Verify the copy: `sudo cmp -n "$(stat -c%s <iso>)" <iso> /dev/sdX`.

## 4. Install

While the user is in the firmware settings, have them apply the power-loss setting from `hardware.md`. Then guide them through the installer:

- **Hostname:** this becomes the server's name in hsops.
- **Admin user:** with sudo. On Debian, leaving the root password empty gives the first user sudo.
- **Target disk:** install to the SSD. Confirm the target disk by its size and model, because the installer will erase it. Leave data disks untouched.
- **SSH server:** installed and enabled. Name the option to tick in their distro's installer ("Install OpenSSH server" on Ubuntu, "SSH server" on Debian); on Arch, install `openssh` and enable `sshd`.

## 5. First boot

The user reports the server's IP (`hostname -I` at the console). From the workstation, Claude connects with `ssh <user>@<ip>`, using the password this once.

**Done when:** Claude runs a command on the server over SSH. Return to setup phase 0, step 3.
