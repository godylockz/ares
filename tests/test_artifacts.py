#!/usr/bin/env python3
# -- coding: utf-8 --
"""Check the binary contract consumed by both PoCs."""

# Imports
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
MARKER = b"\xa5" * 64


class ArtifactTests(unittest.TestCase):
    def test_both_relays_expose_one_configuration_field(self):
        for name in ("ares_relay.exe", "ares_system_relay.exe"):
            with self.subTest(name=name):
                data = (ROOT / name).read_bytes()
                self.assertTrue(data.startswith(b"MZ"))
                self.assertEqual(data.count(MARKER), 1)
                self.assertLessEqual(len(data), 16 * 1024 * 1024)


if __name__ == "__main__":
    unittest.main()
