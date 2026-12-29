Last updated: 2026-12-04

# مكتبة libarchive_c للغة APL

مكتبة libarchive للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libarchive`.

## التثبيت

```
عمار مكتبة تحميل libarchive_c
```

أو من داخل مشروعك:

```apl
استورد libarchive
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libarchive`، فلازم تكون متسطبة:

```
pip install libarchive-c
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 49، الثوابت: 49).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبارتشيف_استثناء_ارتشيف_خطأ` | `libarchive.exception.ArchiveError` | دالة |
| `ليبارتشيف_اقرأ_ارتشيف_اقرأ` | `libarchive.read.ArchiveRead` | دالة |
| `ليبارتشيف_اقرأ_تدفق_ريدير` | `libarchive.read.stream_reader` | دالة |
| `ليبارتشيف_اقرأ_جديد_ارتشيف_اقرأ` | `libarchive.read.new_archive_read` | دالة |
| `ليبارتشيف_اقرأ_فد_ريدير` | `libarchive.read.fd_reader` | دالة |
| `ليبارتشيف_اقرأ_كوستوم_ريدير` | `libarchive.read.custom_reader` | دالة |
| `ليبارتشيف_اقرأ_ملف_ريدير` | `libarchive.read.file_reader` | دالة |
| `ليبارتشيف_اقرأ_ميموري_ريدير` | `libarchive.read.memory_reader` | دالة |
| `ليبارتشيف_اكتب_ارتشيف_اكتب` | `libarchive.write.ArchiveWrite` | دالة |
| `ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_فيليس` | `libarchive.write.ArchiveWrite.add_files` | دالة |
| `ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ملف` | `libarchive.write.ArchiveWrite.add_file` | دالة |
| `ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ملف_فروم_ميموري` | `libarchive.write.ArchiveWrite.add_file_from_memory` | دالة |
| `ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ينتريس` | `libarchive.write.ArchiveWrite.add_entries` | دالة |
| `ليبارتشيف_اكتب_جديد_ارتشيف_اقرأ_ديسك` | `libarchive.write.new_archive_read_disk` | دالة |
| `ليبارتشيف_اكتب_جديد_ارتشيف_اكتب` | `libarchive.write.new_archive_write` | دالة |
| `ليبارتشيف_اكتب_فد_وريتير` | `libarchive.write.fd_writer` | دالة |
| `ليبارتشيف_اكتب_كوستوم_وريتير` | `libarchive.write.custom_writer` | دالة |
| `ليبارتشيف_اكتب_ملف_وريتير` | `libarchive.write.file_writer` | دالة |
| `ليبارتشيف_اكتب_ميموري_وريتير` | `libarchive.write.memory_writer` | دالة |
| `ليبارتشيف_في_ارتشيف_خطأ` | `libarchive.ffi.archive_error` | دالة |
| `ليبارتشيف_في_تشيك_صحيح` | `libarchive.ffi.check_int` | دالة |
| `ليبارتشيف_في_تشيك_نول` | `libarchive.ffi.check_null` | دالة |
| `ليبارتشيف_في_جلب_اقرأ_صفّي_فونكتيون` | `libarchive.ffi.get_read_filter_function` | دالة |
| `ليبارتشيف_في_جلب_اقرأ_فورمات_فونكتيون` | `libarchive.ffi.get_read_format_function` | دالة |
| `ليبارتشيف_في_جلب_اكتب_صفّي_فونكتيون` | `libarchive.ffi.get_write_filter_function` | دالة |
| `ليبارتشيف_في_جلب_اكتب_فورمات_فونكتيون` | `libarchive.ffi.get_write_format_function` | دالة |
| `ليبارتشيف_في_ديجيست_الجوريثم` | `libarchive.ffi.DigestAlgorithm` | دالة |
| `ليبارتشيف_في_في` | `libarchive.ffi.ffi` | دالة |
| `ليبارتشيف_يكستراكت_جديد_ارتشيف_اكتب_ديسك` | `libarchive.extract.new_archive_write_disk` | دالة |
| `ليبارتشيف_يكستراكت_يكستراكت_فد` | `libarchive.extract.extract_fd` | دالة |
| `ليبارتشيف_يكستراكت_يكستراكت_ملف` | `libarchive.extract.extract_file` | دالة |
| `ليبارتشيف_يكستراكت_يكستراكت_ميموري` | `libarchive.extract.extract_memory` | دالة |
| `ليبارتشيف_يكستراكت_يكستراكت_ينتريس` | `libarchive.extract.extract_entries` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري` | `libarchive.entry.ArchiveEntry` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_جلب_بلوكس` | `libarchive.entry.ArchiveEntry.get_blocks` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_جلب_ستوريد_ديجيست` | `libarchive.entry.ArchiveEntry.get_stored_digest` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_اتيم` | `libarchive.entry.ArchiveEntry.set_atime` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_بيرثتيم` | `libarchive.entry.ArchiveEntry.set_birthtime` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_ستوريد_ديجيست` | `libarchive.entry.ArchiveEntry.set_stored_digest` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_كتيم` | `libarchive.entry.ArchiveEntry.set_ctime` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_متيم` | `libarchive.entry.ArchiveEntry.set_mtime` | دالة |
| `ليبارتشيف_ينتري_ارتشيف_ينتري_موديفي` | `libarchive.entry.ArchiveEntry.modify` | دالة |
| `ليبارتشيف_ينتري_باسيد_ارتشيف_ينتري` | `libarchive.entry.PassedArchiveEntry` | دالة |
| `ليبارتشيف_ينتري_باسيد_ارتشيف_ينتري_جلب_بلوكس` | `libarchive.entry.PassedArchiveEntry.get_blocks` | دالة |
| `ليبارتشيف_ينتري_جديد_ارتشيف_ينتري` | `libarchive.entry.new_archive_entry` | دالة |
| `ليبارتشيف_ينتري_فورمات_وقت` | `libarchive.entry.format_time` | دالة |
| `ليبارتشيف_ينتري_كونسوميد_ارتشيف_ينتري` | `libarchive.entry.ConsumedArchiveEntry` | دالة |
| `ليبارتشيف_ينتري_كونسوميد_ارتشيف_ينتري_جلب_بلوكس` | `libarchive.entry.ConsumedArchiveEntry.get_blocks` | دالة |
| `ليبارتشيف_ينتري_ملف_نوع` | `libarchive.entry.FileType` | دالة |
| `ليبارتشيف_أعلام_ريديسك_HONOR_نودومب` | `libarchive.flags.READDISK_HONOR_NODUMP` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_MAC_كوبيفيل` | `libarchive.flags.READDISK_MAC_COPYFILE` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_NO_ACL` | `libarchive.flags.READDISK_NO_ACL` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_NO_XATTR` | `libarchive.flags.READDISK_NO_XATTR` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_NO_ترافيرس_ماونتس` | `libarchive.flags.READDISK_NO_TRAVERSE_MOUNTS` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_NO_فلاجس` | `libarchive.flags.READDISK_NO_FFLAGS` | ثابت |
| `ليبارتشيف_أعلام_ريديسك_ريستور_ATIME` | `libarchive.flags.READDISK_RESTORE_ATIME` | ثابت |
| `ليبارتشيف_اقرأ_ارتشيف_EOF` | `libarchive.read.ARCHIVE_EOF` | ثابت |
| `ليبارتشيف_اكتب_ارتشيف_EOF` | `libarchive.write.ARCHIVE_EOF` | ثابت |
| `ليبارتشيف_في_ارتشيف_EOF` | `libarchive.ffi.ARCHIVE_EOF` | ثابت |
| `ليبارتشيف_في_ارتشيف_FATAL` | `libarchive.ffi.ARCHIVE_FATAL` | ثابت |
| `ليبارتشيف_في_ارتشيف_OK` | `libarchive.ffi.ARCHIVE_OK` | ثابت |
| `ليبارتشيف_في_ارتشيف_RETRY` | `libarchive.ffi.ARCHIVE_RETRY` | ثابت |
| `ليبارتشيف_في_ارتشيف_WARN` | `libarchive.ffi.ARCHIVE_WARN` | ثابت |
| `ليبارتشيف_في_ارتشيف_فيليد` | `libarchive.ffi.ARCHIVE_FAILED` | ثابت |
| `ليبارتشيف_يكستراكت_ارتشيف_EOF` | `libarchive.extract.ARCHIVE_EOF` | ثابت |
| `ليبارتشيف_يكستراكت_بريفينت_يسكاب` | `libarchive.extract.PREVENT_ESCAPE` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_ACL` | `libarchive.extract.EXTRACT_ACL` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_CLEAR_نوتشانج_فلاجس` | `libarchive.extract.EXTRACT_CLEAR_NOCHANGE_FFLAGS` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_HFS_كومبريسيون_فورسيد` | `libarchive.extract.EXTRACT_HFS_COMPRESSION_FORCED` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_MAC_ميتاداتا` | `libarchive.extract.EXTRACT_MAC_METADATA` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_NO_HFS_كومبريسيون` | `libarchive.extract.EXTRACT_NO_HFS_COMPRESSION` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_NO_اوتودير` | `libarchive.extract.EXTRACT_NO_AUTODIR` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_NO_وفيروريت` | `libarchive.extract.EXTRACT_NO_OVERWRITE` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_NO_وفيروريت_NEWER` | `libarchive.extract.EXTRACT_NO_OVERWRITE_NEWER` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_OWNER` | `libarchive.extract.EXTRACT_OWNER` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_PERM` | `libarchive.extract.EXTRACT_PERM` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_TIME` | `libarchive.extract.EXTRACT_TIME` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_XATTR` | `libarchive.extract.EXTRACT_XATTR` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_سبارس` | `libarchive.extract.EXTRACT_SPARSE` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_سيكور_سيملينكس` | `libarchive.extract.EXTRACT_SECURE_SYMLINKS` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_سيكور_نوبسولوتيباثس` | `libarchive.extract.EXTRACT_SECURE_NOABSOLUTEPATHS` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_سيكور_نودوتدوت` | `libarchive.extract.EXTRACT_SECURE_NODOTDOT` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_فلاجس` | `libarchive.extract.EXTRACT_FFLAGS` | ثابت |
| `ليبارتشيف_يكستراكت_يكستراكت_ونلينك` | `libarchive.extract.EXTRACT_UNLINK` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFBLK` | `libarchive.entry.FileType.AE_IFBLK` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFCHR` | `libarchive.entry.FileType.AE_IFCHR` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFDIR` | `libarchive.entry.FileType.AE_IFDIR` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFIFO` | `libarchive.entry.FileType.AE_IFIFO` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFLNK` | `libarchive.entry.FileType.AE_IFLNK` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_IFREG` | `libarchive.entry.FileType.AE_IFREG` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_AE_يفسوك` | `libarchive.entry.FileType.AE_IFSOCK` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_BLOCK_ديفيك` | `libarchive.entry.FileType.BLOCK_DEVICE` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_CHAR_ديفيك` | `libarchive.entry.FileType.CHAR_DEVICE` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_NAMED_PIPE` | `libarchive.entry.FileType.NAMED_PIPE` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_ديريكتوري` | `libarchive.entry.FileType.DIRECTORY` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_ريجولار_FILE` | `libarchive.entry.FileType.REGULAR_FILE` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_سوكيت` | `libarchive.entry.FileType.SOCKET` | ثابت |
| `ليبارتشيف_ينتري_ملف_نوع_سيمبولينك_LINK` | `libarchive.entry.FileType.SYMBOLINK_LINK` | ثابت |
