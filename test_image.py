import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import numpy as np
from detect_image import detect


class ImageTests(unittest.TestCase):
    def test_blank(self):
        self.assertEqual(detect(np.zeros((128, 128, 3), dtype=np.uint8)), [])

    def test_sample(self):
        def run(arg):
            return subprocess.run([sys.executable, "detect_image.py", "astronaut-sample.png", str(arg)],
                                  capture_output=True, text=True)
        info = json.loads(run("--count-only").stdout)
        self.assertEqual(info["count"], 1)
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "copy.png"
            self.assertEqual(json.loads(run(out).stdout), info)
            initial = out.read_bytes()
            self.assertEqual(run(out).returncode, 2)
            self.assertEqual(out.read_bytes(), initial)

    def test_invalid_output_extension(self):
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "result.txt"
            run = subprocess.run([sys.executable, "detect_image.py", "astronaut-sample.png", str(target)],
                                 capture_output=True, text=True)
            self.assertIn("Choose a .png", run.stderr)
            self.assertFalse(target.exists())
