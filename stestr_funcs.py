"""مولّد تلقائياً — مكتبة stestr لـ APL.

مكتبة stestr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stestr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STESTR_FUNCS = {
    "ستيستر_إعداد_ملف_تيستر_كونف": "stestr.config_file.TestrConf",
    "ستيستر_إعداد_ملف_تيستر_كونف_جلب_شغّل_كوماند": "stestr.config_file.TestrConf.get_run_command",
    "ستيستر_إعداد_ملف_تيستر_كونف_حمّل_فروم_ملف": "stestr.config_file.TestrConf.load_from_file",
    "ستيستر_اوتبوت_اوتبوت_تابل": "stestr.output.output_table",
    "ستيستر_اوتبوت_اوتبوت_تدفق": "stestr.output.output_stream",
    "ستيستر_اوتبوت_اوتبوت_تيستس": "stestr.output.output_tests",
    "ستيستر_اوتبوت_اوتبوت_سوماري": "stestr.output.output_summary",
    "ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت": "stestr.output.ReturnCodeToSubunit",
    "ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_اقرأ": "stestr.output.ReturnCodeToSubunit.read",
    "ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_ريدلين": "stestr.output.ReturnCodeToSubunit.readline",
    "ستيستر_اوتبوت_ريتورن_كود_إلى_سوبونيت_ريدلينيس": "stestr.output.ReturnCodeToSubunit.readlines",
    "ستيستر_اوتبوت_ماك_نتيجة": "stestr.output.make_result",
    "ستيستر_تنصيف_تيستس_يسولاتيون_اناليزير": "stestr.bisect_tests.IsolationAnalyzer",
    "ستيستر_تنصيف_تيستس_يسولاتيون_اناليزير_تنصيف_تيستس": "stestr.bisect_tests.IsolationAnalyzer.bisect_tests",
    "ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور": "stestr.test_processor.TestProcessorFixture",
    "ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_شغّل_تيستس": "stestr.test_processor.TestProcessorFixture.run_tests",
    "ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_ضبط_وب": "stestr.test_processor.TestProcessorFixture.setUp",
    "ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_قائمة_تيستس": "stestr.test_processor.TestProcessorFixture.list_tests",
    "ستيستر_تيست_بروسيسور_تيست_بروسيسور_فيكستور_ماك_ليستفيل": "stestr.test_processor.TestProcessorFixture.make_listfile",
    "ستيستر_تيستليست_اكتب_قائمة": "stestr.testlist.write_list",
    "ستيستر_تيستليست_بارس_قائمة": "stestr.testlist.parse_list",
    "ستيستر_تيستليست_بارس_ينوميراتيون": "stestr.testlist.parse_enumeration",
    "ستيستر_ريبوسيتوري_مجرد_ريبوسيتوري_نوت_فاوند": "stestr.repository.abstract.RepositoryNotFound",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل": "stestr.repository.abstract.AbstractTestRun",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_تيست": "stestr.repository.abstract.AbstractTestRun.get_test",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_سوبونيت_تدفق": "stestr.repository.abstract.AbstractTestRun.get_subunit_stream",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_ميتاداتا": "stestr.repository.abstract.AbstractTestRun.get_metadata",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_تيست_شغّل_جلب_يد": "stestr.repository.abstract.AbstractTestRun.get_id",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري": "stestr.repository.abstract.AbstractRepository",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_احذف_شغّل_يد": "stestr.repository.abstract.AbstractRepository.remove_run_id",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جد_ميتاداتا": "stestr.repository.abstract.AbstractRepository.find_metadata",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_تيميس": "stestr.repository.abstract.AbstractRepository.get_test_times",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_شغّل": "stestr.repository.abstract.AbstractRepository.get_test_run",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_تيست_يدس": "stestr.repository.abstract.AbstractRepository.get_test_ids",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_شغّل_يدس": "stestr.repository.abstract.AbstractRepository.get_run_ids",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_فيلينج": "stestr.repository.abstract.AbstractRepository.get_failing",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_لاتيست_شغّل": "stestr.repository.abstract.AbstractRepository.get_latest_run",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_جلب_ينسيرتير": "stestr.repository.abstract.AbstractRepository.get_inserter",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_عدد": "stestr.repository.abstract.AbstractRepository.count",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري": "stestr.repository.abstract.AbstractRepositoryFactory",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري_افتح": "stestr.repository.abstract.AbstractRepositoryFactory.open",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_فاكتوري_ينيتياليس": "stestr.repository.abstract.AbstractRepositoryFactory.initialise",
    "ستيستر_ريبوسيتوري_مجرد_مجرد_ريبوسيتوري_لاتيست_يد": "stestr.repository.abstract.AbstractRepository.latest_id",
    "ستيستر_ريبوسيتوري_ملف_اتوميسيش_رينام": "stestr.repository.file.atomicish_rename",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري": "stestr.repository.file.Repository",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_احذف_شغّل_يد": "stestr.repository.file.Repository.remove_run_id",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جد_ميتاداتا": "stestr.repository.file.Repository.find_metadata",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_تيست_شغّل": "stestr.repository.file.Repository.get_test_run",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_شغّل_يدس": "stestr.repository.file.Repository.get_run_ids",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_جلب_فيلينج": "stestr.repository.file.Repository.get_failing",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_عدد": "stestr.repository.file.Repository.count",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري": "stestr.repository.file.RepositoryFactory",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري_افتح": "stestr.repository.file.RepositoryFactory.open",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_فاكتوري_ينيتياليس": "stestr.repository.file.RepositoryFactory.initialise",
    "ستيستر_ريبوسيتوري_ملف_ريبوسيتوري_لاتيست_يد": "stestr.repository.file.Repository.latest_id",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري": "stestr.repository.memory.Repository",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_احذف_شغّل_يد": "stestr.repository.memory.Repository.remove_run_id",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_تيست_شغّل": "stestr.repository.memory.Repository.get_test_run",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_شغّل_يدس": "stestr.repository.memory.Repository.get_run_ids",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_جلب_فيلينج": "stestr.repository.memory.Repository.get_failing",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_عدد": "stestr.repository.memory.Repository.count",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري": "stestr.repository.memory.RepositoryFactory",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري_افتح": "stestr.repository.memory.RepositoryFactory.open",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_فاكتوري_ينيتياليس": "stestr.repository.memory.RepositoryFactory.initialise",
    "ستيستر_ريبوسيتوري_ميموري_ريبوسيتوري_لاتيست_يد": "stestr.repository.memory.Repository.latest_id",
    "ستيستر_ريبوسيتوري_وتيل_جلب_ريبو_افتح": "stestr.repository.util.get_repo_open",
    "ستيستر_ريبوسيتوري_وتيل_جلب_ريبو_ينيتياليس": "stestr.repository.util.get_repo_initialise",
    "ستيستر_ريسولتس_CLI_تيست_نتيجة": "stestr.results.CLITestResult",
    "ستيستر_ريسولتس_CLI_تيست_نتيجة_إيقاف_تيست_شغّل": "stestr.results.CLITestResult.stopTestRun",
    "ستيستر_ريسولتس_CLI_تيست_نتيجة_بدء_تيست_شغّل": "stestr.results.CLITestResult.startTestRun",
    "ستيستر_ريسولتس_CLI_تيست_نتيجة_جلب_سوماري": "stestr.results.CLITestResult.get_summary",
    "ستيستر_ريسولتس_CLI_تيست_نتيجة_ستاتوس": "stestr.results.CLITestResult.status",
    "ستيستر_ريسولتس_سوماريزينج_نتيجة": "stestr.results.SummarizingResult",
    "ستيستر_ريسولتس_سوماريزينج_نتيجة_بدء_تيست_شغّل": "stestr.results.SummarizingResult.startTestRun",
    "ستيستر_ريسولتس_سوماريزينج_نتيجة_جلب_نوم_فيلوريس": "stestr.results.SummarizingResult.get_num_failures",
    "ستيستر_ريسولتس_سوماريزينج_نتيجة_جلب_وقت_تاكين": "stestr.results.SummarizingResult.get_time_taken",
    "ستيستر_ريسولتس_سوماريزينج_نتيجة_ستاتوس": "stestr.results.SummarizingResult.status",
    "ستيستر_ريسولتس_كات_فيليس": "stestr.results.CatFiles",
    "ستيستر_ريسولتس_كات_فيليس_ستاتوس": "stestr.results.CatFiles.status",
    "ستيستر_ريسولتس_واس_سوكسيسفول": "stestr.results.wasSuccessful",
    "ستيستر_ستشيدولير_جينيرات_وركير_بارتيتيونس": "stestr.scheduler.generate_worker_partitions",
    "ستيستر_ستشيدولير_قسّم_تيستس": "stestr.scheduler.partition_tests",
    "ستيستر_ستشيدولير_لوكال_كونكورينسي": "stestr.scheduler.local_concurrency",
    "ستيستر_سوبونيت_تراك_إجمالي_ثوانٍ": "stestr.subunit_trace.total_seconds",
    "ستيستر_سوبونيت_تراك_بارس_ارجس": "stestr.subunit_trace.parse_args",
    "ستيستر_سوبونيت_تراك_برينت_اتاتشمينتس": "stestr.subunit_trace.print_attachments",
    "ستيستر_سوبونيت_تراك_برينت_سوماري": "stestr.subunit_trace.print_summary",
    "ستيستر_سوبونيت_تراك_برينت_فول_اوتبوت": "stestr.subunit_trace.print_full_output",
    "ستيستر_سوبونيت_تراك_برينت_فيلس": "stestr.subunit_trace.print_fails",
    "ستيستر_سوبونيت_تراك_تراك": "stestr.subunit_trace.trace",
    "ستيستر_سوبونيت_تراك_جد_تيست_شغّل_وقت_ديف": "stestr.subunit_trace.find_test_run_time_diff",
    "ستيستر_سوبونيت_تراك_جد_وركير": "stestr.subunit_trace.find_worker",
    "ستيستر_سوبونيت_تراك_جلب_دوراتيون": "stestr.subunit_trace.get_duration",
    "ستيستر_سوبونيت_تراك_جلب_ستوك_ين_بروجريس": "stestr.subunit_trace.get_stuck_in_progress",
    "ستيستر_سوبونيت_تراك_شغّل_وقت": "stestr.subunit_trace.run_time",
    "ستيستر_سوبونيت_تراك_شو_اوتكوم": "stestr.subunit_trace.show_outcome",
    "ستيستر_سوبونيت_تراك_عدد_تيستس": "stestr.subunit_trace.count_tests",
    "ستيستر_سوبونيت_تراك_كلينوب_تيست_اسم": "stestr.subunit_trace.cleanup_test_name",
    "ستيستر_سوبونيت_تراك_مين": "stestr.subunit_trace.main",
    "ستيستر_سوبونيت_تراك_وركير_إحصاءات": "stestr.subunit_trace.worker_stats",
    "ستيستر_سوبونيت_رونير_بروجرام_تيست_بروجرام": "stestr.subunit_runner.program.TestProgram",
    "ستيستر_سوبونيت_رونير_بروجرام_تيست_بروجرام_شغّل_تيستس": "stestr.subunit_runner.program.TestProgram.runTests",
    "ستيستر_سوبونيت_رونير_بروجرام_صفّي_حسب_يدس": "stestr.subunit_runner.program.filter_by_ids",
    "ستيستر_سوبونيت_رونير_بروجرام_قائمة_تيست": "stestr.subunit_runner.program.list_test",
    "ستيستر_سوبونيت_رونير_بروجرام_كرر_تيستس": "stestr.subunit_runner.program.iterate_tests",
    "ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير": "stestr.subunit_runner.run.SubunitTestRunner",
    "ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير_شغّل": "stestr.subunit_runner.run.SubunitTestRunner.run",
    "ستيستر_سوبونيت_رونير_شغّل_سوبونيت_تيست_رونير_قائمة": "stestr.subunit_runner.run.SubunitTestRunner.list",
    "ستيستر_سوبونيت_رونير_شغّل_مين": "stestr.subunit_runner.run.main",
    "ستيستر_سيليكتيون_صفّي_تيستس": "stestr.selection.filter_tests",
    "ستيستر_سيليكتيون_كونستروكت_قائمة": "stestr.selection.construct_list",
    "ستيستر_سيليكتيون_يكسكلوسيون_ريدير": "stestr.selection.exclusion_reader",
    "ستيستر_كلي_ستيستر_CLI": "stestr.cli.StestrCLI",
    "ستيستر_كلي_ستيستر_CLI_بريبار_إلى_شغّل_كوماند": "stestr.cli.StestrCLI.prepare_to_run_command",
    "ستيستر_كلي_ستيستر_CLI_بويلد_خيار_بارسير": "stestr.cli.StestrCLI.build_option_parser",
    "ستيستر_كلي_ستيستر_CLI_كلين_وب": "stestr.cli.StestrCLI.clean_up",
    "ستيستر_كلي_ستيستر_CLI_ينيتياليز_اب": "stestr.cli.StestrCLI.initialize_app",
    "ستيستر_كلي_مين": "stestr.cli.main",
    "ستيستر_كولوريزير_انسي_كولوريزير": "stestr.colorizer.AnsiColorizer",
    "ستيستر_كولوريزير_انسي_كولوريزير_اكتب": "stestr.colorizer.AnsiColorizer.write",
    "ستيستر_كولوريزير_انسي_كولوريزير_سوبورتيد": "stestr.colorizer.AnsiColorizer.supported",
    "ستيستر_كولوريزير_نول_كولوريزير": "stestr.colorizer.NullColorizer",
    "ستيستر_كولوريزير_نول_كولوريزير_اكتب": "stestr.colorizer.NullColorizer.write",
    "ستيستر_كولوريزير_نول_كولوريزير_سوبورتيد": "stestr.colorizer.NullColorizer.supported",
    "ستيستر_كوماندس_آخر_آخر": "stestr.commands.last.Last",
    "ستيستر_كوماندس_آخر_آخر_2": "stestr.commands.last.last",
    "ستيستر_كوماندس_آخر_آخر_جلب_بارسير": "stestr.commands.last.Last.get_parser",
    "ستيستر_كوماندس_آخر_آخر_خذ_اكتيون": "stestr.commands.last.Last.take_action",
    "ستيستر_كوماندس_حمّل_حمّل": "stestr.commands.load.Load",
    "ستيستر_كوماندس_حمّل_حمّل_2": "stestr.commands.load.load",
    "ستيستر_كوماندس_حمّل_حمّل_جلب_بارسير": "stestr.commands.load.Load.get_parser",
    "ستيستر_كوماندس_حمّل_حمّل_خذ_اكتيون": "stestr.commands.load.Load.take_action",
    "ستيستر_كوماندس_سلويست_سلويست": "stestr.commands.slowest.Slowest",
    "ستيستر_كوماندس_سلويست_سلويست_2": "stestr.commands.slowest.slowest",
    "ستيستر_كوماندس_سلويست_سلويست_جلب_بارسير": "stestr.commands.slowest.Slowest.get_parser",
    "ستيستر_كوماندس_سلويست_سلويست_خذ_اكتيون": "stestr.commands.slowest.Slowest.take_action",
    "ستيستر_كوماندس_سلويست_فورمات_تيميس": "stestr.commands.slowest.format_times",
    "ستيستر_كوماندس_شغّل_شغّل": "stestr.commands.run.Run",
    "ستيستر_كوماندس_شغّل_شغّل_جلب_بارسير": "stestr.commands.run.Run.get_parser",
    "ستيستر_كوماندس_شغّل_شغّل_خذ_اكتيون": "stestr.commands.run.Run.take_action",
    "ستيستر_كوماندس_شغّل_شغّل_كوماند": "stestr.commands.run.run_command",
    "ستيستر_كوماندس_فيلينج_فيلينج": "stestr.commands.failing.Failing",
    "ستيستر_كوماندس_فيلينج_فيلينج_2": "stestr.commands.failing.failing",
    "ستيستر_كوماندس_فيلينج_فيلينج_جلب_بارسير": "stestr.commands.failing.Failing.get_parser",
    "ستيستر_كوماندس_فيلينج_فيلينج_خذ_اكتيون": "stestr.commands.failing.Failing.take_action",
    "ستيستر_كوماندس_قائمة_قائمة": "stestr.commands.list.List",
    "ستيستر_كوماندس_قائمة_قائمة_جلب_بارسير": "stestr.commands.list.List.get_parser",
    "ستيستر_كوماندس_قائمة_قائمة_خذ_اكتيون": "stestr.commands.list.List.take_action",
    "ستيستر_كوماندس_قائمة_قائمة_كوماند": "stestr.commands.list.list_command",
    "ستيستر_كوماندس_هيستوري_هيستوري_احذف": "stestr.commands.history.HistoryRemove",
    "ستيستر_كوماندس_هيستوري_هيستوري_احذف_2": "stestr.commands.history.history_remove",
    "ستيستر_كوماندس_هيستوري_هيستوري_احذف_جلب_بارسير": "stestr.commands.history.HistoryRemove.get_parser",
    "ستيستر_كوماندس_هيستوري_هيستوري_احذف_خذ_اكتيون": "stestr.commands.history.HistoryRemove.take_action",
    "ستيستر_كوماندس_هيستوري_هيستوري_شو": "stestr.commands.history.HistoryShow",
    "ستيستر_كوماندس_هيستوري_هيستوري_شو_2": "stestr.commands.history.history_show",
    "ستيستر_كوماندس_هيستوري_هيستوري_شو_جلب_بارسير": "stestr.commands.history.HistoryShow.get_parser",
    "ستيستر_كوماندس_هيستوري_هيستوري_شو_خذ_اكتيون": "stestr.commands.history.HistoryShow.take_action",
    "ستيستر_كوماندس_هيستوري_هيستوري_قائمة": "stestr.commands.history.HistoryList",
    "ستيستر_كوماندس_هيستوري_هيستوري_قائمة_2": "stestr.commands.history.history_list",
    "ستيستر_كوماندس_هيستوري_هيستوري_قائمة_جلب_بارسير": "stestr.commands.history.HistoryList.get_parser",
    "ستيستر_كوماندس_هيستوري_هيستوري_قائمة_خذ_اكتيون": "stestr.commands.history.HistoryList.take_action",
    "ستيستر_كوماندس_ينيت_ينيت": "stestr.commands.init.Init",
    "ستيستر_كوماندس_ينيت_ينيت_2": "stestr.commands.init.init",
    "ستيستر_كوماندس_ينيت_ينيت_خذ_اكتيون": "stestr.commands.init.Init.take_action",
    "ستيستر_وتيلس_تكرار_ستريمس": "stestr.utils.iter_streams",
    "ستيستر_وتيلس_كلينوب_تيست_اسم": "stestr.utils.cleanup_test_name",
    "ستيستر_وسير_إعداد_جلب_وسير_إعداد": "stestr.user_config.get_user_config",
    "ستيستر_وسير_إعداد_وسير_إعداد": "stestr.user_config.UserConfig",
}

STESTR_CONSTS = {
    "ستيستر_إعداد_ملف_تيستر_كونف_افتراضي_إعداد_فيلينام": "stestr.config_file.TestrConf.DEFAULT_CONFIG_FILENAME",
    "ستيستر_سوبونيت_تراك_DAY_ثوانٍ": "stestr.subunit_trace.DAY_SECONDS",
}

IMPORT_MODULES = ['stestr', 'stestr.bisect_tests', 'stestr.cli', 'stestr.colorizer', 'stestr.commands.failing', 'stestr.commands.history', 'stestr.commands.init', 'stestr.commands.last', 'stestr.commands.list', 'stestr.commands.load', 'stestr.commands.run', 'stestr.commands.slowest', 'stestr.config_file', 'stestr.output', 'stestr.repository.abstract', 'stestr.repository.file', 'stestr.repository.memory', 'stestr.repository.util', 'stestr.results', 'stestr.scheduler', 'stestr.selection', 'stestr.subunit_runner.program', 'stestr.subunit_runner.run', 'stestr.subunit_trace', 'stestr.test_processor', 'stestr.testlist', 'stestr.user_config', 'stestr.utils']
IMPORT_CHECK = r"(?<![\w.])(?:stestr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STESTR_HELP = [
    "# stestr - مكتبة stestr للغة APL",
]

_STESTR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stestr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STESTR_CONSTS:
        return STESTR_CONSTS[word]
    if word in STESTR_FUNCS:
        return STESTR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STESTR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STESTR_TOKEN.sub(_stestr_replace, text)
