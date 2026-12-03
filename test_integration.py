import os
import tempfile
import unittest

from grades import GradeBook


class TestGradeBookIntegration(unittest.TestCase):
    """Kiem thu tich hop: score.py + grades.py + SQLite that."""

    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        db_path = os.path.join(self.tmpdir.name, "grades.db")
        self.book = GradeBook(db_path)

    def tearDown(self):
        self.book.close()
        self.tmpdir.cleanup()

    def test_valid_scores_are_saved(self):
        self.book.add("An", 8)
        self.book.add("Binh", 0)
        self.assertEqual(self.book.count(), 2)
        self.assertEqual(self.book.average(), 4)

    def test_invalid_score_is_rejected_and_not_saved(self):
        with self.assertRaises(ValueError):
            self.book.add("Chi", 10.5)
        self.assertEqual(self.book.count(), 0)


if __name__ == "__main__":
    unittest.main()
