"""Exercise the same stdin and stdout interface as the judge."""

import subprocess
import sys
import unittest
from pathlib import Path


class PartyTests(unittest.TestCase):
    def check_depth(self, managers, expected):
        source = "\n".join(map(str, [len(managers), *managers])) + "\n"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("115A.py"))],
            input=source, text=True, capture_output=True, check=True, timeout=5,
        )
        self.assertEqual(result.stdout.strip(), str(expected))

    def test_one_employee(self):
        self.check_depth([-1], 1)

    def test_independent_roots(self):
        self.check_depth([-1, -1, -1], 1)

    def test_multiple_trees(self):
        self.check_depth([-1, 1, 2, -1, 4], 3)

    def test_manager_appears_later(self):
        self.check_depth([3, 1, -1, 3], 3)

    def test_deep_chain(self):
        self.check_depth([-1, *range(1, 2000)], 2000)
