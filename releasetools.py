# Copyright (C) 2026 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0

"""ford OTA hooks: LineageOS 24.0 needs the bigsystem partition layout."""

# 2304 MiB in 512-byte sectors (system 2048 MiB + the old 256 MiB vendor)
BIGSYSTEM_SECTORS = 2304 * 2048

CHECK = ("test ! -e /sys/class/block/mmcblk0p14 && "
         "test $(cat /sys/class/block/mmcblk0p11/size) -ge %d" % BIGSYSTEM_SECTORS)


def FullOTA_Assertions(info):
  info.script.AppendExtra(
      'ifelse(run_program("/sbin/sh", "-c", "%s") != 0, (\n'
      '  ui_print("This build needs the bigsystem partition layout");\n'
      '  ui_print("(system 2304 MiB, no vendor partition).");\n'
      '  ui_print("Flash ford-repartition-bigsystem first, reboot to");\n'
      '  ui_print("recovery, then flash this zip again.");\n'
      '  abort("E3004: wrong partition layout for this build.");\n'
      '));' % CHECK)


def IncrementalOTA_Assertions(info):
  FullOTA_Assertions(info)
