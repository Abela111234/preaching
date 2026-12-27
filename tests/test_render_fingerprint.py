from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from studio.renderer import source_fingerprint


class RenderFingerprintTests(unittest.TestCase):
    def test_fingerprint_changes_when_a_render_input_changes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            for relative in (
                "story/final_story.json",
                "storyboard/storyboard.json",
                "production/production_plan.json",
                "assets/vector_assets.json",
            ):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}", encoding="utf-8")

            original = source_fingerprint(root)
            (root / "storyboard/storyboard.json").write_text('{"revision": 2}', encoding="utf-8")
            changed = source_fingerprint(root)

            self.assertNotEqual(original, changed)

    def test_fingerprint_requires_every_source_artifact(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaises(FileNotFoundError):
                source_fingerprint(temp_dir)


if __name__ == "__main__":
    unittest.main()
