import importlib
import pathlib
import unittest


class DistributionTests(unittest.TestCase):
    def test_public_top_level_modules_import(self):
        names = (
            "MC",
            "Meta",
            "Preset",
            "apolloCommon",
            "lobby",
            "lobbyGame",
            "master",
            "mod",
            "mod_log",
            "service",
        )

        for name in names:
            with self.subTest(name=name):
                self.assertIsNotNone(importlib.import_module(name))

    def test_representative_api_modules_import(self):
        names = (
            "mod.common.minecraftEnum",
            "mod.common.utils.mcmath",
            "Meta.TypeMeta",
            "mod_log",
        )

        for name in names:
            with self.subTest(name=name):
                self.assertIsNotNone(importlib.import_module(name))

    def test_all_upstream_sources_parse(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        source_roots = (
            "MC",
            "Meta",
            "Preset",
            "apolloCommon",
            "lobby",
            "lobbyGame",
            "master",
            "mod",
            "service",
        )
        paths = [root / "mod_log.py"]
        for source_root in source_roots:
            paths.extend((root / source_root).rglob("*.py"))

        self.assertEqual(294, len(paths))
        for path in paths:
            with self.subTest(path=str(path.relative_to(root))):
                source = path.read_bytes()
                compile(source, str(path), "exec")


if __name__ == "__main__":
    unittest.main()
