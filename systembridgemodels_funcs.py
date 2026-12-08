"""مولّد تلقائياً — مكتبة systembridgemodels لـ APL.

مكتبة systembridgemodels للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية systembridgemodels، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYSTEMBRIDGEMODELS_FUNCS = {
    "سيستيمبريدجيموديلس_افتح_مسار_افتح_مسار": "systembridgemodels.open_path.OpenPath",
    "سيستيمبريدجيموديلس_افتح_ورل_افتح_ورل": "systembridgemodels.open_url.OpenUrl",
    "سيستيمبريدجيموديلس_اكتيون_اكتيون": "systembridgemodels.action.Action",
    "سيستيمبريدجيموديلس_حدّث_حدّث": "systembridgemodels.update.Update",
    "سيستيمبريدجيموديلس_ريسبونس_ريسبونس": "systembridgemodels.response.Response",
    "سيستيمبريدجيموديلس_ريكويست_ريكويست": "systembridgemodels.request.Request",
    "سيستيمبريدجيموديلس_سيتينجس_جينيرات_توكين": "systembridgemodels.settings.generate_token",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_API_ينوم": "systembridgemodels.settings.SettingAPIEnum",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_ديريكتوري": "systembridgemodels.settings.SettingDirectory",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_ديريكتوري_ينوم": "systembridgemodels.settings.SettingDirectoryEnum",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_ميديا_ينوم": "systembridgemodels.settings.SettingMediaEnum",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_هوتكي": "systembridgemodels.settings.SettingHotkey",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_هوتكي_ينوم": "systembridgemodels.settings.SettingHotkeyEnum",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينج_ينوم": "systembridgemodels.settings.SettingEnum",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينجس": "systembridgemodels.settings.Settings",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينجس_API": "systembridgemodels.settings.SettingsAPI",
    "سيستيمبريدجيموديلس_سيتينجس_سيتينجس_ميديا": "systembridgemodels.settings.SettingsMedia",
    "سيستيمبريدجيموديلس_كونست_موديل": "systembridgemodels.const.Model",
    "سيستيمبريدجيموديلس_كيبورد_مفتاح_كيبورد_مفتاح": "systembridgemodels.keyboard_key.KeyboardKey",
    "سيستيمبريدجيموديلس_كيبورد_نص_كيبورد_نص": "systembridgemodels.keyboard_text.KeyboardText",
    "سيستيمبريدجيموديلس_مودوليس_باتيري_باتيري": "systembridgemodels.modules.battery.Battery",
    "سيستيمبريدجيموديلس_مودوليس_بروسيسيس_بروسيس": "systembridgemodels.modules.processes.Process",
    "سيستيمبريدجيموديلس_مودوليس_جبوس_GPU": "systembridgemodels.modules.gpus.GPU",
    "سيستيمبريدجيموديلس_مودوليس_جلب_بيانات": "systembridgemodels.modules.GetData",
    "سيستيمبريدجيموديلس_مودوليس_ديسبليس_ديسبلي": "systembridgemodels.modules.displays.Display",
    "سيستيمبريدجيموديلس_مودوليس_ديسكس_ديسك": "systembridgemodels.modules.disks.Disk",
    "سيستيمبريدجيموديلس_مودوليس_ديسكس_ديسك_IO_كاونتيرس": "systembridgemodels.modules.disks.DiskIOCounters",
    "سيستيمبريدجيموديلس_مودوليس_ديسكس_ديسك_قسّم": "systembridgemodels.modules.disks.DiskPartition",
    "سيستيمبريدجيموديلس_مودوليس_ديسكس_ديسك_وساج": "systembridgemodels.modules.disks.DiskUsage",
    "سيستيمبريدجيموديلس_مودوليس_ديسكس_ديسكس": "systembridgemodels.modules.disks.Disks",
    "سيستيمبريدجيموديلس_مودوليس_ريجيستير_بيانات_ليستينير": "systembridgemodels.modules.RegisterDataListener",
    "سيستيمبريدجيموديلس_مودوليس_سيستيم_سيستيم": "systembridgemodels.modules.system.System",
    "سيستيمبريدجيموديلس_مودوليس_سيستيم_سيستيم_وسير": "systembridgemodels.modules.system.SystemUser",
    "سيستيمبريدجيموديلس_مودوليس_سيستيم_شغّل_نمط": "systembridgemodels.modules.system.RunMode",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس": "systembridgemodels.modules.sensors.Sensors",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نفيديا": "systembridgemodels.modules.sensors.SensorsNVIDIA",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نفيديا_تشيبسيت": "systembridgemodels.modules.sensors.SensorsNVIDIAChipset",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نفيديا_دريفير": "systembridgemodels.modules.sensors.SensorsNVIDIADriver",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نفيديا_ديسبلي": "systembridgemodels.modules.sensors.SensorsNVIDIADisplay",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نفيدياجبو": "systembridgemodels.modules.sensors.SensorsNVIDIAGPU",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نوافذ": "systembridgemodels.modules.sensors.SensorsWindows",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نوافذ_سينسور": "systembridgemodels.modules.sensors.SensorsWindowsSensor",
    "سيستيمبريدجيموديلس_مودوليس_سينسورس_سينسورس_نوافذ_هاردوار": "systembridgemodels.modules.sensors.SensorsWindowsHardware",
    "سيستيمبريدجيموديلس_مودوليس_كبو_CPU": "systembridgemodels.modules.cpu.CPU",
    "سيستيمبريدجيموديلس_مودوليس_كبو_CPU_إحصاءات": "systembridgemodels.modules.cpu.CPUStats",
    "سيستيمبريدجيموديلس_مودوليس_كبو_CPU_تيميس": "systembridgemodels.modules.cpu.CPUTimes",
    "سيستيمبريدجيموديلس_مودوليس_كبو_CPU_فريكوينسي": "systembridgemodels.modules.cpu.CPUFrequency",
    "سيستيمبريدجيموديلس_مودوليس_كبو_بير_CPU": "systembridgemodels.modules.cpu.PerCPU",
    "سيستيمبريدجيموديلس_مودوليس_مودول": "systembridgemodels.modules.Module",
    "سيستيمبريدجيموديلس_مودوليس_مودوليس_بيانات": "systembridgemodels.modules.ModulesData",
    "سيستيمبريدجيموديلس_مودوليس_ميديا_ميديا": "systembridgemodels.modules.media.Media",
    "سيستيمبريدجيموديلس_مودوليس_ميموري_ميموري": "systembridgemodels.modules.memory.Memory",
    "سيستيمبريدجيموديلس_مودوليس_ميموري_ميموري_سواب": "systembridgemodels.modules.memory.MemorySwap",
    "سيستيمبريدجيموديلس_مودوليس_ميموري_ميموري_فيرتوال": "systembridgemodels.modules.memory.MemoryVirtual",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتورك": "systembridgemodels.modules.networks.Network",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتورك_IO": "systembridgemodels.modules.networks.NetworkIO",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتورك_إحصاءات": "systembridgemodels.modules.networks.NetworkStats",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتورك_ادريس": "systembridgemodels.modules.networks.NetworkAddress",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتورك_كونيكتيون": "systembridgemodels.modules.networks.NetworkConnection",
    "سيستيمبريدجيموديلس_مودوليس_نيتوركس_نيتوركس": "systembridgemodels.modules.networks.Networks",
    "سيستيمبريدجيموديلس_ميديا_بلي_ميديا_بلي": "systembridgemodels.media_play.MediaPlay",
    "سيستيمبريدجيموديلس_ميديا_جلب_فيليس_ميديا_جلب_فيليس": "systembridgemodels.media_get_files.MediaGetFiles",
    "سيستيمبريدجيموديلس_ميديا_جلب_ملف_ميديا_جلب_ملف": "systembridgemodels.media_get_file.MediaGetFile",
    "سيستيمبريدجيموديلس_ميديا_ديريكتوريس_ميديا_ديريكتوري": "systembridgemodels.media_directories.MediaDirectory",
    "سيستيمبريدجيموديلس_ميديا_فيليس_ميديا_فيليس": "systembridgemodels.media_files.MediaFiles",
    "سيستيمبريدجيموديلس_ميديا_فيليس_ميديا_ملف": "systembridgemodels.media_files.MediaFile",
    "سيستيمبريدجيموديلس_ميديا_كونترول_ميديا_اكتيون": "systembridgemodels.media_control.MediaAction",
    "سيستيمبريدجيموديلس_ميديا_كونترول_ميديا_كونترول": "systembridgemodels.media_control.MediaControl",
    "سيستيمبريدجيموديلس_نوتيفيكاتيون_اكتيون": "systembridgemodels.notification.Action",
    "سيستيمبريدجيموديلس_نوتيفيكاتيون_اوديو": "systembridgemodels.notification.Audio",
    "سيستيمبريدجيموديلس_نوتيفيكاتيون_نوتيفيكاتيون": "systembridgemodels.notification.Notification",
    "سيستيمبريدجيموديلس_هيلبيرس_صفّي_ونيكسبيكتيد_فيلدس": "systembridgemodels.helpers.filter_unexpected_fields",
}

SYSTEMBRIDGEMODELS_CONSTS = {
    "سيستيمبريدجيموديلس_كونست_موديل_CPU": "systembridgemodels.const.Model.CPU",
    "سيستيمبريدجيموديلس_كونست_موديل_DATA": "systembridgemodels.const.Model.DATA",
    "سيستيمبريدجيموديلس_كونست_موديل_DISKS": "systembridgemodels.const.Model.DISKS",
    "سيستيمبريدجيموديلس_كونست_موديل_GPUS": "systembridgemodels.const.Model.GPUS",
    "سيستيمبريدجيموديلس_كونست_موديل_MEDIA": "systembridgemodels.const.Model.MEDIA",
    "سيستيمبريدجيموديلس_كونست_موديل_MEDIA_FILE": "systembridgemodels.const.Model.MEDIA_FILE",
    "سيستيمبريدجيموديلس_كونست_موديل_MEDIA_FILES": "systembridgemodels.const.Model.MEDIA_FILES",
    "سيستيمبريدجيموديلس_كونست_موديل_MEDIA_ديريكتوريس": "systembridgemodels.const.Model.MEDIA_DIRECTORIES",
    "سيستيمبريدجيموديلس_كونست_موديل_OPEN_PATH": "systembridgemodels.const.Model.OPEN_PATH",
    "سيستيمبريدجيموديلس_كونست_موديل_OPEN_URL": "systembridgemodels.const.Model.OPEN_URL",
    "سيستيمبريدجيموديلس_كونست_موديل_باتيري": "systembridgemodels.const.Model.BATTERY",
    "سيستيمبريدجيموديلس_كونست_موديل_بروسيسيس": "systembridgemodels.const.Model.PROCESSES",
    "سيستيمبريدجيموديلس_كونست_موديل_ديسبليس": "systembridgemodels.const.Model.DISPLAYS",
    "سيستيمبريدجيموديلس_كونست_موديل_ريسبونس": "systembridgemodels.const.Model.RESPONSE",
    "سيستيمبريدجيموديلس_كونست_موديل_سيتينجس": "systembridgemodels.const.Model.SETTINGS",
    "سيستيمبريدجيموديلس_كونست_موديل_سيستيم": "systembridgemodels.const.Model.SYSTEM",
    "سيستيمبريدجيموديلس_كونست_موديل_سيكريتس": "systembridgemodels.const.Model.SECRETS",
    "سيستيمبريدجيموديلس_كونست_موديل_سينسورس": "systembridgemodels.const.Model.SENSORS",
    "سيستيمبريدجيموديلس_كونست_موديل_كيبورد_KEY": "systembridgemodels.const.Model.KEYBOARD_KEY",
    "سيستيمبريدجيموديلس_كونست_موديل_كيبورد_TEXT": "systembridgemodels.const.Model.KEYBOARD_TEXT",
    "سيستيمبريدجيموديلس_كونست_موديل_ميموري": "systembridgemodels.const.Model.MEMORY",
    "سيستيمبريدجيموديلس_كونست_موديل_نوتيفيكاتيون": "systembridgemodels.const.Model.NOTIFICATION",
    "سيستيمبريدجيموديلس_كونست_موديل_نيتوركس": "systembridgemodels.const.Model.NETWORKS",
    "سيستيمبريدجيموديلس_مودوليس_سيستيم_شغّل_نمط_بيثون": "systembridgemodels.modules.system.RunMode.PYTHON",
    "سيستيمبريدجيموديلس_مودوليس_سيستيم_شغّل_نمط_ستاندالون": "systembridgemodels.modules.system.RunMode.STANDALONE",
    "سيستيمبريدجيموديلس_مودوليس_مودول_CPU": "systembridgemodels.modules.Module.CPU",
    "سيستيمبريدجيموديلس_مودوليس_مودول_DISKS": "systembridgemodels.modules.Module.DISKS",
    "سيستيمبريدجيموديلس_مودوليس_مودول_GPUS": "systembridgemodels.modules.Module.GPUS",
    "سيستيمبريدجيموديلس_مودوليس_مودول_MEDIA": "systembridgemodels.modules.Module.MEDIA",
    "سيستيمبريدجيموديلس_مودوليس_مودول_باتيري": "systembridgemodels.modules.Module.BATTERY",
    "سيستيمبريدجيموديلس_مودوليس_مودول_بروسيسيس": "systembridgemodels.modules.Module.PROCESSES",
    "سيستيمبريدجيموديلس_مودوليس_مودول_ديسبليس": "systembridgemodels.modules.Module.DISPLAYS",
    "سيستيمبريدجيموديلس_مودوليس_مودول_سيستيم": "systembridgemodels.modules.Module.SYSTEM",
    "سيستيمبريدجيموديلس_مودوليس_مودول_سينسورس": "systembridgemodels.modules.Module.SENSORS",
    "سيستيمبريدجيموديلس_مودوليس_مودول_ميموري": "systembridgemodels.modules.Module.MEMORY",
    "سيستيمبريدجيموديلس_مودوليس_مودول_نيتوركس": "systembridgemodels.modules.Module.NETWORKS",
}

IMPORT_MODULES = ['systembridgemodels', 'systembridgemodels.action', 'systembridgemodels.const', 'systembridgemodels.helpers', 'systembridgemodels.keyboard_key', 'systembridgemodels.keyboard_text', 'systembridgemodels.media_control', 'systembridgemodels.media_directories', 'systembridgemodels.media_files', 'systembridgemodels.media_get_file', 'systembridgemodels.media_get_files', 'systembridgemodels.media_play', 'systembridgemodels.modules', 'systembridgemodels.modules.battery', 'systembridgemodels.modules.cpu', 'systembridgemodels.modules.disks', 'systembridgemodels.modules.displays', 'systembridgemodels.modules.gpus', 'systembridgemodels.modules.media', 'systembridgemodels.modules.memory', 'systembridgemodels.modules.networks', 'systembridgemodels.modules.processes', 'systembridgemodels.modules.sensors', 'systembridgemodels.modules.system', 'systembridgemodels.notification', 'systembridgemodels.open_path', 'systembridgemodels.open_url', 'systembridgemodels.request', 'systembridgemodels.response', 'systembridgemodels.settings', 'systembridgemodels.update']
IMPORT_CHECK = r"(?<![\w.])(?:systembridgemodels)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYSTEMBRIDGEMODELS_HELP = [
    "# systembridgemodels - مكتبة systembridgemodels للغة APL",
]

_SYSTEMBRIDGEMODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _systembridgemodels_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYSTEMBRIDGEMODELS_CONSTS:
        return SYSTEMBRIDGEMODELS_CONSTS[word]
    if word in SYSTEMBRIDGEMODELS_FUNCS:
        return SYSTEMBRIDGEMODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYSTEMBRIDGEMODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYSTEMBRIDGEMODELS_TOKEN.sub(_systembridgemodels_replace, text)
