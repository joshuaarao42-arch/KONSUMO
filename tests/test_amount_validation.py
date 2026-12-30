import os
import tempfile
import unittest

from konsumo.repository import add_record, get_record, list_records
from konsumo.web import views
from konsumo.web.app import route
from konsumo.web.auth import create_user


class AmountValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]

    def tearDown(self):
        self.temp.cleanup()

    def save(self, path="/records/new", **changes):
        form = {"resource": "water", "recorded_at": "2026-01-01", "amount": "5", "cost": "", **changes}
        return route("POST", path, {}, form, self.db, self.user)

    def test_impossible_values_are_rejected(self):
        for bad in ({"amount": "inf"}, {"amount": "nan"}, {"amount": "-1"},
                    {"cost": "-99"}, {"cost": "inf"}, {"cost": "nan"}):
            with self.subTest(**bad):
                response = self.save(**bad)
                self.assertEqual(response.status, 400)
                self.assertIn("must be", response.body)
        self.assertEqual(list_records(db_path=self.db, user_id=self.user), [])

    def test_a_rejected_edit_changes_nothing(self):
        record = add_record("water", "2026-01-01", 5, db_path=self.db, user_id=self.user)
        before = get_record(record, self.db, self.user)
        self.assertEqual(self.save(f"/records/{record}/edit", cost="-1").status, 400)
        self.assertEqual(get_record(record, self.db, self.user), before)

    def test_error_pages_open_and_escape_their_message(self):
        for method, path in (("GET", "/nowhere"), ("GET", "/records/999/edit"), ("POST", "/records/999/delete")):
            with self.subTest(path=path):
                self.assertEqual(route(method, path, {}, {}, self.db, self.user).status, 404)
        self.assertNotIn("<img", views.error_page("<img src=x>", "1.0"))

    def test_zero_cost_is_allowed(self):
        self.assertEqual(self.save(cost="0").status, 302)

    def test_quote_rejects_infinite_amounts(self):
        form = {"_json": {"amount": float("inf"), "resource": "water"}}
        self.assertEqual(route("POST", "/api/quote", {}, form, self.db, self.user).status, 400)


if __name__ == "__main__":
    unittest.main()
