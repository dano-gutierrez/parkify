import sqlite3
import unittest
from pathlib import Path


class StreetEdgeTests(unittest.TestCase):
    def test_bay_and_laguna_offline(self):
        reference = Path(__file__).resolve().parents[1] / "App" / "StreetEdges.sqlite"
        with sqlite3.connect(reference.as_uri() + "?mode=ro", uri=True) as db:
            # Bay and Laguna in SFMTA's right-of-way inventory. The diagonal zone
            # across Bay has no blockface. Two other zone groups lie on islands.
            for block, expected in [
                ("", False),
                ("49b198ba-a9ee-4112-93fc-cf6da61882e6", False),
                ("e866ddb5-f29d-4c4c-92bd-617c6ad9e100", False),
                ("0f573511-0f24-47b7-93ec-941d38487cf6", True),
                ("cc5fdd06-4ec0-40bf-867e-87cbf46d5cb9", True),
                ("dd8d25ba-fe33-4307-84f8-de33c4722292", True),
            ]:
                with self.subTest(block=block):
                    row = db.execute("select 1 from street_edge where block=?", (block,)).fetchone()
                    self.assertEqual(row is not None, expected)
