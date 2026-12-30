import csv
import io
import os
import tempfile
import unittest

from konsumo.repository import add_record
from konsumo.web.app import route
from konsumo.web.auth import create_user


class CsvExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]
        self.other = create_user("Bob", "bob_user", "StrongPassword!42", self.db)["id"]

    def tearDown(self):
        self.temp.cleanup()

    def add(self, resource, date, amount, user=None, **kw):
        add_record(resource, date, amount, db_path=self.db, user_id=user or self.user, **kw)

    def export(self, **query):
        response = route("GET", "/records/export", {k: [v] for k, v in query.items()}, {}, self.db, self.user)
        self.assertEqual(response.status, 200)
        self.assertTrue(response.body.startswith("\ufeff"))
        return response, list(csv.reader(io.StringIO(response.body[1:])))

    def test_exports_every_page_of_the_users_own_readings(self):
        for day in range(1, 31):
            self.add("water", f"2026-01-{day:02d}T08:00", 3)
        self.add("water", "2026-01-01", 99, user=self.other)
        response, rows = self.export()
        self.assertIn("attachment", response.headers["Content-Disposition"])
        self.assertEqual(len(rows), 31)
        self.assertEqual(rows[1][:4], ["2026-01-30 08:00", "water", "3.0", "m³"])
        self.assertNotIn("99.0", [r[2] for r in rows])

    def test_follows_the_search_and_resource_on_the_page(self):
        self.add("water", "2026-01-01", 3, notes="Piñata party", cost=50)
        self.add("electricity", "2026-01-02", 4, notes="party lights")
        self.add("water", "2026-01-03", 5)
        page = route("GET", "/records", {"q": ["party"], "resource": ["water"]}, {}, self.db, self.user).body
        self.assertIn('href="/records/export?q=party&amp;resource=water"', page)
        _, rows = self.export(q="party", resource="water")
        self.assertEqual(rows[1:], [["2026-01-01", "water", "3.0", "m³", "50.00", "Piñata party"]])

    def test_notes_cannot_run_as_spreadsheet_formulas(self):
        for i, note in enumerate(["=1+1", "+1", "-1", "@SUM(A1)", "  =1+1", "ok, \"fine\""]):
            self.add("water", f"2026-01-0{i + 1}", 3, notes=note)
        _, rows = self.export()
        self.assertEqual([r[5] for r in rows[1:]][::-1], ["'=1+1", "'+1", "'-1", "'@SUM(A1)", "'  =1+1", "ok, \"fine\""])

    def test_no_button_without_readings(self):
        self.assertNotIn("/records/export", route("GET", "/records", {}, {}, self.db, self.user).body)


if __name__ == "__main__":
    unittest.main()
