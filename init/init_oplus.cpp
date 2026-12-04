/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <android-base/logging.h>
#include <android-base/properties.h>

namespace android {
namespace init {
uint32_t InitPropertySet(const std::string& name, const std::string& value);
}  // namespace init
}  // namespace android

using android::base::GetProperty;
using android::init::InitPropertySet;

/*
 * Only for read-only properties. Properties that can be wrote to more
 * than once should be set in a typical init script (e.g. init.oplus.rc)
 * after the original property has been set.
 */
void vendor_process_bootenv() {
    auto hw_region_id = std::stoi(GetProperty("ro.boot.hw_region_id", "0"));
    auto prjname = std::stoi(GetProperty("ro.boot.prjname", "0"), nullptr, 16); // Use hex base to allow non-decimal prjnums

    switch (prjname) {
        // Ovaltine
        case 0x21841: // ovaltine CN
            InitPropertySet("ro.boot.hardware.revision", "CN");
            break;
        case 0x21842: // ovaltine IN / EEA / NA
            switch (hw_region_id) {
                case 1:
                    InitPropertySet("ro.boot.hardware.revision", "IN");
                    break;
                case 2:
                    InitPropertySet("ro.boot.hardware.revision", "EU");
                    break;
                case 3:
                    InitPropertySet("ro.boot.hardware.revision", "NA");
                    break;
                default:
                    LOG(ERROR) << "Unexpected Ovaltine region: " << hw_region_id;
                    break;
            }
            break;

        // Senna
        case 0x22623: // senna_jr
        case 0x22624: // senna (150w)
        case 0x22625: // senna (240w)
            InitPropertySet("ro.boot.hardware.revision", "CN");
            break;
        case 0x226B2: // senna (240w) Global
            InitPropertySet("ro.boot.hardware.revision", "EU");
            break;

        // Udon
        case 0x22803: // udon CN
            InitPropertySet("ro.boot.hardware.revision", "CN");
            break;
        case 0x22881: // udon IN
            InitPropertySet("ro.boot.hardware.revision", "IN");
            break;

        default:
            LOG(ERROR) << "Unexpected prjname: " << prjname;
    }
}
