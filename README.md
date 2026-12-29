Last updated: 2026-12-06

# مكتبة stestr للغة APL

مكتبة stestr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stestr`.

## التثبيت

```
عمار مكتبة تحميل stestr
```

أو من داخل مشروعك:

```apl
استورد stestr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stestr`، فلازم تكون متسطبة:

```
pip install stestr
```

## الكلمات اللي بتضيفها

**170 عنصراً عربياً** (الدوال: 168، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستيستر_إعداد_ملف_تيستر_كونف` | `stestr.config_file.TestrConf` | دالة |
| `ستيستر_إعداد_ملف_تيستر_كونف_جلب_شغّل_كوماند` | `stestr.config_file.TestrConf.get_run_command` | دالة |
| `ستيستر_إعداد_ملف_تيستر_كونف_حمّل_فروم_ملف` | `stestr.config_file.TestrConf.load_from_file` | دالة |
| `ستيستر_اوتبوت_اوتبوت_تابل` | `stestr.output.output_table` | دالة |
| `ستيستر_اوتبوت_اوتبوت_تدفق` | `stestr.output.output_stream` | دالة |
| `ستيستر_اوتبوت_اوتبوت_تيستس` | `stestr.output.output_tests` | دالة |
| `ستيستر_اوتبوت_اوتبوت_سوماري` | `stestr.output.output_summary` | دالة |
| `ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت` | `stestr.output.ReturnCodeToSubunit` | دالة |
| `ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_اقرأ` | `stestr.output.ReturnCodeToSubunit.read` | دالة |
| `ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_ريدلين` | `stestr.output.ReturnCodeToSubunit.readline` | دالة |
| `ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_ريدلينيس` | `stestr.output.ReturnCodeToSubunit.readlines` | دالة |
| `ستيستر_اوتبوت_ماك_نتيجة` | `stestr.output.make_result` | دالة |
| `ستيستر_تنصيف_تيستس_يسولاتيون_اناليزير` | `stestr.bisect_tests.IsolationAnalyzer` | دالة |
| `ستيستر_تنصيف_تيستس_يسولاتيون_اناليزير_تنصيف_تيستس` | `stestr.bisect_tests.IsolationAnalyzer.bisect_tests` | دالة |
| `ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور` | `stestr.test_processor.TestProcessorFixture` | دالة |
| `ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_شغّل_تيستس` | `stestr.test_processor.TestProcessorFixture.run_tests` | دالة |
| `ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_ضبط_وب` | `stestr.test_processor.TestProcessorFixture.setUp` | دالة |
| `ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_قائمة_تيستس` | `stestr.test_processor.TestProcessorFixture.list_tests` | دالة |
| `ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_ماك_ليستفيل` | `stestr.test_processor.TestProcessorFixture.make_listfile` | دالة |
| `ستيستر_تيستليست_اكتب_قائمة` | `stestr.testlist.write_list` | دالة |
| `ستيستر_تيستليست_بارس_قائمة` | `stestr.testlist.parse_list` | دالة |
| `ستيستر_تيستليست_بارس_ينوميراتيون` | `stestr.testlist.parse_enumeration` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_ريبوسيتوري_نوت_فاوند` | `stestr.repository.abstract.RepositoryNotFound` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل` | `stestr.repository.abstract.AbstractTestRun` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_تيست` | `stestr.repository.abstract.AbstractTestRun.get_test` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_سوبونيت_تدفق` | `stestr.repository.abstract.AbstractTestRun.get_subunit_stream` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_ميتاداتا` | `stestr.repository.abstract.AbstractTestRun.get_metadata` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_يد` | `stestr.repository.abstract.AbstractTestRun.get_id` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري` | `stestr.repository.abstract.AbstractRepository` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_احذف_شغّل_يد` | `stestr.repository.abstract.AbstractRepository.remove_run_id` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جد_ميتاداتا` | `stestr.repository.abstract.AbstractRepository.find_metadata` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_تيميس` | `stestr.repository.abstract.AbstractRepository.get_test_times` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_شغّل` | `stestr.repository.abstract.AbstractRepository.get_test_run` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_يدس` | `stestr.repository.abstract.AbstractRepository.get_test_ids` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_شغّل_يدس` | `stestr.repository.abstract.AbstractRepository.get_run_ids` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_فيلينج` | `stestr.repository.abstract.AbstractRepository.get_failing` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_لاتيست_شغّل` | `stestr.repository.abstract.AbstractRepository.get_latest_run` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_ينسيرتير` | `stestr.repository.abstract.AbstractRepository.get_inserter` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_عدد` | `stestr.repository.abstract.AbstractRepository.count` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري` | `stestr.repository.abstract.AbstractRepositoryFactory` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري_افتح` | `stestr.repository.abstract.AbstractRepositoryFactory.open` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري_ينيتياليس` | `stestr.repository.abstract.AbstractRepositoryFactory.initialise` | دالة |
| `ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_لاتيست_يد` | `stestr.repository.abstract.AbstractRepository.latest_id` | دالة |
| `ستيستر_ريبوسيتوري_ملف_اتوميسيش_رينام` | `stestr.repository.file.atomicish_rename` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري` | `stestr.repository.file.Repository` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_احذف_شغّل_يد` | `stestr.repository.file.Repository.remove_run_id` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جد_ميتاداتا` | `stestr.repository.file.Repository.find_metadata` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_تيست_شغّل` | `stestr.repository.file.Repository.get_test_run` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_شغّل_يدس` | `stestr.repository.file.Repository.get_run_ids` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_فيلينج` | `stestr.repository.file.Repository.get_failing` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_عدد` | `stestr.repository.file.Repository.count` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري` | `stestr.repository.file.RepositoryFactory` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري_افتح` | `stestr.repository.file.RepositoryFactory.open` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري_ينيتياليس` | `stestr.repository.file.RepositoryFactory.initialise` | دالة |
| `ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_لاتيست_يد` | `stestr.repository.file.Repository.latest_id` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري` | `stestr.repository.memory.Repository` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_احذف_شغّل_يد` | `stestr.repository.memory.Repository.remove_run_id` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_تيست_شغّل` | `stestr.repository.memory.Repository.get_test_run` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_شغّل_يدس` | `stestr.repository.memory.Repository.get_run_ids` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_فيلينج` | `stestr.repository.memory.Repository.get_failing` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_عدد` | `stestr.repository.memory.Repository.count` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري` | `stestr.repository.memory.RepositoryFactory` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري_افتح` | `stestr.repository.memory.RepositoryFactory.open` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري_ينيتياليس` | `stestr.repository.memory.RepositoryFactory.initialise` | دالة |
| `ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_لاتيست_يد` | `stestr.repository.memory.Repository.latest_id` | دالة |
| `ستيستر_ريبوسيتوري_وتيل_جلب_ريبو_افتح` | `stestr.repository.util.get_repo_open` | دالة |
| `ستيستر_ريبوسيتوري_وتيل_جلب_ريبو_ينيتياليس` | `stestr.repository.util.get_repo_initialise` | دالة |
| `ستيستر_ريسولتس_CLI_تيست_نتيجة` | `stestr.results.CLITestResult` | دالة |
| `ستيستر_ريسولتس_CLI_تيست_نتيجة_إيقاف_تيست_شغّل` | `stestr.results.CLITestResult.stopTestRun` | دالة |
| `ستيستر_ريسولتس_CLI_تيست_نتيجة_بدء_تيست_شغّل` | `stestr.results.CLITestResult.startTestRun` | دالة |
| `ستيستر_ريسولتس_CLI_تيست_نتيجة_جلب_سوماري` | `stestr.results.CLITestResult.get_summary` | دالة |
| `ستيستر_ريسولتس_CLI_تيست_نتيجة_ستاتوس` | `stestr.results.CLITestResult.status` | دالة |
| `ستيستر_ريسولتس_سوماريزينج_نتيجة` | `stestr.results.SummarizingResult` | دالة |
| `ستيستر_ريسولتس_سوماريزينج_نتيجة_بدء_تيست_شغّل` | `stestr.results.SummarizingResult.startTestRun` | دالة |
| `ستيستر_ريسولتس_سوماريزينج_نتيجة_جلب_نوم_فيلوريس` | `stestr.results.SummarizingResult.get_num_failures` | دالة |
| `ستيستر_ريسولتس_سوماريزينج_نتيجة_جلب_وقت_تاكين` | `stestr.results.SummarizingResult.get_time_taken` | دالة |
| `ستيستر_ريسولتس_سوماريزينج_نتيجة_ستاتوس` | `stestr.results.SummarizingResult.status` | دالة |
| `ستيستر_ريسولتس_كات_فيليس` | `stestr.results.CatFiles` | دالة |
| `ستيستر_ريسولتس_كات_فيليس_ستاتوس` | `stestr.results.CatFiles.status` | دالة |
| `ستيستر_ريسولتس_واس_سوكسيسفول` | `stestr.results.wasSuccessful` | دالة |
| `ستيستر_ستشيدولير_جينيرات_وركير_بارتيتيونس` | `stestr.scheduler.generate_worker_partitions` | دالة |
| `ستيستر_ستشيدولير_قسّم_تيستس` | `stestr.scheduler.partition_tests` | دالة |
| `ستيستر_ستشيدولير_لوكال_كونكورينسي` | `stestr.scheduler.local_concurrency` | دالة |
| `ستيستر_سوبونيت_تراك_إجمالي_ثوانٍ` | `stestr.subunit_trace.total_seconds` | دالة |
| `ستيستر_سوبونيت_تراك_بارس_ارجس` | `stestr.subunit_trace.parse_args` | دالة |
| `ستيستر_سوبونيت_تراك_برينت_اتاتشمينتس` | `stestr.subunit_trace.print_attachments` | دالة |
| `ستيستر_سوبونيت_تراك_برينت_سوماري` | `stestr.subunit_trace.print_summary` | دالة |
| `ستيستر_سوبونيت_تراك_برينت_فول_اوتبوت` | `stestr.subunit_trace.print_full_output` | دالة |
| `ستيستر_سوبونيت_تراك_برينت_فيلس` | `stestr.subunit_trace.print_fails` | دالة |
| `ستيستر_سوبونيت_تراك_تراك` | `stestr.subunit_trace.trace` | دالة |
| `ستيستر_سوبونيت_تراك_جد_تيست_شغّل_وقت_ديف` | `stestr.subunit_trace.find_test_run_time_diff` | دالة |
| `ستيستر_سوبونيت_تراك_جد_وركير` | `stestr.subunit_trace.find_worker` | دالة |
| `ستيستر_سوبونيت_تراك_جلب_دوراتيون` | `stestr.subunit_trace.get_duration` | دالة |
| `ستيستر_سوبونيت_تراك_جلب_ستوك_ين_بروجريس` | `stestr.subunit_trace.get_stuck_in_progress` | دالة |
| `ستيستر_سوبونيت_تراك_شغّل_وقت` | `stestr.subunit_trace.run_time` | دالة |
| `ستيستر_سوبونيت_تراك_شو_اوتكوم` | `stestr.subunit_trace.show_outcome` | دالة |
| `ستيستر_سوبونيت_تراك_عدد_تيستس` | `stestr.subunit_trace.count_tests` | دالة |
| `ستيستر_سوبونيت_تراك_كلينوب_تيست_اسم` | `stestr.subunit_trace.cleanup_test_name` | دالة |
| `ستيستر_سوبونيت_تراك_مين` | `stestr.subunit_trace.main` | دالة |
| `ستيستر_سوبونيت_تراك_وركير_إحصاءات` | `stestr.subunit_trace.worker_stats` | دالة |
| `ستيستر_سوبونيت_رونير_بروجرام_تيست_بروجرام` | `stestr.subunit_runner.program.TestProgram` | دالة |
| `ستيستر_سوبونيت_رونير_بروجرام_تيست_بروجرام_شغّل_تيستس` | `stestr.subunit_runner.program.TestProgram.runTests` | دالة |
| `ستيستر_سوبونيت_رونير_بروجرام_صفّي_حسب_يدس` | `stestr.subunit_runner.program.filter_by_ids` | دالة |
| `ستيستر_سوبونيت_رونير_بروجرام_قائمة_تيست` | `stestr.subunit_runner.program.list_test` | دالة |
| `ستيستر_سوبونيت_رونير_بروجرام_كرر_تيستس` | `stestr.subunit_runner.program.iterate_tests` | دالة |
| `ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير` | `stestr.subunit_runner.run.SubunitTestRunner` | دالة |
| `ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير_شغّل` | `stestr.subunit_runner.run.SubunitTestRunner.run` | دالة |
| `ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير_قائمة` | `stestr.subunit_runner.run.SubunitTestRunner.list` | دالة |
| `ستيستر_سوبونيت_رونير_شغّل_مين` | `stestr.subunit_runner.run.main` | دالة |
| `ستيستر_سيليكتيون_صفّي_تيستس` | `stestr.selection.filter_tests` | دالة |
| `ستيستر_سيليكتيون_كونستروكت_قائمة` | `stestr.selection.construct_list` | دالة |
| `ستيستر_سيليكتيون_يكسكلوسيون_ريدير` | `stestr.selection.exclusion_reader` | دالة |
| `ستيستر_كلي_ستيستر_CLI` | `stestr.cli.StestrCLI` | دالة |
| `ستيستر_كلي_ستيستر_CLI_بريبار_إلى_شغّل_كوماند` | `stestr.cli.StestrCLI.prepare_to_run_command` | دالة |
| `ستيستر_كلي_ستيستر_CLI_بويلد_خيار_بارسير` | `stestr.cli.StestrCLI.build_option_parser` | دالة |
| `ستيستر_كلي_ستيستر_CLI_كلين_وب` | `stestr.cli.StestrCLI.clean_up` | دالة |
| `ستيستر_كلي_ستيستر_CLI_ينيتياليز_اب` | `stestr.cli.StestrCLI.initialize_app` | دالة |
| `ستيستر_كلي_مين` | `stestr.cli.main` | دالة |
| `ستيستر_كولوريزير_انسي_كولوريزير` | `stestr.colorizer.AnsiColorizer` | دالة |
| `ستيستر_كولوريزير_انسي_كولوريزير_اكتب` | `stestr.colorizer.AnsiColorizer.write` | دالة |
| `ستيستر_كولوريزير_انسي_كولوريزير_سوبورتيد` | `stestr.colorizer.AnsiColorizer.supported` | دالة |
| `ستيستر_كولوريزير_نول_كولوريزير` | `stestr.colorizer.NullColorizer` | دالة |
| `ستيستر_كولوريزير_نول_كولوريزير_اكتب` | `stestr.colorizer.NullColorizer.write` | دالة |
| `ستيستر_كولوريزير_نول_كولوريزير_سوبورتيد` | `stestr.colorizer.NullColorizer.supported` | دالة |
| `ستيستر_كوماندس_آخر_آخر` | `stestr.commands.last.Last` | دالة |
| `ستيستر_كوماندس_آخر_آخر_2` | `stestr.commands.last.last` | دالة |
| `ستيستر_كوماندس_آخر_آخر_جلب_بارسير` | `stestr.commands.last.Last.get_parser` | دالة |
| `ستيستر_كوماندس_آخر_آخر_خذ_اكتيون` | `stestr.commands.last.Last.take_action` | دالة |
| `ستيستر_كوماندس_حمّل_حمّل` | `stestr.commands.load.Load` | دالة |
| `ستيستر_كوماندس_حمّل_حمّل_2` | `stestr.commands.load.load` | دالة |
| `ستيستر_كوماندس_حمّل_حمّل_جلب_بارسير` | `stestr.commands.load.Load.get_parser` | دالة |
| `ستيستر_كوماندس_حمّل_حمّل_خذ_اكتيون` | `stestr.commands.load.Load.take_action` | دالة |
| `ستيستر_كوماندس_سلويست_سلويست` | `stestr.commands.slowest.Slowest` | دالة |
| `ستيستر_كوماندس_سلويست_سلويست_2` | `stestr.commands.slowest.slowest` | دالة |
| `ستيستر_كوماندس_سلويست_سلويست_جلب_بارسير` | `stestr.commands.slowest.Slowest.get_parser` | دالة |
| `ستيستر_كوماندس_سلويست_سلويست_خذ_اكتيون` | `stestr.commands.slowest.Slowest.take_action` | دالة |
| `ستيستر_كوماندس_سلويست_فورمات_تيميس` | `stestr.commands.slowest.format_times` | دالة |
| `ستيستر_كوماندس_شغّل_شغّل` | `stestr.commands.run.Run` | دالة |
| `ستيستر_كوماندس_شغّل_شغّل_جلب_بارسير` | `stestr.commands.run.Run.get_parser` | دالة |
| `ستيستر_كوماندس_شغّل_شغّل_خذ_اكتيون` | `stestr.commands.run.Run.take_action` | دالة |
| `ستيستر_كوماندس_شغّل_شغّل_كوماند` | `stestr.commands.run.run_command` | دالة |
| `ستيستر_كوماندس_فيلينج_فيلينج` | `stestr.commands.failing.Failing` | دالة |
| `ستيستر_كوماندس_فيلينج_فيلينج_2` | `stestr.commands.failing.failing` | دالة |
| `ستيستر_كوماندس_فيلينج_فيلينج_جلب_بارسير` | `stestr.commands.failing.Failing.get_parser` | دالة |
| `ستيستر_كوماندس_فيلينج_فيلينج_خذ_اكتيون` | `stestr.commands.failing.Failing.take_action` | دالة |
| `ستيستر_كوماندس_قائمة_قائمة` | `stestr.commands.list.List` | دالة |
| `ستيستر_كوماندس_قائمة_قائمة_جلب_بارسير` | `stestr.commands.list.List.get_parser` | دالة |
| `ستيستر_كوماندس_قائمة_قائمة_خذ_اكتيون` | `stestr.commands.list.List.take_action` | دالة |
| `ستيستر_كوماندس_قائمة_قائمة_كوماند` | `stestr.commands.list.list_command` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_احذف` | `stestr.commands.history.HistoryRemove` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_احذف_2` | `stestr.commands.history.history_remove` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_احذف_جلب_بارسير` | `stestr.commands.history.HistoryRemove.get_parser` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_احذف_خذ_اكتيون` | `stestr.commands.history.HistoryRemove.take_action` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_شو` | `stestr.commands.history.HistoryShow` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_شو_2` | `stestr.commands.history.history_show` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_شو_جلب_بارسير` | `stestr.commands.history.HistoryShow.get_parser` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_شو_خذ_اكتيون` | `stestr.commands.history.HistoryShow.take_action` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_قائمة` | `stestr.commands.history.HistoryList` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_قائمة_2` | `stestr.commands.history.history_list` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_قائمة_جلب_بارسير` | `stestr.commands.history.HistoryList.get_parser` | دالة |
| `ستيستر_كوماندس_هيستوري_هيستوري_قائمة_خذ_اكتيون` | `stestr.commands.history.HistoryList.take_action` | دالة |
| `ستيستر_كوماندس_ينيت_ينيت` | `stestr.commands.init.Init` | دالة |
| `ستيستر_كوماندس_ينيت_ينيت_2` | `stestr.commands.init.init` | دالة |
| `ستيستر_كوماندس_ينيت_ينيت_خذ_اكتيون` | `stestr.commands.init.Init.take_action` | دالة |
| `ستيستر_وتيلس_تكرار_ستريمس` | `stestr.utils.iter_streams` | دالة |
| `ستيستر_وتيلس_كلينوب_تيست_اسم` | `stestr.utils.cleanup_test_name` | دالة |
| `ستيستر_وسير_إعداد_جلب_وسير_إعداد` | `stestr.user_config.get_user_config` | دالة |
| `ستيستر_وسير_إعداد_وسير_إعداد` | `stestr.user_config.UserConfig` | دالة |
| `ستيستر_إعداد_ملف_تيستر_كونف_افتراضي_إعداد_فيلينام` | `stestr.config_file.TestrConf.DEFAULT_CONFIG_FILENAME` | ثابت |
| `ستيستر_سوبونيت_تراك_DAY_ثوانٍ` | `stestr.subunit_trace.DAY_SECONDS` | ثابت |
