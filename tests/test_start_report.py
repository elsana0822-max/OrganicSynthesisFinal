"""Model-independent entry gate: real assets, mocked network and current selector."""
import contextlib
import tempfile
import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import start_report as start
import current_report_handoff as handoff

CURRENT = "runs/celecoxib-20261214-experiment01-askcos-local/opencode/current"
SHA = "a" * 40

class StartReportTests(unittest.TestCase):
    def git_result(self, args, **kwargs):
        from subprocess import CompletedProcess
        outputs = {
            ("rev-parse", "--show-toplevel"): str(ROOT),
            ("remote", "get-url", "origin"): start.ORIGIN+".git",
            ("rev-parse", "HEAD"): SHA,
            ("ls-remote", "origin", "refs/heads/main"): SHA+"\trefs/heads/main",
        }
        return CompletedProcess(args, 0, outputs[tuple(args[1:])], "")

    def test_actual_assets_on_verified_checkout(self):
        with patch.object(start.subprocess, "run", side_effect=self.git_result), \
             patch.object(start, "restore_recorded_newlines", return_value=[]), \
             patch.object(start, "ensure_current", return_value={"status": "selected_current_verified", "path": CURRENT, "bundle_sha256": "bundle"}) as ensure:
            result = start.prepare_authoring(ROOT)
        ensure.assert_called_once()
        self.assertEqual(result["status"], "READY_TO_AUTHOR_NOT_FINAL_REPORT")
        self.assertEqual((result["data_tables"], result["required_figures"], result["source_fact_cards"]), (14, 10, 21))
        self.assertEqual(result["head_sha"], SHA)

    def test_stale_checkout_blocks_before_preparation(self):
        def stale(args, **kwargs):
            result = self.git_result(args, **kwargs)
            if args[1] == "ls-remote":
                result.stdout = "b"*40 + "\trefs/heads/main"
            return result
        with patch.object(start.subprocess, "run", side_effect=stale), \
             patch.object(start, "ensure_current") as ensure:
            with self.assertRaisesRegex(start.ValidationError, "differs"):
                start.prepare_authoring(ROOT)
        ensure.assert_not_called()

    def test_ensure_dispatch_does_not_rebuild(self):
        with patch.object(handoff, "ensure_current", return_value={"status":"selected_current_verified"}) as ensure, \
             patch.object(handoff, "prepare_current") as prepare, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(handoff.main(["ensure"]), 0)
        ensure.assert_called_once()
        prepare.assert_not_called()

    def test_current_failure_blocks_before_asset_extraction(self):
        with patch.object(start, "check_checkout", return_value=SHA), \
             patch.object(start, "restore_recorded_newlines", return_value=[]), \
             patch.object(start, "ensure_current", side_effect=start.ValidationError("source mismatch")), \
             patch.object(start, "render_cards") as cards:
            with self.assertRaisesRegex(start.ValidationError, "source mismatch"):
                start.prepare_authoring(ROOT)
        cards.assert_not_called()

    def test_exact_newline_recovery_and_other_mutation_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            current=root/start.CURRENT
            current.mkdir(parents=True)
            src=root/start.RUN/"sample.json"
            expected=b'{"value":1}\r\n'
            src.write_bytes(expected.replace(b"\r\n",b"\n"))
            record={"path":src.relative_to(root).as_posix(), "sha256":start.digest(expected), "bytes":len(expected)}
            facts=current/"report_facts.json"
            facts.write_text(json.dumps({"source_records":{"sample":record}}),encoding="utf-8")
            (current/"handoff_manifest.json").write_text(json.dumps({"source_files":[record],"artifacts":{"report_facts.json":start.digest(facts.read_bytes())}}),encoding="utf-8")
            self.assertEqual(start.restore_recorded_newlines(root),[record["path"]])
            self.assertEqual(src.read_bytes(),expected)
            self.assertEqual(start.restore_recorded_newlines(root),[])
            src.write_bytes(b'{"value":2}\n')
            with self.assertRaisesRegex(start.ValidationError,"not LF/CRLF"):
                start.restore_recorded_newlines(root)
            self.assertEqual(src.read_bytes(),b'{"value":2}\n')
