import os
import tempfile
import unittest

from konsumo.repository import add_record
from konsumo.web.app import route
from konsumo.web.auth import create_user


class RecordPageNumberTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]
        for day in range(1, 29):
            add_record("water", f"2026-02-{day:02d}", 3, db_path=self.db, user_id=self.user)

    def tearDown(self):
        self.temp.cleanup()

    def page(self, value):
        return route("GET", "/records", {"page": [value]}, {}, self.db, self.user)

    def test_unusable_page_numbers_show_the_first_page(self):
        for value in ("abc", "", "1.5", "-3", "0"):
            with self.subTest(value=value):
                response = self.page(value)
                self.assertEqual(response.status, 200)
                self.assertIn("2026-02-28", response.body)

    def test_valid_and_very_large_page_numbers(self):
        self.assertIn("2026-02-01", self.page("2").body)
        self.assertEqual(self.page("9" * 30).status, 200)


if __name__ == "__main__":
    unittest.main()
