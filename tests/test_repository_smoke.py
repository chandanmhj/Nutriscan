from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositorySmoke(unittest.TestCase):
    def test_entrypoint(self):
        import ast

        path = ROOT / "app/bot.py"
        source = path.read_text(encoding="utf-8-sig")
        tree = ast.parse(source)
        compile(tree, str(path), "exec")
        names = {getattr(item, "name", None) for item in tree.body}
        names.update(item.id for item in ast.walk(tree) if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store))
        self.assertIn("create_app", names)

    def test_python_sources_compile(self):
        for relative in (
            'app/bot.py',
            'app/db.py',
            'app/formatter.py',
            'app/rules.py',
            'app/vision.py',
            'main.py',
        ):
            with self.subTest(path=relative):
                compile((ROOT / relative).read_bytes(), relative, "exec")

    def test_sodium_thresholds(self):
        import runpy
        check = runpy.run_path(str(ROOT / "app/rules.py"))["check"]
        self.assertEqual(check({"sodium_mg": 400}), [])
        self.assertEqual(check({"sodium_mg": 401})[0].level, "warning")
        self.assertEqual(check({"sodium_mg": 600})[0].level, "danger")
        self.assertEqual(check({"sodium_mg": "unknown"}), [])


if __name__ == "__main__":
    unittest.main()
