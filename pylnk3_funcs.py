"""مولّد تلقائياً — مكتبة pylnk3 لـ APL.

مكتبة pylnk3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylnk3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLNK3_FUNCS = {
    "بيلنك_3_أعلام": "pylnk3.Flags",
    "بيلنك_3_أعلام_ضبط_أعلام": "pylnk3.Flags.set_flags",
    "بيلنك_3_إنشاء": "pylnk3.create",
    "بيلنك_3_اسيرت_لنك_سيجناتور": "pylnk3.assert_lnk_signature",
    "بيلنك_3_اقرأ_بيت": "pylnk3.read_byte",
    "بيلنك_3_اقرأ_داوبل": "pylnk3.read_double",
    "بيلنك_3_اقرأ_دوس_تاريخ_ووقت": "pylnk3.read_dos_datetime",
    "بيلنك_3_اقرأ_سيزيد_نص": "pylnk3.read_sized_string",
    "بيلنك_3_اقرأ_شورت": "pylnk3.read_short",
    "بيلنك_3_اقرأ_صحيح": "pylnk3.read_int",
    "بيلنك_3_اقرأ_كسترينج": "pylnk3.read_cstring",
    "بيلنك_3_اقرأ_كونيكود": "pylnk3.read_cunicode",
    "بيلنك_3_اكتب_بيت": "pylnk3.write_byte",
    "بيلنك_3_اكتب_داوبل": "pylnk3.write_double",
    "بيلنك_3_اكتب_دوس_تاريخ_ووقت": "pylnk3.write_dos_datetime",
    "بيلنك_3_اكتب_سيزيد_نص": "pylnk3.write_sized_string",
    "بيلنك_3_اكتب_شورت": "pylnk3.write_short",
    "بيلنك_3_اكتب_صحيح": "pylnk3.write_int",
    "بيلنك_3_اكتب_كسترينج": "pylnk3.write_cstring",
    "بيلنك_3_اكتب_كونيكود": "pylnk3.write_cunicode",
    "بيلنك_3_بادينج": "pylnk3.padding",
    "بيلنك_3_بارس": "pylnk3.parse",
    "بيلنك_3_بايتات_فروم_جويد": "pylnk3.bytes_from_guid",
    "بيلنك_3_بروبيرتي_ستور": "pylnk3.PropertyStore",
    "بيلنك_3_بروبيرتي_ستور_اقرأ": "pylnk3.PropertyStore.read",
    "بيلنك_3_بوت_بيتس": "pylnk3.put_bits",
    "بيلنك_3_بويلد_وب": "pylnk3.build_uwp",
    "بيلنك_3_تيبيد_بروبيرتي_قيمة": "pylnk3.TypedPropertyValue",
    "بيلنك_3_تيبيد_بروبيرتي_قيمة_ضبط_نص": "pylnk3.TypedPropertyValue.set_string",
    "بيلنك_3_جلب_بروب": "pylnk3.get_prop",
    "بيلنك_3_جلب_بيتس": "pylnk3.get_bits",
    "بيلنك_3_جويد_إلى_نص": "pylnk3.guid_to_str",
    "بيلنك_3_جويد_فروم_بايتات": "pylnk3.guid_from_bytes",
    "بيلنك_3_دريف_ينتري": "pylnk3.DriveEntry",
    "بيلنك_3_روت_ينتري": "pylnk3.RootEntry",
    "بيلنك_3_فروم_سيجمينت_قائمة": "pylnk3.from_segment_list",
    "بيلنك_3_فور_ملف": "pylnk3.for_file",
    "بيلنك_3_فورمات_استثناء": "pylnk3.FormatException",
    "بيلنك_3_كلي": "pylnk3.cli",
    "بيلنك_3_كونفيرت_وقت_إلى_نوافذ": "pylnk3.convert_time_to_windows",
    "بيلنك_3_كونفيرت_وقت_إلى_ونيكس": "pylnk3.convert_time_to_unix",
    "بيلنك_3_لنك": "pylnk3.Lnk",
    "بيلنك_3_لنك_اكتب": "pylnk3.Lnk.write",
    "بيلنك_3_لنك_ساف": "pylnk3.Lnk.save",
    "بيلنك_3_لنك_سبيسيفي_ريموت_لوكاتيون": "pylnk3.Lnk.specify_remote_location",
    "بيلنك_3_لنك_سبيسيفي_لوكال_لوكاتيون": "pylnk3.Lnk.specify_local_location",
    "بيلنك_3_لينك_تارجيت_ID_قائمة": "pylnk3.LinkTargetIDList",
    "بيلنك_3_لينك_تارجيت_ID_قائمة_جلب_مسار": "pylnk3.LinkTargetIDList.get_path",
    "بيلنك_3_لينك_معلومات": "pylnk3.LinkInfo",
    "بيلنك_3_لينك_معلومات_اكتب": "pylnk3.LinkInfo.write",
    "بيلنك_3_لينك_معلومات_ماك_مسار": "pylnk3.LinkInfo.make_path",
    "بيلنك_3_مسار_سيجمينت_ينتري": "pylnk3.PathSegmentEntry",
    "بيلنك_3_مسار_سيجمينت_ينتري_إنشاء_فور_مسار": "pylnk3.PathSegmentEntry.create_for_path",
    "بيلنك_3_مسار_ليفيلس": "pylnk3.path_levels",
    "بيلنك_3_موديفير_مفاتيح": "pylnk3.ModifierKeys",
    "بيلنك_3_ميسينج_ينفورماتيون_استثناء": "pylnk3.MissingInformationException",
    "بيلنك_3_هل_دريف": "pylnk3.is_drive",
    "بيلنك_3_هل_لنك": "pylnk3.is_lnk",
    "بيلنك_3_وب_سوب_بلوك": "pylnk3.UwpSubBlock",
    "بيلنك_3_وب_سيجمينت_ينتري": "pylnk3.UwpSegmentEntry",
    "بيلنك_3_وب_سيجمينت_ينتري_إنشاء": "pylnk3.UwpSegmentEntry.create",
    "بيلنك_3_وب_مين_بلوك": "pylnk3.UwpMainBlock",
    "بيلنك_3_يكسترا_بيانات": "pylnk3.ExtraData",
    "بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك": "pylnk3.ExtraData_PropertyStoreDataBlock",
    "بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك_اقرأ": "pylnk3.ExtraData_PropertyStoreDataBlock.read",
    "بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك_بايتات": "pylnk3.ExtraData_PropertyStoreDataBlock.bytes",
    "بيلنك_3_يكسترا_بيانات_ونبارسيد": "pylnk3.ExtraData_Unparsed",
    "بيلنك_3_يكسترا_بيانات_ونبارسيد_بايتات": "pylnk3.ExtraData_Unparsed.bytes",
    "بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك": "pylnk3.ExtraData_IconEnvironmentDataBlock",
    "بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك_اقرأ": "pylnk3.ExtraData_IconEnvironmentDataBlock.read",
    "بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك_بايتات": "pylnk3.ExtraData_IconEnvironmentDataBlock.bytes",
    "بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك": "pylnk3.ExtraData_EnvironmentVariableDataBlock",
    "بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك_اقرأ": "pylnk3.ExtraData_EnvironmentVariableDataBlock.read",
    "بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك_بايتات": "pylnk3.ExtraData_EnvironmentVariableDataBlock.bytes",
    "بيلنك_3_ينفاليد_مفتاح_استثناء": "pylnk3.InvalidKeyException",
}

PYLNK3_CONSTS = {
    "بيلنك_3_DRIVE_CDROM": "pylnk3.DRIVE_CDROM",
    "بيلنك_3_DRIVE_FIXED": "pylnk3.DRIVE_FIXED",
    "بيلنك_3_DRIVE_NO_ROOT_DIR": "pylnk3.DRIVE_NO_ROOT_DIR",
    "بيلنك_3_DRIVE_رامديسك": "pylnk3.DRIVE_RAMDISK",
    "بيلنك_3_DRIVE_ريموت": "pylnk3.DRIVE_REMOTE",
    "بيلنك_3_DRIVE_ريموفابل": "pylnk3.DRIVE_REMOVABLE",
    "بيلنك_3_DRIVE_ونكنون": "pylnk3.DRIVE_UNKNOWN",
    "بيلنك_3_ROOT_MY_دوكومينتس": "pylnk3.ROOT_MY_DOCUMENTS",
    "بيلنك_3_ROOT_MY_كومبوتير": "pylnk3.ROOT_MY_COMPUTER",
    "بيلنك_3_ROOT_USER": "pylnk3.ROOT_USER",
    "بيلنك_3_ROOT_UWP_APPS": "pylnk3.ROOT_UWP_APPS",
    "بيلنك_3_ROOT_كونترول_PANEL": "pylnk3.ROOT_CONTROL_PANEL",
    "بيلنك_3_ROOT_نيتورك_SHARE": "pylnk3.ROOT_NETWORK_SHARE",
    "بيلنك_3_ROOT_نيتورك_بلاسيس": "pylnk3.ROOT_NETWORK_PLACES",
    "بيلنك_3_ROOT_نيتورك_دومين": "pylnk3.ROOT_NETWORK_DOMAIN",
    "بيلنك_3_ROOT_نيتورك_سيرفير": "pylnk3.ROOT_NETWORK_SERVER",
    "بيلنك_3_ROOT_ينتيرنيت": "pylnk3.ROOT_INTERNET",
    "بيلنك_3_TYPE_FILE": "pylnk3.TYPE_FILE",
    "بيلنك_3_TYPE_فولدير": "pylnk3.TYPE_FOLDER",
    "بيلنك_3_افتراضي_تشارسيت": "pylnk3.DEFAULT_CHARSET",
    "بيلنك_3_ريسيكل_BIN": "pylnk3.RECYCLE_BIN",
    "بيلنك_3_نافذة_ماكسيميزيد": "pylnk3.WINDOW_MAXIMIZED",
    "بيلنك_3_نافذة_مينيميزيد": "pylnk3.WINDOW_MINIMIZED",
    "بيلنك_3_نافذة_نورمال": "pylnk3.WINDOW_NORMAL",
}

IMPORT_MODULES = ['pylnk3']
IMPORT_CHECK = r"(?<![\w.])(?:pylnk3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLNK3_HELP = [
    "# pylnk3 - مكتبة pylnk3 للغة APL",
]

_PYLNK3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylnk3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLNK3_CONSTS:
        return PYLNK3_CONSTS[word]
    if word in PYLNK3_FUNCS:
        return PYLNK3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLNK3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLNK3_TOKEN.sub(_pylnk3_replace, text)
