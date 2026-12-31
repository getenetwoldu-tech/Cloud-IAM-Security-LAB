"""Additional synthetic packaging checks, not part of original Mac test run."""
import json
import tempfile
import unittest
from pathlib import Path
from scripts.sanitize_cloudtrail import sanitize

class TestSanitization(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.event = {"eventID":"fixture-only", "eventName":"ConsoleLogin",
                      "userIdentity":{"type":"Root","accountId":"PRIVATE_DUMMY"},
                      "sourceIPAddress":"PRIVATE_DUMMY",
                      "additionalEventData":{"MFAUsed":"Yes","MFAIdentifier":"PRIVATE_DUMMY"},
                      "responseElements":{"ConsoleLogin":"Success"}}
    def write(self,name,data):
        path=self.root/name
        path.write_text(json.dumps(data))
        return path
    def test_allowlist_and_deduplication(self):
        a=self.write("a.json",{"Records":[self.event]})
        b=self.write("b.json",{"Events":[{"CloudTrailEvent":json.dumps(self.event)}]})
        records,total,duplicates=sanitize([a,b])
        self.assertEqual((total,duplicates),(2,1))
        self.assertEqual(records,[{"record_id":1,"event_name":"ConsoleLogin",
             "identity_type":"Root","mfa_used":"Yes","outcome":"Success"}])
        self.assertNotIn("PRIVATE_DUMMY",json.dumps(records))
    def test_conflict_is_rejected(self):
        a=self.write("a.json",{"Records":[self.event]})
        b=self.write("b.json",{"Records":[dict(self.event,eventName="CreateUser")]})
        with self.assertRaises(ValueError): sanitize([a,b])
    def test_missing_id_is_rejected(self):
        e=dict(self.event); del e["eventID"]
        with self.assertRaises(ValueError): sanitize([self.write("a.json",[e])])
    def test_unknown_mfa_preserved_as_unknown(self):
        e=dict(self.event,additionalEventData={})
        self.assertEqual(sanitize([self.write("a.json",[e])])[0][0]["mfa_used"],"Unknown")
