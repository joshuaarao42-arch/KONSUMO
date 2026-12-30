import os
import tempfile
import unittest

from konsumo.repository import add_record
from konsumo.web.app import route
from konsumo.web.auth import create_user


class RecordsNavigationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]

    def tearDown(self):
        self.temp.cleanup()

    def add(self, count, resource="water", notes=""):
        for day in range(1, count + 1):
            add_record(resource, f"2026-{(day - 1) // 28 + 1:02d}-{(day - 1) % 28 + 1:02d}", 3, notes=notes,
                       db_path=self.db, user_id=self.user)

    def page(self, **query):
        response = route("GET", "/records", {k: [v] for k, v in query.items()}, {}, self.db, self.user)
        self.assertEqual(response.status, 200)
        return response.body

    def test_every_reading_can_be_reached(self):
        self.add(60)
        seen, number = 0, 1
        while True:
            body = self.page(page=str(number))
            seen += body.count("/edit")
            if 'rel="next"' not in body:
                break
            number += 1
        self.assertEqual((seen, number), (60, 3))

    def test_no_page_links_when_everything_fits(self):
        self.add(25)
        body = self.page()
        self.assertNotIn('rel="next"', body)
        self.assertNotIn('rel="prev"', body)

    def test_links_keep_the_search_and_resource(self):
        self.add(30, notes="Tita & Tito")
        body = self.page(q="tita & tito", resource="water")
        self.assertIn('href="/records?q=tita+%26+tito&amp;resource=water&amp;page=2"', body)
        self.assertIn('value="tita &amp; tito"', body)
        self.assertIn('<option value="water" selected>', body)

    def test_empty_results_differ_from_an_empty_account(self):
        self.assertIn("No readings yet", self.page())
        self.add(1)
        self.assertIn("No readings match", self.page(q="nothing like this"))
        self.assertIn("No readings match", self.page(page="9"))

    def test_search_text_cannot_inject_html(self):
        self.assertNotIn("<img", self.page(q='"><img src=x onerror=alert(1)>'))


if __name__ == "__main__":
    unittest.main()
