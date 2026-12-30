import os
import tempfile
import unittest

from konsumo.repository import add_record, list_records
from konsumo.web.app import route
from konsumo.web.auth import create_user


class RecordSearchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]
        self.other = create_user("Bob", "bob_user", "StrongPassword!42", self.db)["id"]
        self.add("2026-01-01", "Guests over")
        self.add("2026-01-02", "50% off")
        for day in range(1, 29):
            self.add(f"2026-02-{day:02d}", "")
        add_record("water", "2026-01-01", 3, notes="Guests too", db_path=self.db, user_id=self.other)

    def tearDown(self):
        self.temp.cleanup()

    def add(self, date, notes):
        add_record("water", date, 3, notes=notes, db_path=self.db, user_id=self.user)

    def search(self, text, **kw):
        return [r["recorded_at"] for r in list_records(db_path=self.db, user_id=self.user, search=text, **kw)]

    def test_finds_older_readings_beyond_the_first_page(self):
        response = route("GET", "/records", {"q": ["guests"]}, {}, self.db, self.user)
        self.assertIn("2026-01-01", response.body)
        self.assertNotIn("2026-02-", response.body)

    def test_searches_dates_and_only_the_users_own_notes(self):
        self.assertEqual(self.search("2026-01"), ["2026-01-02", "2026-01-01"])
        self.assertEqual(self.search("GUESTS"), ["2026-01-01"])
        self.assertEqual(self.search("guests", resource="electricity"), [])

    def test_wildcard_characters_are_literal(self):
        self.assertEqual(self.search("50%"), ["2026-01-02"])
        self.assertEqual(self.search("%"), ["2026-01-02"])
        self.assertEqual(self.search("_"), [])


if __name__ == "__main__":
    unittest.main()
