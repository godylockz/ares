#!/usr/bin/env python3
# -- coding: utf-8 --
"""Exercise the one-command relay entry point without a Windows target."""

# Imports
import os
from pathlib import Path
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(os.name == "nt" or shutil.which("mono"), "Windows or Mono required")
class OfflineTests(unittest.TestCase):
    def run_relay(self, name, *arguments):
        command = [str(ROOT / name), *arguments]
        if os.name != "nt":
            command.insert(0, "mono")
        return subprocess.run(command, capture_output=True, text=True, timeout=10)

    def test_system_mode_rejects_oversized_command(self):
        import base64

        encoded = base64.b64encode(b"A" * 65).decode("ascii")
        result = self.run_relay("ares_system_relay.exe", "--offline", encoded)
        self.assertEqual(result.returncode, 1)
        self.assertIn("ARES_ERROR: command must contain 1 to 64", result.stdout)
        self.assertNotIn("ARES_SYSTEM:", result.stdout)

    def test_worker_relay_rejects_offline_arguments(self):
        result = self.run_relay("ares_relay.exe", "--offline", "QQ==")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "ARES_ERROR: invalid arguments")


if __name__ == "__main__":
    unittest.main()
