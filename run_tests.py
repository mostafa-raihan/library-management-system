"""
Test runner that produces an HTML report in reports/.

Usage:
    python run_tests.py
"""
import unittest
import HtmlTestRunner

loader = unittest.TestLoader()
suite = loader.discover(start_dir="tests", top_level_dir=".")

runner = HtmlTestRunner.HTMLTestRunner(
    output="reports",
    report_title="Rock-Paper-Scissors Test Report",
    report_name="rps_test_report",
    combine_reports=True,
    add_timestamp=True,
    verbosity=2,
)

runner.run(suite)
