"""مولّد تلقائياً — مكتبة pywatchman لـ APL.

مكتبة pywatchman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywatchman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWATCHMAN_FUNCS = {
    "بيواتشمان_BSE_رف_1_ونسوبورتيد": "pywatchman.BSERv1Unsupported",
    "بيواتشمان_CLI_بروسيس_ترانسبورت": "pywatchman.CLIProcessTransport",
    "بيواتشمان_CLI_بروسيس_ترانسبورت_أغلق": "pywatchman.CLIProcessTransport.close",
    "بيواتشمان_CLI_بروسيس_ترانسبورت_اقرأ_بايتات": "pywatchman.CLIProcessTransport.readBytes",
    "بيواتشمان_CLI_بروسيس_ترانسبورت_اكتب": "pywatchman.CLIProcessTransport.write",
    "بيواتشمان_بسير_2_ويث_فالباك_كوديك": "pywatchman.Bser2WithFallbackCodec",
    "بيواتشمان_بسير_2_ويث_فالباك_كوديك_ريسيف": "pywatchman.Bser2WithFallbackCodec.receive",
    "بيواتشمان_بسير_2_ويث_فالباك_كوديك_سيند": "pywatchman.Bser2WithFallbackCodec.send",
    "بيواتشمان_بسير_بدو_طول": "pywatchman.bser.pdu_len",
    "بيواتشمان_بسير_بدو_معلومات": "pywatchman.bser.pdu_info",
    "بيواتشمان_بسير_حمّل": "pywatchman.bser.load",
    "بيواتشمان_بسير_دومبس": "pywatchman.bser.dumps",
    "بيواتشمان_بسير_كوديك": "pywatchman.BserCodec",
    "بيواتشمان_بسير_كوديك_ريسيف": "pywatchman.BserCodec.receive",
    "بيواتشمان_بسير_كوديك_سيند": "pywatchman.BserCodec.send",
    "بيواتشمان_بسير_لودس": "pywatchman.bser.loads",
    "بيواتشمان_بيبسير_بدو_طول": "pywatchman.pybser.pdu_len",
    "بيواتشمان_بيبسير_بدو_معلومات": "pywatchman.pybser.pdu_info",
    "بيواتشمان_بيبسير_بونسير": "pywatchman.pybser.Bunser",
    "بيواتشمان_بيبسير_بونسير_لودس_ريكورسيف": "pywatchman.pybser.Bunser.loads_recursive",
    "بيواتشمان_بيبسير_بونسير_ونسير_اري": "pywatchman.pybser.Bunser.unser_array",
    "بيواتشمان_بيبسير_بونسير_ونسير_بيتيسترينج": "pywatchman.pybser.Bunser.unser_bytestring",
    "بيواتشمان_بيبسير_بونسير_ونسير_تيمبلات": "pywatchman.pybser.Bunser.unser_template",
    "بيواتشمان_بيبسير_بونسير_ونسير_صحيح": "pywatchman.pybser.Bunser.unser_int",
    "بيواتشمان_بيبسير_بونسير_ونسير_وبجيكت": "pywatchman.pybser.Bunser.unser_object",
    "بيواتشمان_بيبسير_بونسير_ونسير_وتف_8_نص": "pywatchman.pybser.Bunser.unser_utf8_string",
    "بيواتشمان_بيبسير_توبيتيس": "pywatchman.pybser.tobytes",
    "بيواتشمان_بيبسير_حمّل": "pywatchman.pybser.load",
    "بيواتشمان_بيبسير_دومبس": "pywatchman.pybser.dumps",
    "بيواتشمان_بيبسير_لودس": "pywatchman.pybser.loads",
    "بيواتشمان_ترانسبورت": "pywatchman.Transport",
    "بيواتشمان_ترانسبورت_أغلق": "pywatchman.Transport.close",
    "بيواتشمان_ترانسبورت_اقرأ_بايتات": "pywatchman.Transport.readBytes",
    "بيواتشمان_ترانسبورت_اقرأ_سطر": "pywatchman.Transport.readLine",
    "بيواتشمان_ترانسبورت_اكتب": "pywatchman.Transport.write",
    "بيواتشمان_ترانسبورت_ضبط_مهلة": "pywatchman.Transport.setTimeout",
    "بيواتشمان_تكب_سوكيت_ترانسبورت": "pywatchman.TcpSocketTransport",
    "بيواتشمان_جسون_كوديك": "pywatchman.JsonCodec",
    "بيواتشمان_جسون_كوديك_ريسيف": "pywatchman.JsonCodec.receive",
    "بيواتشمان_جسون_كوديك_سيند": "pywatchman.JsonCodec.send",
    "بيواتشمان_حمّل_حمّل": "pywatchman.load.load",
    "بيواتشمان_سجل": "pywatchman.log",
    "بيواتشمان_سوك_مسار": "pywatchman.SockPath",
    "بيواتشمان_سوك_مسار_ليجاسي_سوكباث": "pywatchman.SockPath.legacy_sockpath",
    "بيواتشمان_سوكيت_ترانسبورت": "pywatchman.SocketTransport",
    "بيواتشمان_سوكيت_ترانسبورت_أغلق": "pywatchman.SocketTransport.close",
    "بيواتشمان_سوكيت_ترانسبورت_اقرأ_بايتات": "pywatchman.SocketTransport.readBytes",
    "بيواتشمان_سوكيت_ترانسبورت_اكتب": "pywatchman.SocketTransport.write",
    "بيواتشمان_سوكيت_ترانسبورت_ضبط_مهلة": "pywatchman.SocketTransport.setTimeout",
    "بيواتشمان_سوكيت_كونيكت_خطأ": "pywatchman.SocketConnectError",
    "بيواتشمان_سوكيت_مهلة": "pywatchman.SocketTimeout",
    "بيواتشمان_كابابيليتيس_بارس_فيرسيون": "pywatchman.capabilities.parse_version",
    "بيواتشمان_كابابيليتيس_تشيك": "pywatchman.capabilities.check",
    "بيواتشمان_كابابيليتيس_سينثيسيز": "pywatchman.capabilities.synthesize",
    "بيواتشمان_كلينت": "pywatchman.client",
    "بيواتشمان_كلينت_أغلق": "pywatchman.client.close",
    "بيواتشمان_كلينت_جلب_سجل": "pywatchman.client.getLog",
    "بيواتشمان_كلينت_جلب_سوبسكريبتيون": "pywatchman.client.getSubscription",
    "بيواتشمان_كلينت_ريسيف": "pywatchman.client.receive",
    "بيواتشمان_كلينت_ضبط_مهلة": "pywatchman.client.setTimeout",
    "بيواتشمان_كلينت_قائمة_كابابيليتيس": "pywatchman.client.listCapabilities",
    "بيواتشمان_كلينت_كابابيليتي_تشيك": "pywatchman.client.capabilityCheck",
    "بيواتشمان_كلينت_كويري": "pywatchman.client.query",
    "بيواتشمان_كلينت_هل_ونيلاتيرال_ريسبونس": "pywatchman.client.isUnilateralResponse",
    "بيواتشمان_كوديك": "pywatchman.Codec",
    "بيواتشمان_كوديك_ريسيف": "pywatchman.Codec.receive",
    "بيواتشمان_كوديك_سيند": "pywatchman.Codec.send",
    "بيواتشمان_كوديك_ضبط_مهلة": "pywatchman.Codec.setTimeout",
    "بيواتشمان_كوماند_خطأ": "pywatchman.CommandError",
    "بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت": "pywatchman.WindowsNamedPipeTransport",
    "بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_أغلق": "pywatchman.WindowsNamedPipeTransport.close",
    "بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_اقرأ_بايتات": "pywatchman.WindowsNamedPipeTransport.readBytes",
    "بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_اكتب": "pywatchman.WindowsNamedPipeTransport.write",
    "بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_ضبط_مهلة": "pywatchman.WindowsNamedPipeTransport.setTimeout",
    "بيواتشمان_نوافذ_ونيكس_سوكيت_ترانسبورت": "pywatchman.WindowsUnixSocketTransport",
    "بيواتشمان_هل_ناميد_بيب_مسار": "pywatchman.is_named_pipe_path",
    "بيواتشمان_واتشمان_انتظار_سوبسكريبتيون": "pywatchman.watchman_wait.Subscription",
    "بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_بدء": "pywatchman.watchman_wait.Subscription.start",
    "بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_فورمات_فيلد": "pywatchman.watchman_wait.Subscription.formatField",
    "بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_يميت": "pywatchman.watchman_wait.Subscription.emit",
    "بيواتشمان_واتشمان_انتظار_فيلدليست": "pywatchman.watchman_wait.fieldlist",
    "بيواتشمان_واتشمان_انتظار_مين": "pywatchman.watchman_wait.main",
    "بيواتشمان_واتشمان_خطأ": "pywatchman.WatchmanError",
    "بيواتشمان_واتشمان_خطأ_ضبط_كوماند": "pywatchman.WatchmanError.setCommand",
    "بيواتشمان_واتشمان_دياج_باسثرو": "pywatchman.watchman_diag.passthru",
    "بيواتشمان_واتشمان_دياج_بروسيس_معلومات": "pywatchman.watchman_diag.ProcessInfo",
    "بيواتشمان_واتشمان_دياج_بروسيس_معلومات_بروكنام": "pywatchman.watchman_diag.ProcessInfo.procname",
    "بيواتشمان_واتشمان_دياج_برينت_تابل": "pywatchman.watchman_diag.print_table",
    "بيواتشمان_واتشمان_دياج_برينت_ستاتوس": "pywatchman.watchman_diag.print_status",
    "بيواتشمان_واتشمان_دياج_كروس_تشيك_واتش": "pywatchman.watchman_diag.cross_check_watch",
    "بيواتشمان_واتشمان_دياج_كوليكت_حالة_معلومات": "pywatchman.watchman_diag.collect_state_info",
    "بيواتشمان_واتشمان_دياج_كوليكت_واتش_معلومات": "pywatchman.watchman_diag.collect_watch_info",
    "بيواتشمان_واتشمان_دياج_مين": "pywatchman.watchman_diag.main",
    "بيواتشمان_واتشمان_دياج_هل_يدين": "pywatchman.watchman_diag.is_eden",
    "بيواتشمان_واتشمان_دياج_والك_روت": "pywatchman.watchman_diag.walk_root",
    "بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات": "pywatchman.watchman_diag.InotifyInfo",
    "بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_اقرأ_فدينفو": "pywatchman.watchman_diag.InotifyInfo.read_fdinfo",
    "بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_بارسيفدينفو": "pywatchman.watchman_diag.InotifyInfo.parsefdinfo",
    "بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_بروكنام": "pywatchman.watchman_diag.InotifyInfo.procname",
    "بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_جلب_واتشيس": "pywatchman.watchman_diag.InotifyInfo.get_watches",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_جلب_سوب_معلومات": "pywatchman.watchman_replicate_subscription.getSubInfo",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_جلب_سوب_يد_معلومات": "pywatchman.watchman_replicate_subscription.getSubIdInfo",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون": "pywatchman.watchman_replicate_subscription.Subscription",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_بدء": "pywatchman.watchman_replicate_subscription.Subscription.start",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_سوب_بدو": "pywatchman.watchman_replicate_subscription.Subscription.formatSubPdu",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_فسمونيتور_سوب_بدو": "pywatchman.watchman_replicate_subscription.Subscription.formatFsmonitorSubPdu",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_فيلد": "pywatchman.watchman_replicate_subscription.Subscription.formatField",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_يميت": "pywatchman.watchman_replicate_subscription.Subscription.emit",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_فيلدليست": "pywatchman.watchman_replicate_subscription.fieldlist",
    "بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_مين": "pywatchman.watchman_replicate_subscription.main",
    "بيواتشمان_واتشمان_ماك_باتيرنس_إلى_تيرمس": "pywatchman.watchman_make.patterns_to_terms",
    "بيواتشمان_واتشمان_ماك_تارجيت": "pywatchman.watchman_make.Target",
    "بيواتشمان_واتشمان_ماك_تارجيت_استهلك_يفينتس": "pywatchman.watchman_make.Target.consumeEvents",
    "بيواتشمان_واتشمان_ماك_تارجيت_بدء": "pywatchman.watchman_make.Target.start",
    "بيواتشمان_واتشمان_ماك_تارجيت_يكسيكوت": "pywatchman.watchman_make.Target.execute",
    "بيواتشمان_واتشمان_ماك_تشيك_روت": "pywatchman.watchman_make.check_root",
    "بيواتشمان_واتشمان_ماك_ديفين_تارجيت": "pywatchman.watchman_make.DefineTarget",
    "بيواتشمان_واتشمان_ماك_شغّل_تارجيت": "pywatchman.watchman_make.RunTarget",
    "بيواتشمان_واتشمان_ماك_ماكيفيل_تارجيت": "pywatchman.watchman_make.MakefileTarget",
    "بيواتشمان_واتشمان_ماك_مين": "pywatchman.watchman_make.main",
    "بيواتشمان_واتشمان_ينفيرونمينت_خطأ": "pywatchman.WatchmanEnvironmentError",
    "بيواتشمان_وس_بعد_فورك": "pywatchman.UseAfterFork",
    "بيواتشمان_ونيكس_سوكيت_ترانسبورت": "pywatchman.UnixSocketTransport",
    "بيواتشمان_يموتابل_بسير_2_كوديك": "pywatchman.ImmutableBser2Codec",
    "بيواتشمان_يموتابل_بسير_كوديك": "pywatchman.ImmutableBserCodec",
    "بيواتشمان_ينكودينج_جلب_لوكال_ينكودينج": "pywatchman.encoding.get_local_encoding",
    "بيواتشمان_ينكودينج_ديكود_لوكال": "pywatchman.encoding.decode_local",
    "بيواتشمان_ينكودينج_ينكود_لوكال": "pywatchman.encoding.encode_local",
}

PYWATCHMAN_CONSTS = {
    "بيواتشمان_بيبسير_BSER_ARRAY": "pywatchman.pybser.BSER_ARRAY",
    "بيواتشمان_بيبسير_BSER_FALSE": "pywatchman.pybser.BSER_FALSE",
    "بيواتشمان_بيبسير_BSER_INT16": "pywatchman.pybser.BSER_INT16",
    "بيواتشمان_بيبسير_BSER_INT32": "pywatchman.pybser.BSER_INT32",
    "بيواتشمان_بيبسير_BSER_INT64": "pywatchman.pybser.BSER_INT64",
    "بيواتشمان_بيبسير_BSER_INT8": "pywatchman.pybser.BSER_INT8",
    "بيواتشمان_بيبسير_BSER_NULL": "pywatchman.pybser.BSER_NULL",
    "بيواتشمان_بيبسير_BSER_REAL": "pywatchman.pybser.BSER_REAL",
    "بيواتشمان_بيبسير_BSER_SKIP": "pywatchman.pybser.BSER_SKIP",
    "بيواتشمان_بيبسير_BSER_TRUE": "pywatchman.pybser.BSER_TRUE",
    "بيواتشمان_بيبسير_BSER_بيتيسترينج": "pywatchman.pybser.BSER_BYTESTRING",
    "بيواتشمان_بيبسير_BSER_تيمبلات": "pywatchman.pybser.BSER_TEMPLATE",
    "بيواتشمان_بيبسير_BSER_وبجيكت": "pywatchman.pybser.BSER_OBJECT",
    "بيواتشمان_بيبسير_BSER_وتف8سترينج": "pywatchman.pybser.BSER_UTF8STRING",
    "بيواتشمان_بيبسير_EMPTY_هيدير": "pywatchman.pybser.EMPTY_HEADER",
    "بيواتشمان_بيبسير_EMPTY_هيدير_V2": "pywatchman.pybser.EMPTY_HEADER_V2",
    "بيواتشمان_حمّل_EMPTY_هيدير": "pywatchman.load.EMPTY_HEADER",
}

IMPORT_MODULES = ['pywatchman', 'pywatchman.bser', 'pywatchman.capabilities', 'pywatchman.encoding', 'pywatchman.load', 'pywatchman.pybser', 'pywatchman.watchman_diag', 'pywatchman.watchman_make', 'pywatchman.watchman_replicate_subscription', 'pywatchman.watchman_wait']
IMPORT_CHECK = r"(?<![\w.])(?:pywatchman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWATCHMAN_HELP = [
    "# pywatchman - مكتبة pywatchman للغة APL",
]

_PYWATCHMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywatchman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWATCHMAN_CONSTS:
        return PYWATCHMAN_CONSTS[word]
    if word in PYWATCHMAN_FUNCS:
        return PYWATCHMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWATCHMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWATCHMAN_TOKEN.sub(_pywatchman_replace, text)
