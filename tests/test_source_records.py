import json
import unittest
from datetime import datetime
from pathlib import Path


class SourceRecordsTest(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "data" / "source_records.json"
        self.data = json.loads(path.read_text(encoding="utf-8"))

    def instant(self, value):
        instant = datetime.fromisoformat(value)
        self.assertIsNotNone(instant.utcoffset())
        return instant

    def test_source_documents_agree(self):
        old, new = self.data["declarations"][:2]
        self.assertEqual(old["ref"], new["ref"])
        self.assertLess(set(new["ingredient_lots"]), set(old["ingredient_lots"]))
        self.assertEqual({row["lot"] for row in self.data["label_links"] if row["label"] == "G17-43"}, {"R84", "R85"})
        confirm = self.data["confirmations"][0]
        self.assertLess(self.instant(confirm["at"]), self.instant(new["at"]))
        self.assertTrue(all("formula_fraction" not in x["scopes"] for x in self.data["case_scopes"]))

