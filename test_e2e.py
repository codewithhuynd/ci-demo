import subprocess
import sys
import unittest


def run_app(*args):
    """Chay chuong trinh nhu nguoi dung go lenh trong terminal."""
    return subprocess.run(
        [sys.executable, "app.py", *args],
        capture_output=True, text=True, timeout=30,
    )


class TestAppEndToEnd(unittest.TestCase):
    def test_user_enters_valid_score(self):
        result = run_app("0")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Hop le", result.stdout)

    def test_user_enters_out_of_range_score(self):
        result = run_app("10.5")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Khong hop le", result.stdout)

    def test_user_enters_text(self):
        result = run_app("abc")
        self.assertEqual(result.returncode, 2)
        self.assertIn("phai la so", result.stdout)


if __name__ == "__main__":
    unittest.main()
