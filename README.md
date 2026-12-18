# مكتبة injectlib للغة APL

مكتبة injectlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `injectlib`.

## التثبيت

```
عمار مكتبة تحميل injectlib
```

أو من داخل مشروعك:

```apl
استورد injectlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `injectlib`، فلازم تكون متسطبة:

```
pip install injectlib
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 25، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إنجكت_ليب_ابي_سينجليتون` | `injectlib.api.Singleton` | دالة |
| `إنجكت_ليب_ابي_كونيكتيون_ماناجير` | `injectlib.api.ConnectionManager` | دالة |
| `إنجكت_ليب_ابي_كونيكتيون_ماناجير_استدعاء_اكتيون` | `injectlib.api.ConnectionManager.call_action` | دالة |
| `إنجكت_ليب_ابي_كونيكتيون_ماناجير_ريجيستير_باكيند` | `injectlib.api.ConnectionManager.register_backend` | دالة |
| `إنجكت_ليب_ابي_ينجيكتيد_أساس_خطأ` | `injectlib.api.InjectedBaseError` | دالة |
| `إنجكت_ليب_ابي_ينجيكتيد_رونتيم_خطأ` | `injectlib.api.InjectedRuntimeError` | دالة |
| `إنجكت_ليب_ابي_ينجيكتيد_نوت_فاوند_خطأ` | `injectlib.api.InjectedNotFoundError` | دالة |
| `إنجكت_ليب_ابي_ينجيكتيد_ونسوبورتيد_اكتيون_خطأ` | `injectlib.api.InjectedUnsupportedActionError` | دالة |
| `إنجكت_ليب_تشانيل_بيب` | `injectlib.channel.Pipe` | دالة |
| `إنجكت_ليب_تشانيل_بيب_أغلق` | `injectlib.channel.Pipe.close` | دالة |
| `إنجكت_ليب_تشانيل_بيب_ترانساكت` | `injectlib.channel.Pipe.transact` | دالة |
| `إنجكت_ليب_تشانيل_بيب_كونيكت` | `injectlib.channel.Pipe.connect` | دالة |
| `إنجكت_ليب_تشانيل_ينجيكتيد_بروكين_بيب_خطأ` | `injectlib.channel.InjectedBrokenPipeError` | دالة |
| `إنجكت_ليب_كفونكس_اقرأ_تارجيت` | `injectlib.cfuncs.read_target` | دالة |
| `إنجكت_ليب_كفونكس_اكتب_تارجيت` | `injectlib.cfuncs.write_target` | دالة |
| `إنجكت_ليب_كفونكس_بتراك_اتاتش` | `injectlib.cfuncs.ptrace_attach` | دالة |
| `إنجكت_ليب_كفونكس_بتراك_جيتريجس` | `injectlib.cfuncs.ptrace_getregs` | دالة |
| `إنجكت_ليب_كفونكس_بتراك_ديتاتش` | `injectlib.cfuncs.ptrace_detach` | دالة |
| `إنجكت_ليب_كفونكس_بتراك_سيتريجس` | `injectlib.cfuncs.ptrace_setregs` | دالة |
| `إنجكت_ليب_كفونكس_بتراك_كونتينوي` | `injectlib.cfuncs.ptrace_continue` | دالة |
| `إنجكت_ليب_كفونكس_ريموت_سيمبول_ادريس` | `injectlib.cfuncs.remote_symbol_address` | دالة |
| `إنجكت_ليب_كفونكس_لوكال_مودول_فور_ادريس` | `injectlib.cfuncs.local_module_for_address` | دالة |
| `إنجكت_ليب_كفونكس_مودول_أساس_فروم_مابس` | `injectlib.cfuncs.module_base_from_maps` | دالة |
| `إنجكت_ليب_كفونكس_وسير_ريجس_ستروكت` | `injectlib.cfuncs.UserRegsStruct` | دالة |
| `إنجكت_ليب_لينوكس_ينجيكتور_لينوكس_ينجيكتور` | `injectlib.linux_injector.LinuxInjector` | دالة |
| `إنجكت_ليب_ابي_NOT_FOUND` | `injectlib.api.NOT_FOUND` | ثابت |
| `إنجكت_ليب_ابي_OK` | `injectlib.api.OK` | ثابت |
| `إنجكت_ليب_ابي_PARSE_ERROR` | `injectlib.api.PARSE_ERROR` | ثابت |
| `إنجكت_ليب_ابي_رونتيم_ERROR` | `injectlib.api.RUNTIME_ERROR` | ثابت |
| `إنجكت_ليب_ابي_ميسينج_PARAM` | `injectlib.api.MISSING_PARAM` | ثابت |
| `إنجكت_ليب_ابي_ونسوبورتيد_TYPE` | `injectlib.api.UNSUPPORTED_TYPE` | ثابت |
| `إنجكت_ليب_ابي_ونسوبورتيد_اكتيون` | `injectlib.api.UNSUPPORTED_ACTION` | ثابت |
| `إنجكت_ليب_ابي_ينفاليد_VALUE` | `injectlib.api.INVALID_VALUE` | ثابت |
| `إنجكت_ليب_كفونكس_RTLD_NOW` | `injectlib.cfuncs.RTLD_NOW` | ثابت |
| `إنجكت_ليب_كفونكس_RTLD_جلوبال` | `injectlib.cfuncs.RTLD_GLOBAL` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_CONT` | `injectlib.cfuncs.PTRACE_CONT` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_اتاتش_2` | `injectlib.cfuncs.PTRACE_ATTACH` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_بوكيداتا` | `injectlib.cfuncs.PTRACE_POKEDATA` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_بيكداتا` | `injectlib.cfuncs.PTRACE_PEEKDATA` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_جيتريجس_2` | `injectlib.cfuncs.PTRACE_GETREGS` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_ديتاتش_2` | `injectlib.cfuncs.PTRACE_DETACH` | ثابت |
| `إنجكت_ليب_كفونكس_بتراك_سيتريجس_2` | `injectlib.cfuncs.PTRACE_SETREGS` | ثابت |
| `إنجكت_ليب_كفونكس_سيجتراب` | `injectlib.cfuncs.SIGTRAP` | ثابت |
