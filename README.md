# LineageOS 24.0 Go for the Amazon Fire 7 (2015, "ford") — TESTING

Unofficial LineageOS 24.0 Go (Android 17, low-RAM profile) for the 5th
generation Fire 7 (MediaTek MT8127, Mali-450 MP, 1 GB RAM, kernel 3.10). It
builds on the CM 14.1 / LineageOS 14.1 trees by the
[cm14-mt8127](https://github.com/cm14-mt8127) team (ggow and contributors) and
on the LineageOS 18.1 port in the `lineage-18.1` branches.

> **Testing build.** So far it has only run on one 8 GB unit, and that unit is
> a non-production prototype (efuse `prod=0`). Reports from retail units are
> very welcome. The 16 GB repartition path has not been tested on hardware.

## Status

Working:
- Boot, display, GPU (Mali-450, OpenGL ES 2.0)
- Audio: speaker, headphone jack, microphone
- Wi-Fi, Bluetooth
- Accelerometer and auto-rotate, battery and USB charging
- Both cameras: preview, photos, video recording with sound
- Video playback with MediaTek's hardware decoders (H.264, HEVC, MPEG-4, H.263)
- adb (with authorization), Android Go (low-RAM) profile

Not tested yet:
- GApps

Known issues:
- SELinux is permissive.
- Video recording encodes in software. MediaTek's encoders crash on camera
  input, so they are left out.
- No charging screen while powered off. Fire OS has none either: the
  bootloader never starts the kernel in charging mode.
- The system WebView is pinned to Chromium 145, the last version that runs on
  an OpenGL ES 2.0 GPU. Don't switch WebView to a newer one.
- The first boot, and the first boot after an update, take a few minutes.
- Android 17's interface is heavy for this hardware; expect some lag.

The kernel version shows as `3.18.0-3.10.108...` in Settings and `uname`. The
kernel is really 3.10.108. The `3.18.0-` prefix is only there to get past
userspace version checks (ART needs it to use the backported `memfd_create`
for its JIT). Module vermagic and `LINUX_VERSION_CODE` still report 3.10.

## Installing

You need the unlocked bootloader and TWRP for ford.

**Never write `boot.img` with dd or fastboot.** Always flash zips in TWRP: TWRP
adds the header the unlocked bootloader needs.

LineageOS 24.0 needs a bigger system partition than ford has from the factory,
and no `/vendor` partition. The repartition zips switch the eMMC between
layouts:

| Layout | system | vendor | cache | userdata |
| --- | --- | --- | --- | --- |
| stock (Amazon) | 1200 MiB | — | 250 MiB | rest |
| treble (LineageOS 18.1) | 2048 MiB | 256 MiB (p14) | 128 MiB | rest |
| bigsystem (LineageOS 24.0) | 2304 MiB | — | 128 MiB | rest |

Only the partition table changes; the bootloader, boot, recovery and TEE
partitions stay where they are. **Switching layouts erases system, cache, data
and internal storage**; the microSD card is not touched. With a microSD card
in, the zip saves the old partition table to `ford-gpt-backup/` on it. The
LineageOS 24.0 zip refuses to install on any layout other than bigsystem.

1. Back up everything you want to keep to a PC or microSD card.
2. In TWRP, flash `ford-repartition-bigsystem-<date>.zip`.
3. Reboot to recovery (Reboot > Recovery).
4. Flash the LineageOS zip.
5. Wipe Dalvik/cache and reboot. The first boot takes a few minutes.

Already on the bigsystem layout (for example from an earlier 24.0 build)?
Skip steps 2-3; flashing a newer 24.0 zip over an older one keeps your data.

To go back to LineageOS 18.1, flash `ford-repartition-treble-<date>.zip`; for
Fire OS 5 or other stock-layout ROMs, flash `ford-repartition-stock-<date>.zip`.
Reboot to recovery, then flash that ROM.

## Repositories

| Path | Repository | Branch |
| --- | --- | --- |
| device/amazon/ford | Yanny57/device_amazon_ford | lineage-24.0 |
| device/amazon/mt8127-common | Yanny57/device_amazon_mt8127-common | lineage-24.0 |
| kernel/amazon/mt8127-common | Yanny57/kernel_amazon_mt8127-common | lineage-24.0 |
| vendor/amazon/mt8127-common | Yanny57/vendor_amazon_mt8127-common | lineage-24.0 |
| vendor/amazon/ford | Yanny57/vendor_amazon_ford | lineage-24.0 |

The platform patches come in three layers, all applied by `patch.sh`:
1. The [Galaxy S2 LOS 24.0 patch set](https://github.com/rINanDO/galaxys2-patches)
   by rINanDO, which makes Android 17 run on old 3.x kernels.
2. The shared [klte patch set](https://github.com/Yanny57/klte-patches)
   (camera HAL1, tombstoned without `O_TMPFILE` and more). The klte-only
   patches in it do nothing on ford.
3. ford's own patches in `device/amazon/mt8127-common/patches` (MediaTek
   camera, codecs, sensors, Bluetooth, gralloc, storage).

Both outside sets are pinned in `local_manifests/ford.xml`.

## Building

```bash
repo init -u https://github.com/LineageOS/android.git -b lineage-24.0 --git-lfs
mkdir -p .repo/local_manifests
curl -o .repo/local_manifests/ford.xml \
    https://raw.githubusercontent.com/Yanny57/device_amazon_ford/lineage-24.0/local_manifests/ford.xml
repo sync -c -j8
bash device/amazon/mt8127-common/patches/patch.sh
source build/envsetup.sh
lunch lineage_ford-cp2a-userdebug
mka bacon
```

The kernel is built with GCC 4.8 (arm-eabi-4.8, in the local manifest): GCC 4.9
kernels reset a few seconds into boot. Set `LC_ALL=C` for the build. The kernel
build calls the host's `/usr/bin/xz`, because the prebuilt xz has no ARM BCJ
filter, so install xz-utils.

The repartition zips:

```bash
m ford_repart
device/amazon/mt8127-common/repartition/mkzips.sh
```

## Credits

- ggow and the cm14-mt8127 team for the Nougat device, kernel and vendor trees
- rINanDO for the Galaxy S2 LOS 24.0 patch set
- The LineageOS team
- Everyone behind the ford bootloader unlock and TWRP
