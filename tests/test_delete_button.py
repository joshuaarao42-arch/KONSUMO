import os
import re
import tempfile
import unittest

from konsumo.repository import add_record, list_records
from konsumo.web.app import route
from konsumo.web.auth import create_user


class DeleteButtonTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.temp.name, "test.sqlite3")
        self.user = create_user("Alice", "alice_user", "StrongPassword!42", self.db)["id"]
        self.other = create_user("Bob", "bob_user", "StrongPassword!42", self.db)["id"]
        add_record("water", "2026-01-01", 3, db_path=self.db, user_id=self.user)
        self.record_id = self.readings()[0]["id"]

    def tearDown(self):
        self.temp.cleanup()

    def readings(self):
        return list_records(db_path=self.db, user_id=self.user)

    def test_edit_page_deletes_the_reading_after_a_confirmation(self):
        body = route("GET", f"/records/{self.record_id}/edit", {}, {}, self.db, self.user).body
        form = re.search(r'<form method="post" action="(/records/\d+/delete)" onsubmit="([^"]+)"', body)
        self.assertIsNotNone(form, "no delete button on the edit page")
        self.assertIn("return confirm(", form.group(2))
        self.assertEqual(route("POST", form.group(1), {}, {}, self.db, self.other).status, 404)
        self.assertEqual(len(self.readings()), 1)
        self.assertEqual(route("POST", form.group(1), {}, {}, self.db, self.user).redirect_to, "/records")
        self.assertEqual(self.readings(), [])

    def test_a_new_reading_has_nothing_to_delete(self):
        self.assertNotIn("/delete", route("GET", "/records/new", {}, {}, self.db, self.user).body)


if __name__ == "__main__":
    unittest.main()
