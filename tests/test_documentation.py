"""Integration checks for the versioned documentation and its read-only browser."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sp06_crisp"))
from documentation import document_path, load_catalog


class DocumentationTest(unittest.TestCase):
    def test_catalog_assets_and_module_references(self):
        catalog = load_catalog()
        self.assertEqual(len(catalog["manuals"]), 10)
        self.assertEqual(len(catalog["diagrams"]), 10)
        for item in catalog["manuals"]:
            self.assertTrue(document_path(item["path"]).read_text(encoding="utf8").startswith("# "))
        kinds = []
        for item in catalog["diagrams"]:
            for field in ("source", "image", "svg"):
                self.assertGreater(document_path(item[field]).stat().st_size, 50)
            kinds.append(document_path(item["source"]).read_text(encoding="utf8").splitlines()[0])
        self.assertEqual(kinds.count("sequenceDiagram"), 5)
        self.assertEqual(kinds.count("stateDiagram-v2"), 3)
        self.assertEqual(kinds.count("flowchart TB"), 2)

    def test_paths_cannot_escape_documentation_root(self):
        for value in ("../README.md", str(ROOT / "README.md")):
            with self.assertRaises(ValueError):
                document_path(value)

    def test_documentation_view_does_not_start_training(self):
        from streamlit.testing.v1 import AppTest
        code = "from documentation import render\nrender()"
        test = AppTest.from_string(code).run(timeout=30)
        self.assertEqual(len(test.exception), 0)
        test.selectbox(key="docs-manual").select("Manual de usuario").run()
        self.assertEqual(len(test.exception), 0)
        test.selectbox(key="docs-diagram").select("Secuencia de recuperación e inferencia").run()
        self.assertEqual(len(test.exception), 0)

    def test_main_application_routes_to_documentation(self):
        from streamlit.testing.v1 import AppTest
        test = AppTest.from_file(str(ROOT / "sp06_crisp/app.py")).run(timeout=30)
        self.assertEqual(len(test.exception), 0)
        test.sidebar.radio[0].set_value("Documentación y manuales").run(timeout=30)
        self.assertEqual(len(test.exception), 0)
        self.assertEqual(test.title[0].value, "Documentación y manuales de SP-06")


if __name__ == "__main__":
    unittest.main()
