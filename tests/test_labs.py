import hashlib
from pathlib import Path
import tempfile
import unittest
from labs.file_integrity import digest_file, matches
from labs.timeline import timeline
DATA = Path(__file__).resolve().parents[1] / "data"

class LabTests(unittest.TestCase):
    def test_digest(self):
        self.assertEqual(digest_file(DATA / "evidence.txt"), hashlib.sha256((DATA / "evidence.txt").read_bytes()).hexdigest())
    def test_compare(self):
        self.assertTrue(matches("a" * 64, "A" * 64))
        self.assertFalse(matches("a" * 64, "b" * 64))
        with self.assertRaises(ValueError):
            matches("a" * 64, "invalid")
    def test_timeline(self):
        events = timeline(DATA / "events.csv")
        self.assertEqual([event[1] for event in events], ["4625", "4624", "4688"])
        self.assertEqual([event[0].minute for event in events], [0, 2, 5])
    def test_missing_timezone(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("timestamp,event_id,description\n2026-01-15T09:00:00,4624,sample\n")
            with self.assertRaises(ValueError):
                timeline(path)

if __name__ == "__main__":
    unittest.main()
