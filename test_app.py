import tempfile
import unittest
from pathlib import Path

import app


class RenderIndexTests(unittest.TestCase):
    def test_escapes_html_from_arguments(self):
        page = app.render_index(title="<script>alert(1)</script>")
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>alert(1)</script>", page)

    def test_lists_stages_in_pipeline_order(self):
        page = app.render_index()
        positions = [page.index(f"<li>{stage}</li>") for stage in app.STAGES]
        self.assertEqual(positions, sorted(positions))


class BuildTests(unittest.TestCase):
    def test_build_writes_index_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            index = app.build(Path(tmp) / "dist")
            self.assertEqual(index.name, "index.html")
            self.assertTrue(index.is_file())
            self.assertIn("Laboratorio CI/CD", index.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
