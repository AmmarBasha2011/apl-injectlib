"""مولّد تلقائياً — مكتبة injectlib لـ APL.

مكتبة injectlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية injectlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INJECTLIB_FUNCS = {
    "إنجكت_ليب_ابي_سينجليتون": "injectlib.api.Singleton",
    "إنجكت_ليب_ابي_كونيكتيون_ماناجير": "injectlib.api.ConnectionManager",
    "إنجكت_ليب_ابي_كونيكتيون_ماناجير_استدعاء_اكتيون": "injectlib.api.ConnectionManager.call_action",
    "إنجكت_ليب_ابي_كونيكتيون_ماناجير_ريجيستير_باكيند": "injectlib.api.ConnectionManager.register_backend",
    "إنجكت_ليب_ابي_ينجيكتيد_أساس_خطأ": "injectlib.api.InjectedBaseError",
    "إنجكت_ليب_ابي_ينجيكتيد_رونتيم_خطأ": "injectlib.api.InjectedRuntimeError",
    "إنجكت_ليب_ابي_ينجيكتيد_نوت_فاوند_خطأ": "injectlib.api.InjectedNotFoundError",
    "إنجكت_ليب_ابي_ينجيكتيد_ونسوبورتيد_اكتيون_خطأ": "injectlib.api.InjectedUnsupportedActionError",
    "إنجكت_ليب_تشانيل_بيب": "injectlib.channel.Pipe",
    "إنجكت_ليب_تشانيل_بيب_أغلق": "injectlib.channel.Pipe.close",
    "إنجكت_ليب_تشانيل_بيب_ترانساكت": "injectlib.channel.Pipe.transact",
    "إنجكت_ليب_تشانيل_بيب_كونيكت": "injectlib.channel.Pipe.connect",
    "إنجكت_ليب_تشانيل_ينجيكتيد_بروكين_بيب_خطأ": "injectlib.channel.InjectedBrokenPipeError",
    "إنجكت_ليب_كفونكس_اقرأ_تارجيت": "injectlib.cfuncs.read_target",
    "إنجكت_ليب_كفونكس_اكتب_تارجيت": "injectlib.cfuncs.write_target",
    "إنجكت_ليب_كفونكس_بتراك_اتاتش": "injectlib.cfuncs.ptrace_attach",
    "إنجكت_ليب_كفونكس_بتراك_جيتريجس": "injectlib.cfuncs.ptrace_getregs",
    "إنجكت_ليب_كفونكس_بتراك_ديتاتش": "injectlib.cfuncs.ptrace_detach",
    "إنجكت_ليب_كفونكس_بتراك_سيتريجس": "injectlib.cfuncs.ptrace_setregs",
    "إنجكت_ليب_كفونكس_بتراك_كونتينوي": "injectlib.cfuncs.ptrace_continue",
    "إنجكت_ليب_كفونكس_ريموت_سيمبول_ادريس": "injectlib.cfuncs.remote_symbol_address",
    "إنجكت_ليب_كفونكس_لوكال_مودول_فور_ادريس": "injectlib.cfuncs.local_module_for_address",
    "إنجكت_ليب_كفونكس_مودول_أساس_فروم_مابس": "injectlib.cfuncs.module_base_from_maps",
    "إنجكت_ليب_كفونكس_وسير_ريجس_ستروكت": "injectlib.cfuncs.UserRegsStruct",
    "إنجكت_ليب_لينوكس_ينجيكتور_لينوكس_ينجيكتور": "injectlib.linux_injector.LinuxInjector",
}

INJECTLIB_CONSTS = {
    "إنجكت_ليب_ابي_NOT_FOUND": "injectlib.api.NOT_FOUND",
    "إنجكت_ليب_ابي_OK": "injectlib.api.OK",
    "إنجكت_ليب_ابي_PARSE_ERROR": "injectlib.api.PARSE_ERROR",
    "إنجكت_ليب_ابي_رونتيم_ERROR": "injectlib.api.RUNTIME_ERROR",
    "إنجكت_ليب_ابي_ميسينج_PARAM": "injectlib.api.MISSING_PARAM",
    "إنجكت_ليب_ابي_ونسوبورتيد_TYPE": "injectlib.api.UNSUPPORTED_TYPE",
    "إنجكت_ليب_ابي_ونسوبورتيد_اكتيون": "injectlib.api.UNSUPPORTED_ACTION",
    "إنجكت_ليب_ابي_ينفاليد_VALUE": "injectlib.api.INVALID_VALUE",
    "إنجكت_ليب_كفونكس_RTLD_NOW": "injectlib.cfuncs.RTLD_NOW",
    "إنجكت_ليب_كفونكس_RTLD_جلوبال": "injectlib.cfuncs.RTLD_GLOBAL",
    "إنجكت_ليب_كفونكس_بتراك_CONT": "injectlib.cfuncs.PTRACE_CONT",
    "إنجكت_ليب_كفونكس_بتراك_اتاتش_2": "injectlib.cfuncs.PTRACE_ATTACH",
    "إنجكت_ليب_كفونكس_بتراك_بوكيداتا": "injectlib.cfuncs.PTRACE_POKEDATA",
    "إنجكت_ليب_كفونكس_بتراك_بيكداتا": "injectlib.cfuncs.PTRACE_PEEKDATA",
    "إنجكت_ليب_كفونكس_بتراك_جيتريجس_2": "injectlib.cfuncs.PTRACE_GETREGS",
    "إنجكت_ليب_كفونكس_بتراك_ديتاتش_2": "injectlib.cfuncs.PTRACE_DETACH",
    "إنجكت_ليب_كفونكس_بتراك_سيتريجس_2": "injectlib.cfuncs.PTRACE_SETREGS",
    "إنجكت_ليب_كفونكس_سيجتراب": "injectlib.cfuncs.SIGTRAP",
}

IMPORT_MODULES = ['injectlib', 'injectlib.api', 'injectlib.cfuncs', 'injectlib.channel', 'injectlib.linux_injector']
IMPORT_CHECK = r"(?<![\w.])(?:injectlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INJECTLIB_HELP = [
    "# injectlib - مكتبة injectlib للغة APL",
]

_INJECTLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _injectlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INJECTLIB_CONSTS:
        return INJECTLIB_CONSTS[word]
    if word in INJECTLIB_FUNCS:
        return INJECTLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INJECTLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INJECTLIB_TOKEN.sub(_injectlib_replace, text)
