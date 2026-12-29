Last updated: 2026-12-07

# مكتبة pylnk3 للغة APL

مكتبة pylnk3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylnk3`.

## التثبيت

```
عمار مكتبة تحميل pylnk3
```

أو من داخل مشروعك:

```apl
استورد pylnk3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylnk3`، فلازم تكون متسطبة:

```
pip install pylnk3
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 75، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلنك_3_أعلام` | `pylnk3.Flags` | دالة |
| `بيلنك_3_أعلام_ضبط_أعلام` | `pylnk3.Flags.set_flags` | دالة |
| `بيلنك_3_إنشاء` | `pylnk3.create` | دالة |
| `بيلنك_3_اسيرت_لنك_سيجناتور` | `pylnk3.assert_lnk_signature` | دالة |
| `بيلنك_3_اقرأ_بيت` | `pylnk3.read_byte` | دالة |
| `بيلنك_3_اقرأ_داوبل` | `pylnk3.read_double` | دالة |
| `بيلنك_3_اقرأ_دوس_تاريخ_ووقت` | `pylnk3.read_dos_datetime` | دالة |
| `بيلنك_3_اقرأ_سيزيد_نص` | `pylnk3.read_sized_string` | دالة |
| `بيلنك_3_اقرأ_شورت` | `pylnk3.read_short` | دالة |
| `بيلنك_3_اقرأ_صحيح` | `pylnk3.read_int` | دالة |
| `بيلنك_3_اقرأ_كسترينج` | `pylnk3.read_cstring` | دالة |
| `بيلنك_3_اقرأ_كونيكود` | `pylnk3.read_cunicode` | دالة |
| `بيلنك_3_اكتب_بيت` | `pylnk3.write_byte` | دالة |
| `بيلنك_3_اكتب_داوبل` | `pylnk3.write_double` | دالة |
| `بيلنك_3_اكتب_دوس_تاريخ_ووقت` | `pylnk3.write_dos_datetime` | دالة |
| `بيلنك_3_اكتب_سيزيد_نص` | `pylnk3.write_sized_string` | دالة |
| `بيلنك_3_اكتب_شورت` | `pylnk3.write_short` | دالة |
| `بيلنك_3_اكتب_صحيح` | `pylnk3.write_int` | دالة |
| `بيلنك_3_اكتب_كسترينج` | `pylnk3.write_cstring` | دالة |
| `بيلنك_3_اكتب_كونيكود` | `pylnk3.write_cunicode` | دالة |
| `بيلنك_3_بادينج` | `pylnk3.padding` | دالة |
| `بيلنك_3_بارس` | `pylnk3.parse` | دالة |
| `بيلنك_3_بايتات_فروم_جويد` | `pylnk3.bytes_from_guid` | دالة |
| `بيلنك_3_بروبيرتي_ستور` | `pylnk3.PropertyStore` | دالة |
| `بيلنك_3_بروبيرتي_ستور_اقرأ` | `pylnk3.PropertyStore.read` | دالة |
| `بيلنك_3_بوت_بيتس` | `pylnk3.put_bits` | دالة |
| `بيلنك_3_بويلد_وب` | `pylnk3.build_uwp` | دالة |
| `بيلنك_3_تيبيد_بروبيرتي_قيمة` | `pylnk3.TypedPropertyValue` | دالة |
| `بيلنك_3_تيبيد_بروبيرتي_قيمة_ضبط_نص` | `pylnk3.TypedPropertyValue.set_string` | دالة |
| `بيلنك_3_جلب_بروب` | `pylnk3.get_prop` | دالة |
| `بيلنك_3_جلب_بيتس` | `pylnk3.get_bits` | دالة |
| `بيلنك_3_جويد_إلى_نص` | `pylnk3.guid_to_str` | دالة |
| `بيلنك_3_جويد_فروم_بايتات` | `pylnk3.guid_from_bytes` | دالة |
| `بيلنك_3_دريف_ينتري` | `pylnk3.DriveEntry` | دالة |
| `بيلنك_3_روت_ينتري` | `pylnk3.RootEntry` | دالة |
| `بيلنك_3_فروم_سيجمينت_قائمة` | `pylnk3.from_segment_list` | دالة |
| `بيلنك_3_فور_ملف` | `pylnk3.for_file` | دالة |
| `بيلنك_3_فورمات_استثناء` | `pylnk3.FormatException` | دالة |
| `بيلنك_3_كلي` | `pylnk3.cli` | دالة |
| `بيلنك_3_كونفيرت_وقت_إلى_نوافذ` | `pylnk3.convert_time_to_windows` | دالة |
| `بيلنك_3_كونفيرت_وقت_إلى_ونيكس` | `pylnk3.convert_time_to_unix` | دالة |
| `بيلنك_3_لنك` | `pylnk3.Lnk` | دالة |
| `بيلنك_3_لنك_اكتب` | `pylnk3.Lnk.write` | دالة |
| `بيلنك_3_لنك_ساف` | `pylnk3.Lnk.save` | دالة |
| `بيلنك_3_لنك_سبيسيفي_ريموت_لوكاتيون` | `pylnk3.Lnk.specify_remote_location` | دالة |
| `بيلنك_3_لنك_سبيسيفي_لوكال_لوكاتيون` | `pylnk3.Lnk.specify_local_location` | دالة |
| `بيلنك_3_لينك_تارجيت_ID_قائمة` | `pylnk3.LinkTargetIDList` | دالة |
| `بيلنك_3_لينك_تارجيت_ID_قائمة_جلب_مسار` | `pylnk3.LinkTargetIDList.get_path` | دالة |
| `بيلنك_3_لينك_معلومات` | `pylnk3.LinkInfo` | دالة |
| `بيلنك_3_لينك_معلومات_اكتب` | `pylnk3.LinkInfo.write` | دالة |
| `بيلنك_3_لينك_معلومات_ماك_مسار` | `pylnk3.LinkInfo.make_path` | دالة |
| `بيلنك_3_مسار_سيجمينت_ينتري` | `pylnk3.PathSegmentEntry` | دالة |
| `بيلنك_3_مسار_سيجمينت_ينتري_إنشاء_فور_مسار` | `pylnk3.PathSegmentEntry.create_for_path` | دالة |
| `بيلنك_3_مسار_ليفيلس` | `pylnk3.path_levels` | دالة |
| `بيلنك_3_موديفير_مفاتيح` | `pylnk3.ModifierKeys` | دالة |
| `بيلنك_3_ميسينج_ينفورماتيون_استثناء` | `pylnk3.MissingInformationException` | دالة |
| `بيلنك_3_هل_دريف` | `pylnk3.is_drive` | دالة |
| `بيلنك_3_هل_لنك` | `pylnk3.is_lnk` | دالة |
| `بيلنك_3_وب_سوب_بلوك` | `pylnk3.UwpSubBlock` | دالة |
| `بيلنك_3_وب_سيجمينت_ينتري` | `pylnk3.UwpSegmentEntry` | دالة |
| `بيلنك_3_وب_سيجمينت_ينتري_إنشاء` | `pylnk3.UwpSegmentEntry.create` | دالة |
| `بيلنك_3_وب_مين_بلوك` | `pylnk3.UwpMainBlock` | دالة |
| `بيلنك_3_يكسترا_بيانات` | `pylnk3.ExtraData` | دالة |
| `بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك` | `pylnk3.ExtraData_PropertyStoreDataBlock` | دالة |
| `بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك_اقرأ` | `pylnk3.ExtraData_PropertyStoreDataBlock.read` | دالة |
| `بيلنك_3_يكسترا_بيانات_بروبيرتي_ستور_بيانات_بلوك_بايتات` | `pylnk3.ExtraData_PropertyStoreDataBlock.bytes` | دالة |
| `بيلنك_3_يكسترا_بيانات_ونبارسيد` | `pylnk3.ExtraData_Unparsed` | دالة |
| `بيلنك_3_يكسترا_بيانات_ونبارسيد_بايتات` | `pylnk3.ExtraData_Unparsed.bytes` | دالة |
| `بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك` | `pylnk3.ExtraData_IconEnvironmentDataBlock` | دالة |
| `بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك_اقرأ` | `pylnk3.ExtraData_IconEnvironmentDataBlock.read` | دالة |
| `بيلنك_3_يكسترا_بيانات_يكون_ينفيرونمينت_بيانات_بلوك_بايتات` | `pylnk3.ExtraData_IconEnvironmentDataBlock.bytes` | دالة |
| `بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك` | `pylnk3.ExtraData_EnvironmentVariableDataBlock` | دالة |
| `بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك_اقرأ` | `pylnk3.ExtraData_EnvironmentVariableDataBlock.read` | دالة |
| `بيلنك_3_يكسترا_بيانات_ينفيرونمينت_فاريابل_بيانات_بلوك_بايتات` | `pylnk3.ExtraData_EnvironmentVariableDataBlock.bytes` | دالة |
| `بيلنك_3_ينفاليد_مفتاح_استثناء` | `pylnk3.InvalidKeyException` | دالة |
| `بيلنك_3_DRIVE_CDROM` | `pylnk3.DRIVE_CDROM` | ثابت |
| `بيلنك_3_DRIVE_FIXED` | `pylnk3.DRIVE_FIXED` | ثابت |
| `بيلنك_3_DRIVE_NO_ROOT_DIR` | `pylnk3.DRIVE_NO_ROOT_DIR` | ثابت |
| `بيلنك_3_DRIVE_رامديسك` | `pylnk3.DRIVE_RAMDISK` | ثابت |
| `بيلنك_3_DRIVE_ريموت` | `pylnk3.DRIVE_REMOTE` | ثابت |
| `بيلنك_3_DRIVE_ريموفابل` | `pylnk3.DRIVE_REMOVABLE` | ثابت |
| `بيلنك_3_DRIVE_ونكنون` | `pylnk3.DRIVE_UNKNOWN` | ثابت |
| `بيلنك_3_ROOT_MY_دوكومينتس` | `pylnk3.ROOT_MY_DOCUMENTS` | ثابت |
| `بيلنك_3_ROOT_MY_كومبوتير` | `pylnk3.ROOT_MY_COMPUTER` | ثابت |
| `بيلنك_3_ROOT_USER` | `pylnk3.ROOT_USER` | ثابت |
| `بيلنك_3_ROOT_UWP_APPS` | `pylnk3.ROOT_UWP_APPS` | ثابت |
| `بيلنك_3_ROOT_كونترول_PANEL` | `pylnk3.ROOT_CONTROL_PANEL` | ثابت |
| `بيلنك_3_ROOT_نيتورك_SHARE` | `pylnk3.ROOT_NETWORK_SHARE` | ثابت |
| `بيلنك_3_ROOT_نيتورك_بلاسيس` | `pylnk3.ROOT_NETWORK_PLACES` | ثابت |
| `بيلنك_3_ROOT_نيتورك_دومين` | `pylnk3.ROOT_NETWORK_DOMAIN` | ثابت |
| `بيلنك_3_ROOT_نيتورك_سيرفير` | `pylnk3.ROOT_NETWORK_SERVER` | ثابت |
| `بيلنك_3_ROOT_ينتيرنيت` | `pylnk3.ROOT_INTERNET` | ثابت |
| `بيلنك_3_TYPE_FILE` | `pylnk3.TYPE_FILE` | ثابت |
| `بيلنك_3_TYPE_فولدير` | `pylnk3.TYPE_FOLDER` | ثابت |
| `بيلنك_3_افتراضي_تشارسيت` | `pylnk3.DEFAULT_CHARSET` | ثابت |
| `بيلنك_3_ريسيكل_BIN` | `pylnk3.RECYCLE_BIN` | ثابت |
| `بيلنك_3_نافذة_ماكسيميزيد` | `pylnk3.WINDOW_MAXIMIZED` | ثابت |
| `بيلنك_3_نافذة_مينيميزيد` | `pylnk3.WINDOW_MINIMIZED` | ثابت |
| `بيلنك_3_نافذة_نورمال` | `pylnk3.WINDOW_NORMAL` | ثابت |
