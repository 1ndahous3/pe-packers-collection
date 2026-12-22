"""Regression tests for the Windows Application log check. Never launch packed files."""
import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch


path = Path(__file__).resolve().parents[1] / "scripts" / "isolated_process.py"
spec = importlib.util.spec_from_file_location("fixture_process", path)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def record(pid, created):
    return f"""<Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event">
    <System><EventRecordID>42</EventRecordID><Execution ProcessID="999"/></System>
    <EventData>
        <Data Name="AppName">rundll32.exe</Data>
        <Data Name="ModuleName">sample.dll</Data>
        <Data Name="ExceptionCode">c0000005</Data>
        <Data Name="ProcessId">{pid:#x}</Data>
        <Data Name="ProcessCreationTime">{created:#x}</Data>
    </EventData></Event>"""


class ApplicationErrors(unittest.TestCase):
    def test_exact_process_in_utf16_log(self):
        xml = f"<Events>{record(123, 80)}{record(123, 81)}</Events>".encode("utf-16")
        with self.assertRaisesRegex(ValueError, r"1000, record 42: .*sample\.dll.*c0000005"):
            runner.check_events(xml, 123, 81)

    def test_reused_pid_and_event_writer_are_ignored(self):
        xml = f"<Events>{record(999, 80)}{record(123, 81)}</Events>"
        runner.check_events(xml, 999, 81)
        runner.check_events("<Events/>", 999, 81)

    def test_invalid_result_is_not_a_pass(self):
        for xml in ["", "<unexpected/>", "<Events><Event/></Events>"]:
            with self.subTest(xml=xml), self.assertRaisesRegex(ValueError, "Cannot verify"):
                runner.check_events(xml, 123, 81)

    @patch.object(runner.time, "sleep")
    @patch.object(runner.subprocess, "run")
    def test_unavailable_log(self, run, sleep):
        run.return_value = subprocess.CompletedProcess([], 5, b"", "Denied".encode("utf-16"))
        with self.assertRaisesRegex(ValueError, "wevtutil exit 5"):
            runner.check_application_errors(123, 81)


if __name__ == "__main__":
    unittest.main()
