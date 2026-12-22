import tempfile
import unittest
from pathlib import Path

from inspect_kernel_tree import EXPECTED_DIRECTORIES, inspect_tree

class InspectKernelTreeTests(unittest.TestCase):
    def test_complete_tree(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in EXPECTED_DIRECTORIES:
                (root / name).mkdir()
            present, missing = inspect_tree(root)
            self.assertEqual(present, list(EXPECTED_DIRECTORIES))
            self.assertEqual(missing, [])

    def test_partial_tree(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("arch", "drivers", "include", "kernel"):
                (root / name).mkdir()
            present, missing = inspect_tree(root)
            self.assertEqual(present, ["arch", "drivers", "include", "kernel"])
            self.assertIn("Documentation", missing)
            self.assertIn("fs", missing)

    def test_regular_file_does_not_count_as_directory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "arch").write_text("not a directory", encoding="utf-8")
            present, missing = inspect_tree(root)
            self.assertNotIn("arch", present)
            self.assertIn("arch", missing)

if __name__ == "__main__":
    unittest.main()
