import os
import shutil
import subprocess
import sys
import unittest
from datetime import timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

import generate as gen  # noqa: E402


class GenerateTests(unittest.TestCase):
    def setUp(self):
        # Keep the scratch repo inside the checkout instead of the system temp
        # folder, and create it with plain mkdir(): some sandboxes deny access
        # to directories created by tempfile with mode 0o700.
        self.root = REPO_ROOT / "tests" / f".tmp-gen-{os.getpid()}"
        if self.root.exists():
            shutil.rmtree(self.root, ignore_errors=True)
        self.root.mkdir(parents=True)
        (self.root / "README.md").write_text(
            "# test\n\n" + gen.INDEX_START + "\n" + gen.INDEX_END + "\n",
            encoding="utf-8",
        )

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def test_all_templates_generate_and_run(self):
        for offset in range(len(gen.TEMPLATES)):
            day = gen.EPOCH + timedelta(days=offset)
            project = gen.generate(day, root=self.root, quiet=True)
            self.assertIsNotNone(project, msg=day.isoformat())
            readme = (project / "README.md").read_text(encoding="utf-8")
            self.assertNotIn("{{", readme)
            entry = project / gen.template_for(day).entry
            proc = subprocess.run(
                [sys.executable, str(entry), "--demo", "--seed", "123"],
                cwd=project,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=120,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            self.assertTrue(proc.stdout.strip(), msg=day.isoformat())

    def test_index_lists_every_project(self):
        for offset in range(len(gen.TEMPLATES)):
            gen.generate(gen.EPOCH + timedelta(days=offset), root=self.root, quiet=True)
        index = (self.root / "README.md").read_text(encoding="utf-8")
        self.assertEqual(index.count("](projects/"), len(gen.TEMPLATES))
        newest = (gen.EPOCH + timedelta(days=len(gen.TEMPLATES) - 1)).isoformat()
        first_link = index.split("](projects/", 1)[1]
        self.assertTrue(first_link.startswith(newest), first_link[:20])

    def test_same_day_is_idempotent(self):
        day = gen.EPOCH
        first = gen.generate(day, root=self.root, quiet=True)
        self.assertIsNotNone(first)
        index_before = (self.root / "README.md").read_text(encoding="utf-8")
        second = gen.generate(day, root=self.root, quiet=True)
        self.assertIsNone(second)
        self.assertEqual(
            (self.root / "README.md").read_text(encoding="utf-8"), index_before
        )
        self.assertEqual(len(list((self.root / "projects").iterdir())), 1)

    def test_index_is_rebuilt_when_project_exists(self):
        day = gen.EPOCH
        gen.generate(day, root=self.root, quiet=True)
        readme_path = self.root / "README.md"
        text = readme_path.read_text(encoding="utf-8")
        start = text.index(gen.INDEX_START) + len(gen.INDEX_START)
        end = text.index(gen.INDEX_END)
        broken = text[:start] + "\n" + text[end:]
        readme_path.write_text(broken, encoding="utf-8")
        self.assertNotIn("](projects/", broken)
        self.assertIsNone(gen.generate(day, root=self.root, quiet=True))
        repaired = readme_path.read_text(encoding="utf-8")
        self.assertIn("](projects/", repaired)
        self.assertIn(day.isoformat(), repaired)

    def test_all_templates_are_registered(self):
        on_disk = {
            path.name for path in (REPO_ROOT / "templates").iterdir() if path.is_dir()
        }
        registered = {template.slug for template in gen.TEMPLATES}
        self.assertEqual(on_disk, registered)

    def test_entry_files_exist(self):
        for template in gen.TEMPLATES:
            entry = gen.TEMPLATES_DIR / template.slug / template.entry
            self.assertTrue(entry.is_file(), msg=template.slug)


if __name__ == "__main__":
    unittest.main()
