import unittest

from analyzer.analyzer import LogAnalyzer
from analyzer.models import LogEntry


def entry(path, response_time_ms):
    return LogEntry(
        timestamp="2026-01-01T00:00:00",
        ip="127.0.0.1",
        method="GET",
        path=path,
        status_code=200,
        response_time_ms=response_time_ms,
    )


class EndpointLatencyTests(unittest.TestCase):
    def test_repeated_endpoint_updates_summary_without_storing_durations(self):
        analyzer = LogAnalyzer()

        analyzer.process_entry(entry("/api/status", 100))
        analyzer.process_entry(entry("/api/status", 140))
        analyzer.process_entry(entry("/api/slow", 500))

        self.assertEqual(analyzer._endpoint_latencies["/api/status"], (240.0, 2))
        self.assertEqual(
            analyzer.slowest_endpoints(),
            [("/api/slow", 500.0), ("/api/status", 120.0)],
        )

    def test_empty_input_has_no_endpoint_rows(self):
        analyzer = LogAnalyzer()

        report = analyzer.generate_report()

        self.assertIn("Slowest Endpoints:", report)
        self.assertNotIn("/api/", report)

    def test_plain_report_uses_aggregated_average(self):
        analyzer = LogAnalyzer()

        analyzer.process_entry(entry("/api/status", 100))
        analyzer.process_entry(entry("/api/status", 140))

        self.assertIn("  /api/status: 120.00ms", analyzer.generate_report())


if __name__ == "__main__":
    unittest.main()
