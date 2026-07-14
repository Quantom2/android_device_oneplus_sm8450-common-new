#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/oneplus/sm8450-common',
    'hardware/oplus',
    'hardware/qcom-caf/sm8450',
    'hardware/qcom-caf/wlan',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/dataservices',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'vendor.qti.diaghal@1.0',
        'vendor.qti.hardware.dpmservice@1.0',
        'vendor.qti.hardware.qccsyshal@1.0',
        'vendor.qti.hardware.qccsyshal@1.1',
        'vendor.qti.hardware.qccsyshal@1.2',
        'vendor.qti.hardware.qccvndhal@1.0',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
        'vendor.qti.imsrtpservice@3.1',
    ): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    (
        'vendor/lib64/libdpps.so',
        'vendor/lib64/liblearningmodule.so',
        'vendor/lib64/libsnapdragoncolor-manager.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    'odm/bin/hw/vendor.oplus.hardware.biometrics.face@1.0-service': blob_fixup()
        .replace_needed('vendor.oplus.hardware.commondcs-V1-ndk_platform.so', 'vendor.oplus.hardware.commondcs-V1-ndk.so')
        .replace_needed('vendor.oplus.hardware.osense.client-V1-ndk_platform.so', 'vendor.oplus.hardware.osense.client-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.face-V1-ndk_platform.so', 'android.hardware.biometrics.face-V1-ndk.so')
        .replace_needed('android.hardware.biometrics.common-V1-ndk_platform.so', 'android.hardware.biometrics.common-V1-ndk.so'),
    'odm/bin/hw/vendor.oplus.hardware.charger-V11-service': blob_fixup()
        .replace_needed('vendor.oplus.hardware.charger-V11-ndk_platform.so', 'vendor.oplus.hardware.charger-V11-ndk.so')
        .replace_needed('vendor.oplus.hardware.osense.client-V1-ndk_platform.so', 'vendor.oplus.hardware.osense.client-V1-ndk.so')
        .add_needed('libbase_shim.so'),
    (
        'odm/bin/commcenterd',
        'odm/lib64/libdmtp.so',
        'odm/lib64/libdmtpclient.so',
    ): blob_fixup()
        .replace_needed('vendor.oplus.hardware.communicationcenter-V2-ndk_platform.so', 'vendor.oplus.hardware.communicationcenter-V2-ndk.so'),
    'vendor/lib64/libqcrilNr.so': blob_fixup()
        .replace_needed('vendor.oplus.hardware.appradioaidl-V1-ndk_platform.so', 'vendor.oplus.hardware.appradioaidl-V1-ndk.so')
        .replace_needed('vendor.oplus.hardware.communicationcenter-V1-ndk_platform.so', 'vendor.oplus.hardware.communicationcenter-V2-ndk.so')
        .replace_needed('vendor.oplus.hardware.ims-V1-ndk_platform.so', 'vendor.oplus.hardware.ims-V1-ndk.so')
        .replace_needed('vendor.oplus.hardware.radio-V2-ndk_platform.so', 'vendor.oplus.hardware.radio-V2-ndk.so'),
    (
        'vendor/etc/media_cape/video_system_specs.json',
        'vendor/etc/media_taro/video_system_specs.json',
        'vendor/etc/media_ukee/video_system_specs.json',
    ): blob_fixup()
        .regex_replace(
            '"max_retry_alloc_output_timeout": 10000,',
            '"max_retry_alloc_output_timeout": 0,',
        ),
    'product/etc/sysconfig/com.android.hotwordenrollment.common.util.xml': blob_fixup()
        .regex_replace('/my_product', '/product'),
    'system/framework/WfdCommon.jar': blob_fixup()
        .apktool_patch('blob-patches/WfdCommon.patch'),
    'system_ext/bin/horae': blob_fixup()
        .replace_needed('libprotobuf-cpp-lite.so', 'libprotobuf-cpp-lite-21.7.so'),
    'system_ext/etc/seccomp_policy/tcmd.policy': blob_fixup()
        .add_line_if_missing('lseek: 1'),
    'system_ext/lib64/libwfdservice.so': blob_fixup()
        .replace_needed('android.media.audio.common.types-V4-cpp.so', 'android.media.audio.common.types-V5-cpp.so'),
    'system_ext/lib64/vendor.qti.hardware.qccsyshal@1.2-halimpl.so': blob_fixup()
        .replace_needed('libprotobuf-cpp-full.so', 'libprotobuf-cpp-full-21.7.so'),
    ('vendor/bin/hw/android.hardware.gnss-aidl-service-qti', 'vendor/lib64/hw/android.hardware.gnss-aidl-impl-qti.so'): blob_fixup()
        .replace_needed('android.hardware.gnss-V1-ndk_platform.so', 'android.hardware.gnss-V1-ndk.so'),
    ('vendor/bin/hw/android.hardware.security.keymint-service-qti', 'vendor/lib64/libqtikeymint.so'): blob_fixup()
        .replace_needed('android.hardware.security.keymint-V1-ndk_platform.so', 'android.hardware.security.keymint-V1-ndk.so')
        .replace_needed('android.hardware.security.secureclock-V1-ndk_platform.so', 'android.hardware.security.secureclock-V1-ndk.so')
        .replace_needed('android.hardware.security.sharedsecret-V1-ndk_platform.so', 'android.hardware.security.sharedsecret-V1-ndk.so')
        .add_needed('android.hardware.security.rkp-V1-ndk.so'),
    (
        'vendor/etc/media_codecs_cape.xml',
        'vendor/etc/media_codecs_taro.xml',
        'vendor/etc/media_codecs_ukee.xml',
    ): blob_fixup()
        .regex_replace('.*media_codecs_(google_audio|google_c2|google_telephony|google_video|vendor_audio).*\n', ''),
    'vendor/lib64/libqcodec2_core.so': blob_fixup()
        .add_needed('libcodec2_shim.so'),
    ('vendor/lib64/libqcrilNr.so', 'vendor/lib64/libril-db.so'): blob_fixup()
        .binary_regex_replace(rb'persist\.vendor\.radio\.poweron_opt', rb'persist.vendor.radio.poweron_ign'),
    'vendor/lib64/vendor.libdpmframework.so': blob_fixup()
        .add_needed('libhidlbase_shim.so'),
    'odm/lib64/libosenseaidlhalclient.so': blob_fixup()
        .replace_needed('vendor.oplus.hardware.osense.client-V1-ndk_platform.so', 'vendor.oplus.hardware.osense.client-V1-ndk.so'),
    ('odm/lib64/libqti-radio-service.so', 'odm/lib64/libradio-service.so', 'odm/lib64/libsubsys-service.so'): blob_fixup()
        .replace_needed('vendor.oplus.hardware.subsys-V5-ndk_platform.so', 'vendor.oplus.hardware.subsys-V5-ndk.so')
        .replace_needed('vendor.oplus.hardware.subsys_radio-V9-ndk_platform.so', 'vendor.oplus.hardware.subsys_radio-V9-ndk.so'),
    'odm/lib64/libsecurity_event_dcs_vnd.so': blob_fixup()
        .replace_needed('vendor.oplus.hardware.commondcs-V1-ndk_platform.so', 'vendor.oplus.hardware.commondcs-V1-ndk.so'),
    ('odm/lib64/libGaiaClient_vnd.so', 'odm/lib64/libolc_vnd.so'): blob_fixup()
        .replace_needed('vendor.oplus.hardware.olc2-V1-ndk_platform.so', 'vendor.oplus.hardware.olc2-V1-ndk.so'),
    'odm/bin/hw/vendor.oplus.hardware.biometrics.fingerprintpay@1.0-service': blob_fixup()
        .replace_needed('vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk_platform.so', 'vendor.oplus.hardware.biometrics.fingerprintpay-V1-ndk.so'),
    'odm/etc/izat.conf': blob_fixup()
        .regex_replace(r'(?m)(^PROCESS_NAME=lowi-server\r?\n(?:(?!PROCESS_NAME=).*\n)*?PROCESS_STATE=)DISABLED(?=\r?$)', r'\1ENABLED'),
}  # fmt: skip

module = ExtractUtilsModule(
    'sm8450-common',
    'oneplus',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
