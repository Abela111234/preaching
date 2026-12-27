from __future__ import annotations

import json
import unittest
from pathlib import Path


class KaggleNotebookTests(unittest.TestCase):
    def test_notebook_is_valid_json_and_code_cells_compile(self):
        repo_root = Path(__file__).resolve().parents[1]
        notebook_path = repo_root / "notebooks" / "Studio_Kaggle.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))

        self.assertIsInstance(notebook.get("cells"), list)
        self.assertGreater(len(notebook["cells"]), 0)
        for index, cell in enumerate(notebook["cells"]):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            compile(source, f"{notebook_path.name}:cell-{index}", "exec")

    def test_notebook_has_resource_guards_and_model_smoke_test(self):
        repo_root = Path(__file__).resolve().parents[1]
        notebook = json.loads(
            (repo_root / "notebooks" / "Studio_Kaggle.ipynb").read_text(encoding="utf-8")
        )
        code = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook["cells"]
            if cell.get("cell_type") == "code"
        )

        self.assertIn("ALLOW_SOURCE_BUILD = False", code)
        self.assertIn("sys.version_info[:2]", code)
        self.assertIn("runtime.smoke_test()", code)
        self.assertIn("studio_workspace", code)


if __name__ == "__main__":
    unittest.main()
