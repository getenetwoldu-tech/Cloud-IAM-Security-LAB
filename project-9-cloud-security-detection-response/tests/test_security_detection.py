import json
import unittest
from pathlib import Path
from collections import Counter
from scripts.detect_security_events import detect

ROOT = Path(__file__).resolve().parents[1]
EVENTS = json.loads((ROOT / "data/simulated-security-events.json").read_text())

class TestSecurityDetection(unittest.TestCase):
    def check_event(self, record_id, expected):
        event = next(e for e in EVENTS if e["record_id"] == record_id)
        actual = [(f["rule_id"], f["severity"]) for f in detect(event)]
        self.assertCountEqual(actual, expected)
    def test_01_root_login(self): self.check_event(1, [("IAM-001","HIGH")])
    def test_02_login_without_mfa(self): self.check_event(2, [("IAM-002","HIGH")])
    def test_03_failed_login(self): self.check_event(3, [("IAM-003","MEDIUM")])
    def test_04_iam_policy_change(self): self.check_event(4, [("IAM-004","HIGH")])
    def test_05_access_key_creation(self): self.check_event(5, [("IAM-005","HIGH")])
    def test_06_cloudtrail_logging_change(self): self.check_event(6, [("LOG-001","CRITICAL")])
    def test_07_network_security_change(self): self.check_event(7, [("SEC-001","HIGH")])
    def test_08_normal_mfa_login(self): self.check_event(8, [])
    def test_09_multiple_findings(self): self.check_event(9, [("IAM-001","HIGH"),("IAM-002","HIGH")])
    def test_10_failed_policy_change(self): self.check_event(10, [("IAM-004","MEDIUM")])
    def test_11_failed_trail_deletion(self): self.check_event(11, [("LOG-001","HIGH")])
    def test_12_unknown_mfa_not_assumed_missing(self): self.check_event(12, [])
    def test_13_unmatched_event(self): self.check_event(13, [])
    def test_14_total_findings(self):
        self.assertEqual(sum(len(detect(e)) for e in EVENTS), 11)
    def test_15_severity_distribution(self):
        counts = Counter(f["severity"] for e in EVENTS for f in detect(e))
        self.assertEqual(counts, {"CRITICAL":1,"HIGH":8,"MEDIUM":2})
    def test_16_all_detection_rules(self):
        rules = {f["rule_id"] for e in EVENTS for f in detect(e)}
        self.assertEqual(rules, {"IAM-001","IAM-002","IAM-003","IAM-004","IAM-005","LOG-001","SEC-001"})
