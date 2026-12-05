# مكتبة pywatchman للغة APL

مكتبة pywatchman للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pywatchman`.

## التثبيت

```
عمار مكتبة تحميل pywatchman
```

أو من داخل مشروعك:

```apl
استورد pywatchman
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pywatchman`، فلازم تكون متسطبة:

```
pip install pywatchman
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 128، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيواتشمان_BSE_رف_1_ونسوبورتيد` | `pywatchman.BSERv1Unsupported` | دالة |
| `بيواتشمان_CLI_بروسيس_ترانسبورت` | `pywatchman.CLIProcessTransport` | دالة |
| `بيواتشمان_CLI_بروسيس_ترانسبورت_أغلق` | `pywatchman.CLIProcessTransport.close` | دالة |
| `بيواتشمان_CLI_بروسيس_ترانسبورت_اقرأ_بايتات` | `pywatchman.CLIProcessTransport.readBytes` | دالة |
| `بيواتشمان_CLI_بروسيس_ترانسبورت_اكتب` | `pywatchman.CLIProcessTransport.write` | دالة |
| `بيواتشمان_بسير_2_ويث_فالباك_كوديك` | `pywatchman.Bser2WithFallbackCodec` | دالة |
| `بيواتشمان_بسير_2_ويث_فالباك_كوديك_ريسيف` | `pywatchman.Bser2WithFallbackCodec.receive` | دالة |
| `بيواتشمان_بسير_2_ويث_فالباك_كوديك_سيند` | `pywatchman.Bser2WithFallbackCodec.send` | دالة |
| `بيواتشمان_بسير_بدو_طول` | `pywatchman.bser.pdu_len` | دالة |
| `بيواتشمان_بسير_بدو_معلومات` | `pywatchman.bser.pdu_info` | دالة |
| `بيواتشمان_بسير_حمّل` | `pywatchman.bser.load` | دالة |
| `بيواتشمان_بسير_دومبس` | `pywatchman.bser.dumps` | دالة |
| `بيواتشمان_بسير_كوديك` | `pywatchman.BserCodec` | دالة |
| `بيواتشمان_بسير_كوديك_ريسيف` | `pywatchman.BserCodec.receive` | دالة |
| `بيواتشمان_بسير_كوديك_سيند` | `pywatchman.BserCodec.send` | دالة |
| `بيواتشمان_بسير_لودس` | `pywatchman.bser.loads` | دالة |
| `بيواتشمان_بيبسير_بدو_طول` | `pywatchman.pybser.pdu_len` | دالة |
| `بيواتشمان_بيبسير_بدو_معلومات` | `pywatchman.pybser.pdu_info` | دالة |
| `بيواتشمان_بيبسير_بونسير` | `pywatchman.pybser.Bunser` | دالة |
| `بيواتشمان_بيبسير_بونسير_لودس_ريكورسيف` | `pywatchman.pybser.Bunser.loads_recursive` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_اري` | `pywatchman.pybser.Bunser.unser_array` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_بيتيسترينج` | `pywatchman.pybser.Bunser.unser_bytestring` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_تيمبلات` | `pywatchman.pybser.Bunser.unser_template` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_صحيح` | `pywatchman.pybser.Bunser.unser_int` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_وبجيكت` | `pywatchman.pybser.Bunser.unser_object` | دالة |
| `بيواتشمان_بيبسير_بونسير_ونسير_وتف_8_نص` | `pywatchman.pybser.Bunser.unser_utf8_string` | دالة |
| `بيواتشمان_بيبسير_توبيتيس` | `pywatchman.pybser.tobytes` | دالة |
| `بيواتشمان_بيبسير_حمّل` | `pywatchman.pybser.load` | دالة |
| `بيواتشمان_بيبسير_دومبس` | `pywatchman.pybser.dumps` | دالة |
| `بيواتشمان_بيبسير_لودس` | `pywatchman.pybser.loads` | دالة |
| `بيواتشمان_ترانسبورت` | `pywatchman.Transport` | دالة |
| `بيواتشمان_ترانسبورت_أغلق` | `pywatchman.Transport.close` | دالة |
| `بيواتشمان_ترانسبورت_اقرأ_بايتات` | `pywatchman.Transport.readBytes` | دالة |
| `بيواتشمان_ترانسبورت_اقرأ_سطر` | `pywatchman.Transport.readLine` | دالة |
| `بيواتشمان_ترانسبورت_اكتب` | `pywatchman.Transport.write` | دالة |
| `بيواتشمان_ترانسبورت_ضبط_مهلة` | `pywatchman.Transport.setTimeout` | دالة |
| `بيواتشمان_تكب_سوكيت_ترانسبورت` | `pywatchman.TcpSocketTransport` | دالة |
| `بيواتشمان_جسون_كوديك` | `pywatchman.JsonCodec` | دالة |
| `بيواتشمان_جسون_كوديك_ريسيف` | `pywatchman.JsonCodec.receive` | دالة |
| `بيواتشمان_جسون_كوديك_سيند` | `pywatchman.JsonCodec.send` | دالة |
| `بيواتشمان_حمّل_حمّل` | `pywatchman.load.load` | دالة |
| `بيواتشمان_سجل` | `pywatchman.log` | دالة |
| `بيواتشمان_سوك_مسار` | `pywatchman.SockPath` | دالة |
| `بيواتشمان_سوك_مسار_ليجاسي_سوكباث` | `pywatchman.SockPath.legacy_sockpath` | دالة |
| `بيواتشمان_سوكيت_ترانسبورت` | `pywatchman.SocketTransport` | دالة |
| `بيواتشمان_سوكيت_ترانسبورت_أغلق` | `pywatchman.SocketTransport.close` | دالة |
| `بيواتشمان_سوكيت_ترانسبورت_اقرأ_بايتات` | `pywatchman.SocketTransport.readBytes` | دالة |
| `بيواتشمان_سوكيت_ترانسبورت_اكتب` | `pywatchman.SocketTransport.write` | دالة |
| `بيواتشمان_سوكيت_ترانسبورت_ضبط_مهلة` | `pywatchman.SocketTransport.setTimeout` | دالة |
| `بيواتشمان_سوكيت_كونيكت_خطأ` | `pywatchman.SocketConnectError` | دالة |
| `بيواتشمان_سوكيت_مهلة` | `pywatchman.SocketTimeout` | دالة |
| `بيواتشمان_كابابيليتيس_بارس_فيرسيون` | `pywatchman.capabilities.parse_version` | دالة |
| `بيواتشمان_كابابيليتيس_تشيك` | `pywatchman.capabilities.check` | دالة |
| `بيواتشمان_كابابيليتيس_سينثيسيز` | `pywatchman.capabilities.synthesize` | دالة |
| `بيواتشمان_كلينت` | `pywatchman.client` | دالة |
| `بيواتشمان_كلينت_أغلق` | `pywatchman.client.close` | دالة |
| `بيواتشمان_كلينت_جلب_سجل` | `pywatchman.client.getLog` | دالة |
| `بيواتشمان_كلينت_جلب_سوبسكريبتيون` | `pywatchman.client.getSubscription` | دالة |
| `بيواتشمان_كلينت_ريسيف` | `pywatchman.client.receive` | دالة |
| `بيواتشمان_كلينت_ضبط_مهلة` | `pywatchman.client.setTimeout` | دالة |
| `بيواتشمان_كلينت_قائمة_كابابيليتيس` | `pywatchman.client.listCapabilities` | دالة |
| `بيواتشمان_كلينت_كابابيليتي_تشيك` | `pywatchman.client.capabilityCheck` | دالة |
| `بيواتشمان_كلينت_كويري` | `pywatchman.client.query` | دالة |
| `بيواتشمان_كلينت_هل_ونيلاتيرال_ريسبونس` | `pywatchman.client.isUnilateralResponse` | دالة |
| `بيواتشمان_كوديك` | `pywatchman.Codec` | دالة |
| `بيواتشمان_كوديك_ريسيف` | `pywatchman.Codec.receive` | دالة |
| `بيواتشمان_كوديك_سيند` | `pywatchman.Codec.send` | دالة |
| `بيواتشمان_كوديك_ضبط_مهلة` | `pywatchman.Codec.setTimeout` | دالة |
| `بيواتشمان_كوماند_خطأ` | `pywatchman.CommandError` | دالة |
| `بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت` | `pywatchman.WindowsNamedPipeTransport` | دالة |
| `بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_أغلق` | `pywatchman.WindowsNamedPipeTransport.close` | دالة |
| `بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_اقرأ_بايتات` | `pywatchman.WindowsNamedPipeTransport.readBytes` | دالة |
| `بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_اكتب` | `pywatchman.WindowsNamedPipeTransport.write` | دالة |
| `بيواتشمان_نوافذ_ناميد_بيب_ترانسبورت_ضبط_مهلة` | `pywatchman.WindowsNamedPipeTransport.setTimeout` | دالة |
| `بيواتشمان_نوافذ_ونيكس_سوكيت_ترانسبورت` | `pywatchman.WindowsUnixSocketTransport` | دالة |
| `بيواتشمان_هل_ناميد_بيب_مسار` | `pywatchman.is_named_pipe_path` | دالة |
| `بيواتشمان_واتشمان_انتظار_سوبسكريبتيون` | `pywatchman.watchman_wait.Subscription` | دالة |
| `بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_بدء` | `pywatchman.watchman_wait.Subscription.start` | دالة |
| `بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_فورمات_فيلد` | `pywatchman.watchman_wait.Subscription.formatField` | دالة |
| `بيواتشمان_واتشمان_انتظار_سوبسكريبتيون_يميت` | `pywatchman.watchman_wait.Subscription.emit` | دالة |
| `بيواتشمان_واتشمان_انتظار_فيلدليست` | `pywatchman.watchman_wait.fieldlist` | دالة |
| `بيواتشمان_واتشمان_انتظار_مين` | `pywatchman.watchman_wait.main` | دالة |
| `بيواتشمان_واتشمان_خطأ` | `pywatchman.WatchmanError` | دالة |
| `بيواتشمان_واتشمان_خطأ_ضبط_كوماند` | `pywatchman.WatchmanError.setCommand` | دالة |
| `بيواتشمان_واتشمان_دياج_باسثرو` | `pywatchman.watchman_diag.passthru` | دالة |
| `بيواتشمان_واتشمان_دياج_بروسيس_معلومات` | `pywatchman.watchman_diag.ProcessInfo` | دالة |
| `بيواتشمان_واتشمان_دياج_بروسيس_معلومات_بروكنام` | `pywatchman.watchman_diag.ProcessInfo.procname` | دالة |
| `بيواتشمان_واتشمان_دياج_برينت_تابل` | `pywatchman.watchman_diag.print_table` | دالة |
| `بيواتشمان_واتشمان_دياج_برينت_ستاتوس` | `pywatchman.watchman_diag.print_status` | دالة |
| `بيواتشمان_واتشمان_دياج_كروس_تشيك_واتش` | `pywatchman.watchman_diag.cross_check_watch` | دالة |
| `بيواتشمان_واتشمان_دياج_كوليكت_حالة_معلومات` | `pywatchman.watchman_diag.collect_state_info` | دالة |
| `بيواتشمان_واتشمان_دياج_كوليكت_واتش_معلومات` | `pywatchman.watchman_diag.collect_watch_info` | دالة |
| `بيواتشمان_واتشمان_دياج_مين` | `pywatchman.watchman_diag.main` | دالة |
| `بيواتشمان_واتشمان_دياج_هل_يدين` | `pywatchman.watchman_diag.is_eden` | دالة |
| `بيواتشمان_واتشمان_دياج_والك_روت` | `pywatchman.watchman_diag.walk_root` | دالة |
| `بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات` | `pywatchman.watchman_diag.InotifyInfo` | دالة |
| `بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_اقرأ_فدينفو` | `pywatchman.watchman_diag.InotifyInfo.read_fdinfo` | دالة |
| `بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_بارسيفدينفو` | `pywatchman.watchman_diag.InotifyInfo.parsefdinfo` | دالة |
| `بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_بروكنام` | `pywatchman.watchman_diag.InotifyInfo.procname` | دالة |
| `بيواتشمان_واتشمان_دياج_ينوتيفي_معلومات_جلب_واتشيس` | `pywatchman.watchman_diag.InotifyInfo.get_watches` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_جلب_سوب_معلومات` | `pywatchman.watchman_replicate_subscription.getSubInfo` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_جلب_سوب_يد_معلومات` | `pywatchman.watchman_replicate_subscription.getSubIdInfo` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون` | `pywatchman.watchman_replicate_subscription.Subscription` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_بدء` | `pywatchman.watchman_replicate_subscription.Subscription.start` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_سوب_بدو` | `pywatchman.watchman_replicate_subscription.Subscription.formatSubPdu` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_فسمونيتور_سوب_بدو` | `pywatchman.watchman_replicate_subscription.Subscription.formatFsmonitorSubPdu` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_فورمات_فيلد` | `pywatchman.watchman_replicate_subscription.Subscription.formatField` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_سوبسكريبتيون_يميت` | `pywatchman.watchman_replicate_subscription.Subscription.emit` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_فيلدليست` | `pywatchman.watchman_replicate_subscription.fieldlist` | دالة |
| `بيواتشمان_واتشمان_ريبليكات_سوبسكريبتيون_مين` | `pywatchman.watchman_replicate_subscription.main` | دالة |
| `بيواتشمان_واتشمان_ماك_باتيرنس_إلى_تيرمس` | `pywatchman.watchman_make.patterns_to_terms` | دالة |
| `بيواتشمان_واتشمان_ماك_تارجيت` | `pywatchman.watchman_make.Target` | دالة |
| `بيواتشمان_واتشمان_ماك_تارجيت_استهلك_يفينتس` | `pywatchman.watchman_make.Target.consumeEvents` | دالة |
| `بيواتشمان_واتشمان_ماك_تارجيت_بدء` | `pywatchman.watchman_make.Target.start` | دالة |
| `بيواتشمان_واتشمان_ماك_تارجيت_يكسيكوت` | `pywatchman.watchman_make.Target.execute` | دالة |
| `بيواتشمان_واتشمان_ماك_تشيك_روت` | `pywatchman.watchman_make.check_root` | دالة |
| `بيواتشمان_واتشمان_ماك_ديفين_تارجيت` | `pywatchman.watchman_make.DefineTarget` | دالة |
| `بيواتشمان_واتشمان_ماك_شغّل_تارجيت` | `pywatchman.watchman_make.RunTarget` | دالة |
| `بيواتشمان_واتشمان_ماك_ماكيفيل_تارجيت` | `pywatchman.watchman_make.MakefileTarget` | دالة |
| `بيواتشمان_واتشمان_ماك_مين` | `pywatchman.watchman_make.main` | دالة |
| `بيواتشمان_واتشمان_ينفيرونمينت_خطأ` | `pywatchman.WatchmanEnvironmentError` | دالة |
| `بيواتشمان_وس_بعد_فورك` | `pywatchman.UseAfterFork` | دالة |
| `بيواتشمان_ونيكس_سوكيت_ترانسبورت` | `pywatchman.UnixSocketTransport` | دالة |
| `بيواتشمان_يموتابل_بسير_2_كوديك` | `pywatchman.ImmutableBser2Codec` | دالة |
| `بيواتشمان_يموتابل_بسير_كوديك` | `pywatchman.ImmutableBserCodec` | دالة |
| `بيواتشمان_ينكودينج_جلب_لوكال_ينكودينج` | `pywatchman.encoding.get_local_encoding` | دالة |
| `بيواتشمان_ينكودينج_ديكود_لوكال` | `pywatchman.encoding.decode_local` | دالة |
| `بيواتشمان_ينكودينج_ينكود_لوكال` | `pywatchman.encoding.encode_local` | دالة |
| `بيواتشمان_بيبسير_BSER_ARRAY` | `pywatchman.pybser.BSER_ARRAY` | ثابت |
| `بيواتشمان_بيبسير_BSER_FALSE` | `pywatchman.pybser.BSER_FALSE` | ثابت |
| `بيواتشمان_بيبسير_BSER_INT16` | `pywatchman.pybser.BSER_INT16` | ثابت |
| `بيواتشمان_بيبسير_BSER_INT32` | `pywatchman.pybser.BSER_INT32` | ثابت |
| `بيواتشمان_بيبسير_BSER_INT64` | `pywatchman.pybser.BSER_INT64` | ثابت |
| `بيواتشمان_بيبسير_BSER_INT8` | `pywatchman.pybser.BSER_INT8` | ثابت |
| `بيواتشمان_بيبسير_BSER_NULL` | `pywatchman.pybser.BSER_NULL` | ثابت |
| `بيواتشمان_بيبسير_BSER_REAL` | `pywatchman.pybser.BSER_REAL` | ثابت |
| `بيواتشمان_بيبسير_BSER_SKIP` | `pywatchman.pybser.BSER_SKIP` | ثابت |
| `بيواتشمان_بيبسير_BSER_TRUE` | `pywatchman.pybser.BSER_TRUE` | ثابت |
| `بيواتشمان_بيبسير_BSER_بيتيسترينج` | `pywatchman.pybser.BSER_BYTESTRING` | ثابت |
| `بيواتشمان_بيبسير_BSER_تيمبلات` | `pywatchman.pybser.BSER_TEMPLATE` | ثابت |
| `بيواتشمان_بيبسير_BSER_وبجيكت` | `pywatchman.pybser.BSER_OBJECT` | ثابت |
| `بيواتشمان_بيبسير_BSER_وتف8سترينج` | `pywatchman.pybser.BSER_UTF8STRING` | ثابت |
| `بيواتشمان_بيبسير_EMPTY_هيدير` | `pywatchman.pybser.EMPTY_HEADER` | ثابت |
| `بيواتشمان_بيبسير_EMPTY_هيدير_V2` | `pywatchman.pybser.EMPTY_HEADER_V2` | ثابت |
| `بيواتشمان_حمّل_EMPTY_هيدير` | `pywatchman.load.EMPTY_HEADER` | ثابت |
