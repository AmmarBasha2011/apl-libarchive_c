"""مولّد تلقائياً — مكتبة libarchive_c لـ APL.

مكتبة libarchive للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libarchive، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBARCHIVE_C_FUNCS = {
    "ليبارتشيف_استثناء_ارتشيف_خطأ": "libarchive.exception.ArchiveError",
    "ليبارتشيف_اقرأ_ارتشيف_اقرأ": "libarchive.read.ArchiveRead",
    "ليبارتشيف_اقرأ_تدفق_ريدير": "libarchive.read.stream_reader",
    "ليبارتشيف_اقرأ_جديد_ارتشيف_اقرأ": "libarchive.read.new_archive_read",
    "ليبارتشيف_اقرأ_فد_ريدير": "libarchive.read.fd_reader",
    "ليبارتشيف_اقرأ_كوستوم_ريدير": "libarchive.read.custom_reader",
    "ليبارتشيف_اقرأ_ملف_ريدير": "libarchive.read.file_reader",
    "ليبارتشيف_اقرأ_ميموري_ريدير": "libarchive.read.memory_reader",
    "ليبارتشيف_اكتب_ارتشيف_اكتب": "libarchive.write.ArchiveWrite",
    "ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_فيليس": "libarchive.write.ArchiveWrite.add_files",
    "ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ملف": "libarchive.write.ArchiveWrite.add_file",
    "ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ملف_فروم_ميموري": "libarchive.write.ArchiveWrite.add_file_from_memory",
    "ليبارتشيف_اكتب_ارتشيف_اكتب_أضف_ينتريس": "libarchive.write.ArchiveWrite.add_entries",
    "ليبارتشيف_اكتب_جديد_ارتشيف_اقرأ_ديسك": "libarchive.write.new_archive_read_disk",
    "ليبارتشيف_اكتب_جديد_ارتشيف_اكتب": "libarchive.write.new_archive_write",
    "ليبارتشيف_اكتب_فد_وريتير": "libarchive.write.fd_writer",
    "ليبارتشيف_اكتب_كوستوم_وريتير": "libarchive.write.custom_writer",
    "ليبارتشيف_اكتب_ملف_وريتير": "libarchive.write.file_writer",
    "ليبارتشيف_اكتب_ميموري_وريتير": "libarchive.write.memory_writer",
    "ليبارتشيف_في_ارتشيف_خطأ": "libarchive.ffi.archive_error",
    "ليبارتشيف_في_تشيك_صحيح": "libarchive.ffi.check_int",
    "ليبارتشيف_في_تشيك_نول": "libarchive.ffi.check_null",
    "ليبارتشيف_في_جلب_اقرأ_صفّي_فونكتيون": "libarchive.ffi.get_read_filter_function",
    "ليبارتشيف_في_جلب_اقرأ_فورمات_فونكتيون": "libarchive.ffi.get_read_format_function",
    "ليبارتشيف_في_جلب_اكتب_صفّي_فونكتيون": "libarchive.ffi.get_write_filter_function",
    "ليبارتشيف_في_جلب_اكتب_فورمات_فونكتيون": "libarchive.ffi.get_write_format_function",
    "ليبارتشيف_في_ديجيست_الجوريثم": "libarchive.ffi.DigestAlgorithm",
    "ليبارتشيف_في_في": "libarchive.ffi.ffi",
    "ليبارتشيف_يكستراكت_جديد_ارتشيف_اكتب_ديسك": "libarchive.extract.new_archive_write_disk",
    "ليبارتشيف_يكستراكت_يكستراكت_فد": "libarchive.extract.extract_fd",
    "ليبارتشيف_يكستراكت_يكستراكت_ملف": "libarchive.extract.extract_file",
    "ليبارتشيف_يكستراكت_يكستراكت_ميموري": "libarchive.extract.extract_memory",
    "ليبارتشيف_يكستراكت_يكستراكت_ينتريس": "libarchive.extract.extract_entries",
    "ليبارتشيف_ينتري_ارتشيف_ينتري": "libarchive.entry.ArchiveEntry",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_جلب_بلوكس": "libarchive.entry.ArchiveEntry.get_blocks",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_جلب_ستوريد_ديجيست": "libarchive.entry.ArchiveEntry.get_stored_digest",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_اتيم": "libarchive.entry.ArchiveEntry.set_atime",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_بيرثتيم": "libarchive.entry.ArchiveEntry.set_birthtime",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_ستوريد_ديجيست": "libarchive.entry.ArchiveEntry.set_stored_digest",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_كتيم": "libarchive.entry.ArchiveEntry.set_ctime",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_ضبط_متيم": "libarchive.entry.ArchiveEntry.set_mtime",
    "ليبارتشيف_ينتري_ارتشيف_ينتري_موديفي": "libarchive.entry.ArchiveEntry.modify",
    "ليبارتشيف_ينتري_باسيد_ارتشيف_ينتري": "libarchive.entry.PassedArchiveEntry",
    "ليبارتشيف_ينتري_باسيد_ارتشيف_ينتري_جلب_بلوكس": "libarchive.entry.PassedArchiveEntry.get_blocks",
    "ليبارتشيف_ينتري_جديد_ارتشيف_ينتري": "libarchive.entry.new_archive_entry",
    "ليبارتشيف_ينتري_فورمات_وقت": "libarchive.entry.format_time",
    "ليبارتشيف_ينتري_كونسوميد_ارتشيف_ينتري": "libarchive.entry.ConsumedArchiveEntry",
    "ليبارتشيف_ينتري_كونسوميد_ارتشيف_ينتري_جلب_بلوكس": "libarchive.entry.ConsumedArchiveEntry.get_blocks",
    "ليبارتشيف_ينتري_ملف_نوع": "libarchive.entry.FileType",
}

LIBARCHIVE_C_CONSTS = {
    "ليبارتشيف_أعلام_ريديسك_HONOR_نودومب": "libarchive.flags.READDISK_HONOR_NODUMP",
    "ليبارتشيف_أعلام_ريديسك_MAC_كوبيفيل": "libarchive.flags.READDISK_MAC_COPYFILE",
    "ليبارتشيف_أعلام_ريديسك_NO_ACL": "libarchive.flags.READDISK_NO_ACL",
    "ليبارتشيف_أعلام_ريديسك_NO_XATTR": "libarchive.flags.READDISK_NO_XATTR",
    "ليبارتشيف_أعلام_ريديسك_NO_ترافيرس_ماونتس": "libarchive.flags.READDISK_NO_TRAVERSE_MOUNTS",
    "ليبارتشيف_أعلام_ريديسك_NO_فلاجس": "libarchive.flags.READDISK_NO_FFLAGS",
    "ليبارتشيف_أعلام_ريديسك_ريستور_ATIME": "libarchive.flags.READDISK_RESTORE_ATIME",
    "ليبارتشيف_اقرأ_ارتشيف_EOF": "libarchive.read.ARCHIVE_EOF",
    "ليبارتشيف_اكتب_ارتشيف_EOF": "libarchive.write.ARCHIVE_EOF",
    "ليبارتشيف_في_ارتشيف_EOF": "libarchive.ffi.ARCHIVE_EOF",
    "ليبارتشيف_في_ارتشيف_FATAL": "libarchive.ffi.ARCHIVE_FATAL",
    "ليبارتشيف_في_ارتشيف_OK": "libarchive.ffi.ARCHIVE_OK",
    "ليبارتشيف_في_ارتشيف_RETRY": "libarchive.ffi.ARCHIVE_RETRY",
    "ليبارتشيف_في_ارتشيف_WARN": "libarchive.ffi.ARCHIVE_WARN",
    "ليبارتشيف_في_ارتشيف_فيليد": "libarchive.ffi.ARCHIVE_FAILED",
    "ليبارتشيف_يكستراكت_ارتشيف_EOF": "libarchive.extract.ARCHIVE_EOF",
    "ليبارتشيف_يكستراكت_بريفينت_يسكاب": "libarchive.extract.PREVENT_ESCAPE",
    "ليبارتشيف_يكستراكت_يكستراكت_ACL": "libarchive.extract.EXTRACT_ACL",
    "ليبارتشيف_يكستراكت_يكستراكت_CLEAR_نوتشانج_فلاجس": "libarchive.extract.EXTRACT_CLEAR_NOCHANGE_FFLAGS",
    "ليبارتشيف_يكستراكت_يكستراكت_HFS_كومبريسيون_فورسيد": "libarchive.extract.EXTRACT_HFS_COMPRESSION_FORCED",
    "ليبارتشيف_يكستراكت_يكستراكت_MAC_ميتاداتا": "libarchive.extract.EXTRACT_MAC_METADATA",
    "ليبارتشيف_يكستراكت_يكستراكت_NO_HFS_كومبريسيون": "libarchive.extract.EXTRACT_NO_HFS_COMPRESSION",
    "ليبارتشيف_يكستراكت_يكستراكت_NO_اوتودير": "libarchive.extract.EXTRACT_NO_AUTODIR",
    "ليبارتشيف_يكستراكت_يكستراكت_NO_وفيروريت": "libarchive.extract.EXTRACT_NO_OVERWRITE",
    "ليبارتشيف_يكستراكت_يكستراكت_NO_وفيروريت_NEWER": "libarchive.extract.EXTRACT_NO_OVERWRITE_NEWER",
    "ليبارتشيف_يكستراكت_يكستراكت_OWNER": "libarchive.extract.EXTRACT_OWNER",
    "ليبارتشيف_يكستراكت_يكستراكت_PERM": "libarchive.extract.EXTRACT_PERM",
    "ليبارتشيف_يكستراكت_يكستراكت_TIME": "libarchive.extract.EXTRACT_TIME",
    "ليبارتشيف_يكستراكت_يكستراكت_XATTR": "libarchive.extract.EXTRACT_XATTR",
    "ليبارتشيف_يكستراكت_يكستراكت_سبارس": "libarchive.extract.EXTRACT_SPARSE",
    "ليبارتشيف_يكستراكت_يكستراكت_سيكور_سيملينكس": "libarchive.extract.EXTRACT_SECURE_SYMLINKS",
    "ليبارتشيف_يكستراكت_يكستراكت_سيكور_نوبسولوتيباثس": "libarchive.extract.EXTRACT_SECURE_NOABSOLUTEPATHS",
    "ليبارتشيف_يكستراكت_يكستراكت_سيكور_نودوتدوت": "libarchive.extract.EXTRACT_SECURE_NODOTDOT",
    "ليبارتشيف_يكستراكت_يكستراكت_فلاجس": "libarchive.extract.EXTRACT_FFLAGS",
    "ليبارتشيف_يكستراكت_يكستراكت_ونلينك": "libarchive.extract.EXTRACT_UNLINK",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFBLK": "libarchive.entry.FileType.AE_IFBLK",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFCHR": "libarchive.entry.FileType.AE_IFCHR",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFDIR": "libarchive.entry.FileType.AE_IFDIR",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFIFO": "libarchive.entry.FileType.AE_IFIFO",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFLNK": "libarchive.entry.FileType.AE_IFLNK",
    "ليبارتشيف_ينتري_ملف_نوع_AE_IFREG": "libarchive.entry.FileType.AE_IFREG",
    "ليبارتشيف_ينتري_ملف_نوع_AE_يفسوك": "libarchive.entry.FileType.AE_IFSOCK",
    "ليبارتشيف_ينتري_ملف_نوع_BLOCK_ديفيك": "libarchive.entry.FileType.BLOCK_DEVICE",
    "ليبارتشيف_ينتري_ملف_نوع_CHAR_ديفيك": "libarchive.entry.FileType.CHAR_DEVICE",
    "ليبارتشيف_ينتري_ملف_نوع_NAMED_PIPE": "libarchive.entry.FileType.NAMED_PIPE",
    "ليبارتشيف_ينتري_ملف_نوع_ديريكتوري": "libarchive.entry.FileType.DIRECTORY",
    "ليبارتشيف_ينتري_ملف_نوع_ريجولار_FILE": "libarchive.entry.FileType.REGULAR_FILE",
    "ليبارتشيف_ينتري_ملف_نوع_سوكيت": "libarchive.entry.FileType.SOCKET",
    "ليبارتشيف_ينتري_ملف_نوع_سيمبولينك_LINK": "libarchive.entry.FileType.SYMBOLINK_LINK",
}

IMPORT_MODULES = ['libarchive', 'libarchive.entry', 'libarchive.exception', 'libarchive.extract', 'libarchive.ffi', 'libarchive.flags', 'libarchive.read', 'libarchive.write']
IMPORT_CHECK = r"(?<![\w.])(?:libarchive)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBARCHIVE_C_HELP = [
    "# libarchive_c - مكتبة libarchive للغة APL",
]

_LIBARCHIVE_C_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libarchive_c_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBARCHIVE_C_CONSTS:
        return LIBARCHIVE_C_CONSTS[word]
    if word in LIBARCHIVE_C_FUNCS:
        return LIBARCHIVE_C_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBARCHIVE_C_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBARCHIVE_C_TOKEN.sub(_libarchive_c_replace, text)
