# Inherit device configuration for mt8127-common
$(call inherit-product, device/amazon/mt8127-common/cm.mk)

# Inherit device configuration
$(call inherit-product, device/amazon/ford/full_ford.mk)

PRODUCT_CHARACTERISTICS := tablet

TARGET_SCREEN_WIDTH := 600
TARGET_SCREEN_HEIGHT := 1024

PRODUCT_NAME := lineage_ford
PRODUCT_RELEASE_NAME := ford

# Bring-up: keep userdebug debuggable (vendor/lineage turns it off) and
# let adb in without authorization so early boot can be debugged.
PRODUCT_NOT_DEBUGGABLE_IN_USERDEBUG := false
PRODUCT_SYSTEM_DEFAULT_PROPERTIES += ro.adb.secure=0
