import runpy
import tempfile
import unittest
from pathlib import Path

app = runpy.run_path(str(Path(__file__).with_name("__main__.py")))

class FormTests(unittest.TestCase):
    def test_empty_config_has_no_null_links(self):
        self.assertNotIn("contact_links:",app["chooser_config"]("", "", ""))

    def test_no_overwrite_even_for_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / app["TEMPLATE_DIR"] / "bug.yml"
            p.parent.mkdir(parents=True)
            p.touch()
            self.assertEqual(app["apply_files"](root, {"bug.yml":"new"}, False), ([], ["bug.yml"]))
            self.assertEqual(p.read_bytes(), b"")

    def test_reject_invalid_contact_url(self):
        for url in ("file:///tmp/local", "https://example.test\n  extra: true", "https://u:p@example.test"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                app["chooser_config"](url, "", "")

    def test_git_origin_not_first_remote(self):
        with tempfile.TemporaryDirectory() as d:
            repo = Path(d)
            (repo/".git").mkdir()
            (repo/".git/config").write_text('[remote "upstream"]\nurl = https://github.com/x/y.git\n'
                '[remote "origin"]\nurl = git@github.com:acme/app.git\n',encoding="utf-8")
            self.assertEqual(app["git_origin"](repo), "https://github.com/acme/app")
