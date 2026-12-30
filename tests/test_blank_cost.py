import os
import tempfile
import unittest

from konsumo.analytics import tiered_cost
from konsumo.database import connect
from konsumo.repository import add_record, get_record
from konsumo.web.app import route
from konsumo.web.auth import create_user


class BlankCostTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]
        self.record = add_record("electricity", "2026-01-01", 10, db_path=self.db, user_id=self.user)

    def tearDown(self):
        self.temp.cleanup()

    def edit(self, cost):
        form = {"resource": "electricity", "recorded_at": "2026-01-01", "amount": "20", "cost": cost}
        return route("POST", f"/records/{self.record}/edit", {}, form, self.db, self.user)

    def records_page(self):
        return route("GET", "/records", {}, {}, self.db, self.user)

    def test_blank_cost_is_estimated_when_editing(self):
        self.assertEqual(self.edit("").status, 302)
        self.assertEqual(get_record(self.record, self.db, self.user)["cost"], tiered_cost(20, "electricity"))
        self.assertEqual(self.records_page().status, 200)

    def test_entered_cost_is_kept(self):
        for cost in ("0", "123.45"):
            self.edit(cost)
            self.assertEqual(get_record(self.record, self.db, self.user)["cost"], float(cost))

    def test_records_page_opens_with_a_previously_saved_empty_cost(self):
        with connect(self.db) as conn:
            conn.execute("UPDATE consumption SET cost=NULL WHERE id=?", (self.record,))
        self.assertIn("—", self.records_page().body)


if __name__ == "__main__":
    unittest.main()
