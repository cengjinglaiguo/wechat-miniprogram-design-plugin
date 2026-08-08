from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import unittest
import importlib.util
import tempfile
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE_PATH = ROOT / ".agents/plugins/marketplace.json"
PLUGIN_ROOT = ROOT / "plugins/wechat-miniprogram-design"
PLUGIN_MANIFEST_PATH = PLUGIN_ROOT / ".codex-plugin/plugin.json"
SOURCE_SKILL = ROOT / "wechat-miniprogram-design-spec"
PLUGIN_SKILL = PLUGIN_ROOT / "skills/wechat-miniprogram-design-spec"
PERSONAL_SKILL = Path.home() / ".codex/skills/wechat-miniprogram-design-spec"
SYNC_SCRIPT = ROOT / "scripts/sync_wechat_miniprogram_design_plugin.py"
VALIDATOR_SCRIPT = ROOT / "scripts/validate_wechat_miniprogram_design_plugin.py"
PLUGIN_README = PLUGIN_ROOT / "README.md"
PUBLIC_README = ROOT / "README.md"

EXPECTED_MARKETPLACE = {
    "name": "wechat-miniprogram-design-marketplace",
    "interface": {"displayName": "微信小程序设计规范"},
    "plugins": [
        {
            "name": "wechat-miniprogram-design",
            "source": {
                "source": "local",
                "path": "./plugins/wechat-miniprogram-design",
            },
            "policy": {
                "installation": "AVAILABLE",
                "authentication": "ON_INSTALL",
            },
            "category": "Creativity",
        }
    ],
}

EXPECTED_PLUGIN_MANIFEST = {
    "name": "wechat-miniprogram-design",
    "version": "0.1.4",
    "description": (
        "Evidence-based native WeChat Mini Program standards, contextual HTML/CSS "
        "prototype audits, versioned redesign checklists, and autonomous "
        "implementation workflows."
    ),
    "author": {"name": "cengjinglaiguo"},
    "keywords": [
        "wechat", "mini-program", "design-system", "design-token", "ui-audit",
        "vant", "weui", "tdesign", "wxml", "wxss", "html", "css",
    ],
    "skills": "./skills/",
    "interface": {
        "displayName": "微信小程序设计规范",
        "shortDescription": "微信原生小程序设计系统、审查与最优方案实施",
        "longDescription": (
            "为微信原生小程序制定通用设计规范和 Design Token，审查 WXML、WXSS、截图或"
            "明确用于小程序的 HTML/CSS 原型，输出版本化改版清单，默认采用最优方案"
            "直接实施并分层验证，仅在重大未决事项时询问。"
        ),
        "developerName": "cengjinglaiguo",
        "category": "Creativity",
        "capabilities": ["Interactive", "Read", "Write"],
        "defaultPrompt": [
            "为微信原生小程序制定通用设计规范和 Design Token。",
            "审查现有 WXML/WXSS、截图或明确用于微信小程序的 HTML/CSS 原型，"
            "并给出版本化改版清单。",
            "按最优方案直接实施明确需求，并输出分层验证结果。",
        ],
        "brandColor": "#07C160",
    },
}


def read_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


class ManifestTests(unittest.TestCase):
    def test_marketplace_manifest_exists_and_is_exact(self) -> None:
        self.assertTrue(MARKETPLACE_PATH.is_file(), "missing local marketplace manifest")
        self.assertEqual(read_json(MARKETPLACE_PATH), EXPECTED_MARKETPLACE)

    def test_plugin_manifest_exists_and_is_exact(self) -> None:
        self.assertTrue(PLUGIN_MANIFEST_PATH.is_file(), "missing plugin manifest")
        self.assertEqual(read_json(PLUGIN_MANIFEST_PATH), EXPECTED_PLUGIN_MANIFEST)

    def test_manifests_declare_only_the_skill_plugin(self) -> None:
        self.assertTrue(PLUGIN_MANIFEST_PATH.is_file(), "missing plugin manifest")
        manifest = read_json(PLUGIN_MANIFEST_PATH)
        self.assertIsInstance(manifest, dict)
        self.assertEqual(manifest["skills"], "./skills/")
        for undeclared_capability in ("apps", "mcpServers", "hooks"):
            self.assertNotIn(undeclared_capability, manifest)

    def test_default_prompt_respects_runtime_limit(self) -> None:
        manifest = read_json(PLUGIN_MANIFEST_PATH)
        self.assertLessEqual(len(manifest["interface"]["defaultPrompt"]), 3)

    def test_public_release_files_contain_no_private_absolute_paths(self) -> None:
        private_prefix = "/" + "Users/" + "chenxiaojunai"
        roots = (
            MARKETPLACE_PATH,
            PLUGIN_ROOT,
            SOURCE_SKILL,
            ROOT / "scripts",
            ROOT / "tests",
        )
        offenders: list[str] = []
        for root in roots:
            paths = (root,) if root.is_file() else root.rglob("*")
            for path in paths:
                if not path.is_file() or path.suffix not in {".json", ".md", ".py"}:
                    continue
                try:
                    text = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                if private_prefix in text:
                    offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [])

    def test_lifecycle_scripts_resolve_the_personal_skill_from_home(self) -> None:
        for script in (SYNC_SCRIPT, VALIDATOR_SCRIPT):
            with self.subTest(script=script.name):
                text = script.read_text(encoding="utf-8")
                self.assertIn("Path.home()", text)


class SyncScriptTests(unittest.TestCase):
    def load_sync_module(self):
        self.assertTrue(SYNC_SCRIPT.is_file(), "missing sync script")
        spec = importlib.util.spec_from_file_location("sync_plugin_skill", SYNC_SCRIPT)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def load_copy_helper(self):
        module = self.load_sync_module()
        self.assertFalse(
            hasattr(module, "synchronize_tree"),
            "sync script must not expose a public arbitrary-target interface",
        )
        helper = getattr(module, "_replace_tree", None)
        self.assertIsNotNone(helper, "missing private atomic replacement helper")
        return helper

    def test_configured_targets_contains_only_the_plugin_mirror(self) -> None:
        module = self.load_sync_module()
        self.assertEqual(module._configured_targets(), (module.PLUGIN_SKILL,))

    def test_sync_never_mutates_a_personal_duplicate(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            repo, source, plugin, personal = self.make_transaction_fixture(
                temporary,
                personal_exists=True,
            )
            original_personal = (personal / "SKILL.md").read_bytes()
            with self.patch_transaction_paths(module, repo, source, plugin, personal):
                with self.assertRaisesRegex(ValueError, "personal Skill duplicate shadows Plugin routing"):
                    module.sync_all()
            self.assertEqual((personal / "SKILL.md").read_bytes(), original_personal)

    def make_transaction_fixture(
        self,
        temporary: str,
        *,
        plugin_exists: bool = True,
        personal_exists: bool = False,
    ) -> tuple[Path, Path, Path, Path]:
        root = Path(temporary)
        repo = root / "repo"
        source = repo / SOURCE_SKILL.name
        plugin_root = repo / "plugins/wechat-miniprogram-design"
        plugin = plugin_root / "skills/wechat-miniprogram-design-spec"
        personal = root / "personal-skill"
        (repo / ".agents/plugins").mkdir(parents=True)
        (plugin_root / ".codex-plugin").mkdir(parents=True)
        shutil.copy2(MARKETPLACE_PATH, repo / ".agents/plugins/marketplace.json")
        shutil.copy2(
            PLUGIN_MANIFEST_PATH,
            plugin_root / ".codex-plugin/plugin.json",
        )
        shutil.copytree(SOURCE_SKILL, source)
        if plugin_exists:
            plugin.mkdir(parents=True)
            (plugin / "SKILL.md").write_text("plugin-old\n", encoding="utf-8")
        if personal_exists:
            personal.mkdir()
            (personal / "SKILL.md").write_text("personal-old\n", encoding="utf-8")
        return repo, source, plugin, personal

    @staticmethod
    def patch_transaction_paths(
        module,
        repo: Path,
        source: Path,
        plugin: Path,
        personal: Path,
    ):
        return mock.patch.multiple(
            module,
            REPO_ROOT=repo,
            SOURCE_SKILL=source,
            PLUGIN_SKILL=plugin,
            PERSONAL_SKILL=personal,
        )

    def test_sync_replaces_stale_files_and_copies_source(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            target.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            (target / "stale.md").write_text("stale\n", encoding="utf-8")
            replace_tree(source, target)
            self.assertEqual((target / "SKILL.md").read_text(encoding="utf-8"), "source\n")
            self.assertFalse((target / "stale.md").exists())

    def test_sync_has_no_public_arbitrary_target_interface(self) -> None:
        module = self.load_sync_module()
        self.assertFalse(hasattr(module, "synchronize_tree"))
        with mock.patch("sys.stdout"):
            self.assertEqual(module.main(["/tmp/arbitrary-target"]), 1)

    def test_sync_excludes_runtime_cache_files(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            (source / "__pycache__").mkdir(parents=True)
            (source / ".pytest_cache").mkdir()
            (source / "content").mkdir()
            (source / "__pycache__/cache.pyc").write_bytes(b"cache")
            (source / ".pytest_cache/state").write_text("state", encoding="utf-8")
            (source / ".DS_Store").write_bytes(b"metadata")
            (source / "content/bytecode.pyo").write_bytes(b"bytecode")
            (source / "content/rule.md").write_text("rule\n", encoding="utf-8")
            replace_tree(source, target)
            self.assertTrue((target / "content/rule.md").is_file())
            self.assertFalse((target / "__pycache__").exists())
            self.assertFalse((target / ".pytest_cache").exists())
            self.assertFalse((target / ".DS_Store").exists())
            self.assertFalse((target / "content/bytecode.pyo").exists())

    def test_sync_rejects_a_symlink_target(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            actual = root / "actual"
            target = root / "target-link"
            source.mkdir()
            actual.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            target.symlink_to(actual, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "symlink sync target"):
                replace_tree(source, target)

    def test_sync_rejects_a_symlinked_ancestor_before_mutating_targets(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            outside = root / "outside"
            linked_parent = root / "linked-parent"
            plugin_target = linked_parent / "plugin"
            personal_target = root / "personal"
            shutil.copytree(SOURCE_SKILL, source)
            outside.mkdir()
            (outside / "plugin").mkdir()
            (outside / "plugin/SKILL.md").write_text("old\n", encoding="utf-8")
            linked_parent.symlink_to(outside, target_is_directory=True)
            with (
                mock.patch.object(module, "SOURCE_SKILL", source),
                mock.patch.object(module, "PLUGIN_SKILL", plugin_target),
                mock.patch.object(module, "PERSONAL_SKILL", personal_target),
            ):
                with self.assertRaisesRegex(ValueError, "symlink sync target"):
                    module.sync_all()
            self.assertEqual(
                (outside / "plugin/SKILL.md").read_text(encoding="utf-8"), "old\n"
            )
            self.assertFalse(personal_target.exists())

    def test_replace_tree_restores_old_target_after_staging_rename_failure(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            target.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            (target / "SKILL.md").write_text("old\n", encoding="utf-8")
            original_rename = Path.rename

            def fail_staging_rename(path: Path, destination: Path) -> Path:
                if path.name.startswith(".target.sync-") and destination == target:
                    raise OSError("injected staging rename failure")
                return original_rename(path, destination)

            with mock.patch.object(Path, "rename", new=fail_staging_rename):
                with self.assertRaisesRegex(OSError, "injected staging rename failure"):
                    replace_tree(source, target)
            self.assertEqual((target / "SKILL.md").read_text(encoding="utf-8"), "old\n")
            self.assertEqual(list(root.glob(".target.sync-*")), [])
            self.assertEqual(list(root.glob(".target.backup-*")), [])

    def test_replace_tree_preserves_backup_when_recovery_fails(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            target.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            (target / "SKILL.md").write_text("old\n", encoding="utf-8")
            original_rename = Path.rename

            def fail_staging_and_restore(path: Path, destination: Path) -> Path:
                if path.name.startswith(".target.sync-") and destination == target:
                    raise OSError("injected staging rename failure")
                if path.name.startswith(".target.backup-") and destination == target:
                    raise OSError("injected backup restore failure")
                return original_rename(path, destination)

            with mock.patch.object(Path, "rename", new=fail_staging_and_restore):
                with self.assertRaisesRegex(RuntimeError, "previous target backup retained at") as caught:
                    replace_tree(source, target)
            backups = list(root.glob(".target.backup-*"))
            self.assertEqual(len(backups), 1)
            self.assertIn(str(backups[0]), str(caught.exception))
            self.assertEqual((backups[0] / "SKILL.md").read_text(encoding="utf-8"), "old\n")
            self.assertFalse(target.exists())
            self.assertEqual(list(root.glob(".target.sync-*")), [])

    def test_replace_tree_preserves_backup_when_new_target_removal_fails(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            target.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            (target / "SKILL.md").write_text("old\n", encoding="utf-8")
            original_rmtree = shutil.rmtree
            removal_attempted = False

            def fail_new_target_removal(path: Path, *args, **kwargs) -> None:
                nonlocal removal_attempted
                candidate = Path(path)
                if candidate == target:
                    removal_attempted = True
                    raise OSError("injected new target removal failure")
                original_rmtree(candidate, *args, **kwargs)

            def fail_validation() -> None:
                raise ValueError("injected final validation failure")

            with mock.patch.object(shutil, "rmtree", new=fail_new_target_removal):
                with self.assertRaisesRegex(RuntimeError, "previous target backup retained at") as caught:
                    module._replace_trees(source, (target,), fail_validation)
            self.assertTrue(removal_attempted, "rollback never attempted to remove the new target")
            backups = list(root.glob(".target.backup-*"))
            self.assertEqual(len(backups), 1)
            self.assertIn(str(backups[0]), str(caught.exception))
            self.assertEqual(
                (backups[0] / "SKILL.md").read_text(encoding="utf-8"),
                "old\n",
            )

    def test_rollback_reports_new_target_without_claiming_a_previous_backup(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            original_rmtree = shutil.rmtree
            removal_attempted = False

            def fail_new_target_removal(path: Path, *args, **kwargs) -> None:
                nonlocal removal_attempted
                candidate = Path(path)
                if candidate == target:
                    removal_attempted = True
                    raise OSError("injected new target removal failure")
                original_rmtree(candidate, *args, **kwargs)

            def fail_validation() -> None:
                raise ValueError("injected final validation failure")

            with mock.patch.object(shutil, "rmtree", new=fail_new_target_removal):
                with self.assertRaisesRegex(
                    RuntimeError,
                    "original target did not exist",
                ) as caught:
                    module._replace_trees(source, (target,), fail_validation)
            self.assertTrue(removal_attempted, "rollback never attempted to remove the new target")
            self.assertIn(str(target), str(caught.exception))
            self.assertIn("no previous backup existed", str(caught.exception))
            self.assertIn("new target could not be removed", str(caught.exception))
            self.assertNotIn("recoverable at no backup path remains", str(caught.exception))
            self.assertEqual(list(root.glob(".target.backup-*")), [])

    def test_rollback_reports_restored_target_when_only_staging_cleanup_fails(self) -> None:
        replace_tree = self.load_copy_helper()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            source = root / "source"
            target = root / "target"
            source.mkdir()
            target.mkdir()
            (source / "SKILL.md").write_text("source\n", encoding="utf-8")
            (target / "SKILL.md").write_text("old\n", encoding="utf-8")
            original_rename = Path.rename
            original_rmtree = shutil.rmtree
            cleanup_attempted = False

            def fail_staging_rename(path: Path, destination: Path) -> Path:
                if path.name.startswith(".target.sync-") and destination == target:
                    raise OSError("injected staging rename failure")
                return original_rename(path, destination)

            def fail_staging_cleanup(path: Path, *args, **kwargs) -> None:
                nonlocal cleanup_attempted
                candidate = Path(path)
                if candidate.name.startswith(".target.sync-"):
                    cleanup_attempted = True
                    raise OSError("injected staging cleanup failure")
                original_rmtree(candidate, *args, **kwargs)

            with (
                mock.patch.object(Path, "rename", new=fail_staging_rename),
                mock.patch.object(shutil, "rmtree", new=fail_staging_cleanup),
            ):
                with self.assertRaisesRegex(
                    RuntimeError,
                    "previous targets restored; staging cleanup failed",
                ) as caught:
                    replace_tree(source, target)
            staging = list(root.glob(".target.sync-*"))
            self.assertTrue(cleanup_attempted, "rollback never attempted staging cleanup")
            self.assertEqual(len(staging), 1)
            self.assertIn(str(staging[0]), str(caught.exception))
            self.assertEqual((target / "SKILL.md").read_text(encoding="utf-8"), "old\n")
            self.assertEqual(list(root.glob(".target.backup-*")), [])

    def test_cli_rejects_invalid_source_before_mutating_targets(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            repo = root / "repo"
            source = repo / "wechat-miniprogram-design-spec"
            plugin = repo / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            personal = root / "personal-skill"
            source.mkdir(parents=True)
            plugin.mkdir(parents=True)
            personal.mkdir()
            (source / "content.md").write_text("invalid\n", encoding="utf-8")
            (plugin / "SKILL.md").write_text("plugin-old\n", encoding="utf-8")
            (personal / "SKILL.md").write_text("personal-old\n", encoding="utf-8")
            output = io.StringIO()
            with (
                self.patch_transaction_paths(module, repo, source, plugin, personal),
                contextlib.redirect_stdout(output),
            ):
                self.assertEqual(module.main([]), 1)
            self.assertIn("ERROR:", output.getvalue())
            self.assertEqual(
                (plugin / "SKILL.md").read_text(encoding="utf-8"),
                "plugin-old\n",
            )
            self.assertEqual(
                (personal / "SKILL.md").read_text(encoding="utf-8"),
                "personal-old\n",
            )

    def test_sync_rolls_back_plugin_when_final_validation_fails(self) -> None:
        module = self.load_sync_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            repo, source, plugin, personal = self.make_transaction_fixture(temporary)
            original_rename = Path.rename

            def add_drift_after_plugin_replacement(path: Path, destination: Path) -> Path:
                result = original_rename(path, destination)
                if path.name.startswith(f".{plugin.name}.sync-") and destination == plugin:
                    (plugin / "DRIFT.md").write_text("drift\n", encoding="utf-8")
                return result

            with (
                self.patch_transaction_paths(module, repo, source, plugin, personal),
                mock.patch.object(Path, "rename", new=add_drift_after_plugin_replacement),
            ):
                with self.assertRaisesRegex(ValueError, "post-sync validation failed"):
                    module.sync_all()
            self.assertEqual(
                (plugin / "SKILL.md").read_text(encoding="utf-8"),
                "plugin-old\n",
            )
            self.assertFalse(personal.exists())


class PluginValidatorTests(unittest.TestCase):
    def load_validator_module(self):
        self.assertTrue(VALIDATOR_SCRIPT.is_file(), "missing plugin validator")
        spec = importlib.util.spec_from_file_location("validate_plugin", VALIDATOR_SCRIPT)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def make_fixture(
        self,
        temporary: str,
        *,
        personal_exists: bool = False,
    ) -> tuple[Path, Path]:
        fixture_root = Path(temporary) / "repo"
        personal = Path(temporary) / "personal-skill"
        (fixture_root / ".agents/plugins").mkdir(parents=True)
        shutil.copy2(MARKETPLACE_PATH, fixture_root / ".agents/plugins/marketplace.json")
        shutil.copytree(SOURCE_SKILL, fixture_root / SOURCE_SKILL.name)
        shutil.copytree(PLUGIN_ROOT, fixture_root / "plugins/wechat-miniprogram-design")
        if personal_exists:
            shutil.copytree(SOURCE_SKILL, personal)
        return fixture_root, personal

    def test_repository_plugin_is_valid_without_personal_duplicate(self) -> None:
        module = self.load_validator_module()
        self.assertEqual(module.validate_plugin(ROOT, PERSONAL_SKILL), [])

    def test_personal_copy_is_reported_as_a_routing_conflict(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(
                temporary,
                personal_exists=True,
            )
            errors = module.validate_plugin(fixture_root, personal)
            self.assertIn(
                f"personal Skill duplicate shadows Plugin routing: {personal}",
                errors,
            )

    def test_missing_personal_copy_is_valid(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            self.assertEqual(module.validate_plugin(fixture_root, personal), [])

    def test_changed_plugin_version_is_reported(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            manifest_path = fixture_root / "plugins/wechat-miniprogram-design/.codex-plugin/plugin.json"
            manifest = read_json(manifest_path)
            manifest["version"] = "version-one"
            manifest_path.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            errors = module.validate_plugin(fixture_root, personal)
            self.assertTrue(any("plugin manifest differs" in error for error in errors))
            self.assertTrue(any("strict semantic version" in error for error in errors))

    def test_prerelease_numeric_identifiers_reject_leading_zeroes(self) -> None:
        module = self.load_validator_module()
        for version in ("1.2.3-01", "1.2.3-alpha.01"):
            with self.subTest(version=version), tempfile.TemporaryDirectory(dir=ROOT) as temporary:
                fixture_root, personal = self.make_fixture(temporary)
                manifest_path = fixture_root / "plugins/wechat-miniprogram-design/.codex-plugin/plugin.json"
                manifest = read_json(manifest_path)
                manifest["version"] = version
                manifest_path.write_text(
                    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                errors = module.validate_plugin(fixture_root, personal)
                self.assertTrue(any("strict semantic version" in error for error in errors))

    def test_build_metadata_allows_numeric_leading_zeroes(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            manifest_path = fixture_root / "plugins/wechat-miniprogram-design/.codex-plugin/plugin.json"
            manifest = read_json(manifest_path)
            manifest["version"] = "1.2.3+01"
            manifest_path.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            errors = module.validate_plugin(fixture_root, personal)
            self.assertFalse(any("strict semantic version" in error for error in errors))

    def test_undeclared_runtime_capability_is_reported(self) -> None:
        module = self.load_validator_module()
        for capability in ("apps", "mcpServers", "hooks"):
            with self.subTest(capability=capability), tempfile.TemporaryDirectory(dir=ROOT) as temporary:
                fixture_root, personal = self.make_fixture(temporary)
                manifest_path = fixture_root / "plugins/wechat-miniprogram-design/.codex-plugin/plugin.json"
                manifest = read_json(manifest_path)
                manifest[capability] = "./undeclared.json"
                manifest_path.write_text(
                    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                errors = module.validate_plugin(fixture_root, personal)
                self.assertTrue(
                    any(
                        f"undeclared runtime capability: {capability}" in error
                        for error in errors
                    )
                )

    def test_plugin_mirror_drift_is_reported(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            mirror = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            (mirror / "DRIFT.md").write_text("drift\n", encoding="utf-8")
            errors = module.validate_plugin(fixture_root, personal)
            self.assertTrue(
                any("plugin skill differs from source: extra DRIFT.md" == error for error in errors)
            )

    def test_personal_duplicate_conflict_does_not_depend_on_content_equality(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(
                temporary,
                personal_exists=True,
            )
            (personal / "DRIFT.md").write_text("different\n", encoding="utf-8")
            errors = module.validate_plugin(fixture_root, personal)
            self.assertIn(
                f"personal Skill duplicate shadows Plugin routing: {personal}",
                errors,
            )

    def test_empty_directory_is_concrete_plugin_drift(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            mirror = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            (mirror / "empty").mkdir()
            errors = module.validate_plugin(fixture_root, personal)
            self.assertIn("plugin skill differs from source: extra empty", errors)

    def test_dangling_symlink_is_concrete_plugin_drift(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            mirror = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            (mirror / "dangling").symlink_to("not-present")
            errors = module.validate_plugin(fixture_root, personal)
            self.assertIn("plugin skill differs from source: extra dangling", errors)

    def test_directory_symlink_is_concrete_plugin_drift(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            mirror = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            target = mirror / "references"
            (mirror / "linked-references").symlink_to(target, target_is_directory=True)
            errors = module.validate_plugin(fixture_root, personal)
            self.assertIn("plugin skill differs from source: extra linked-references", errors)

    def test_symlink_skill_roots_are_rejected_before_source_validator_runs(self) -> None:
        module = self.load_validator_module()
        for kind, label in (
            ("source", "source"),
            ("plugin", "plugin mirror"),
            ("personal", "personal copy"),
        ):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory(dir=ROOT) as temporary:
                fixture_root, personal = self.make_fixture(
                    temporary,
                    personal_exists=kind == "personal",
                )
                source = fixture_root / SOURCE_SKILL.name
                plugin = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
                root = {"source": source, "plugin": plugin, "personal": personal}[kind]
                target = root.with_name(f"{root.name}-target")
                root.rename(target)
                root.symlink_to(target, target_is_directory=True)
                with mock.patch.object(module, "validate_skill_tree") as validator:
                    errors = module.validate_plugin(fixture_root, personal)
                self.assertIn(f"{label} skill symlink root: {root}", errors)
                validator.assert_not_called()

    def test_snapshot_tree_rejects_a_symlink_root_before_resolving_it(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            target = root / "target"
            target.mkdir()
            (target / "content.md").write_text("content\n", encoding="utf-8")
            link = root / "link"
            link.symlink_to(target, target_is_directory=True)
            errors: list[str] = []
            self.assertEqual(module.snapshot_tree(link, errors, "test copy"), {})
            self.assertEqual(errors, [f"test copy skill symlink root: {link}"])

    def test_symlink_ancestors_and_source_validator_are_rejected_before_execution(self) -> None:
        module = self.load_validator_module()
        cases = (
            ("plugin_skills", "plugin mirror"),
            ("personal_parent", "personal copy"),
            ("repo_root", "source"),
            ("source_validator", "source"),
        )
        for kind, label in cases:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory(dir=ROOT) as temporary:
                fixture_root, personal = self.make_fixture(
                    temporary,
                    personal_exists=kind == "personal_parent",
                )
                source = fixture_root / SOURCE_SKILL.name
                if kind == "plugin_skills":
                    component = fixture_root / "plugins/wechat-miniprogram-design/skills"
                    target = component.with_name("skills-target")
                    component.rename(target)
                    component.symlink_to(target, target_is_directory=True)
                elif kind == "personal_parent":
                    parent = Path(temporary) / "personal-parent"
                    parent.mkdir()
                    relocated = parent / personal.name
                    personal.rename(relocated)
                    component = Path(temporary) / "personal-link"
                    component.symlink_to(parent, target_is_directory=True)
                    personal = component / relocated.name
                elif kind == "repo_root":
                    component = Path(temporary) / "repo-link"
                    component.symlink_to(fixture_root, target_is_directory=True)
                    fixture_root = component
                else:
                    component = source / "scripts/validate_skill.py"
                    target = Path(temporary) / "outside-validator.py"
                    component.rename(target)
                    component.symlink_to(target)
                with mock.patch.object(module, "validate_skill_tree") as validator:
                    errors = module.validate_plugin(fixture_root, personal)
                self.assertTrue(
                    any(label in error and str(component) in error for error in errors)
                )
                validator.assert_not_called()

    def test_repo_parent_symlink_is_rejected_before_manifest_or_execution(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            component = Path(temporary) / "repo-parent-link"
            component.symlink_to(Path(temporary), target_is_directory=True)
            linked_repo = component / fixture_root.name
            with mock.patch.object(module, "validate_skill_tree") as validator:
                errors = module.validate_plugin(linked_repo, personal)
            self.assertTrue(
                any("source" in error and str(component) in error for error in errors)
            )
            validator.assert_not_called()

    def test_special_entry_is_reported_with_relative_path(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            source = fixture_root / SOURCE_SKILL.name
            os.mkfifo(source / "named-pipe")
            errors = module.validate_plugin(fixture_root, personal)
            self.assertTrue(
                any("source skill contains unsupported special entry: named-pipe" == error for error in errors)
            )

    def test_read_failure_is_collected_without_traceback(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            root = Path(temporary)
            (root / "unreadable.md").write_text("data\n", encoding="utf-8")
            errors: list[str] = []
            with mock.patch.object(Path, "read_bytes", side_effect=OSError("read denied")):
                try:
                    module.snapshot_tree(root, errors, "test copy")
                except OSError as exc:
                    self.fail(f"snapshot_tree raised instead of reporting: {exc}")
            self.assertTrue(
                any("test copy skill snapshot failed at unreadable.md: read denied" == error for error in errors)
            )

    def test_cli_converts_unexpected_validation_error_to_single_error_line(self) -> None:
        module = self.load_validator_module()
        output = io.StringIO()
        with (
            mock.patch.object(module, "validate_plugin", side_effect=OSError("injected failure")),
            contextlib.redirect_stdout(output),
        ):
            self.assertEqual(module.main([]), 1)
        self.assertEqual(output.getvalue(), "ERROR: validation failed: injected failure\n")

    def test_plugin_mirror_validator_code_is_never_executed(self) -> None:
        module = self.load_validator_module()
        with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
            fixture_root, personal = self.make_fixture(temporary)
            mirror = fixture_root / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
            (mirror / "scripts/validate_skill.py").write_text(
                'raise RuntimeError("MIRROR_EXECUTED")\n',
                encoding="utf-8",
            )
            errors = module.validate_plugin(fixture_root, personal)
            self.assertTrue(any("plugin skill differs from source" in error for error in errors))
            self.assertFalse(any("MIRROR_EXECUTED" in error for error in errors))


class RoutingContractTests(unittest.TestCase):
    def test_skill_description_contains_bilingual_natural_trigger_terms(self) -> None:
        frontmatter = (SOURCE_SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        for phrase in (
            "any native WeChat Mini Program UI task",
            "微信小程序设计规范",
            "界面审查",
            "改版",
            "WXML/WXSS",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, frontmatter)

    def test_skill_covers_contextual_browser_prototypes_and_source_audit(self) -> None:
        text = (SOURCE_SKILL / "SKILL.md").read_text(encoding="utf-8")
        for phrase in (
            "HTML/CSS",
            "browser prototype",
            "actual loaded `SKILL.md` path",
            "wechat-miniprogram-design:wechat-miniprogram-design-spec",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_readme_defines_all_five_fresh_task_route_checks(self) -> None:
        text = PLUGIN_README.read_text(encoding="utf-8")
        for route_id in (
            "ROUTE-ZH",
            "ROUTE-EN",
            "ROUTE-HTML",
            "ROUTE-WXML",
            "ROUTE-AUTO",
        ):
            with self.subTest(route_id=route_id):
                self.assertIn(route_id, text)


class PluginReadmeTests(unittest.TestCase):
    @staticmethod
    def section(text: str, heading: str) -> str:
        return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]

    def test_readme_documents_exact_lifecycle_commands(self) -> None:
        self.assertTrue(PLUGIN_README.is_file(), "missing plugin README")
        text = PLUGIN_README.read_text(encoding="utf-8")
        self.assertNotIn("/" + "Users/", text)
        for command in (
            "python3 scripts/sync_wechat_miniprogram_design_plugin.py",
            "python3 scripts/validate_wechat_miniprogram_design_plugin.py",
            'repo_root="$(pwd -P)"',
            'codex plugin marketplace add "$repo_root"',
            "codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
            "codex plugin list --marketplace wechat-miniprogram-design-marketplace --json",
            "codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
            "codex plugin marketplace remove wechat-miniprogram-design-marketplace",
        ):
            with self.subTest(command=command):
                self.assertIn(command, text)

    def test_readme_separates_installation_from_discovery(self) -> None:
        self.assertTrue(PLUGIN_README.is_file(), "missing plugin README")
        text = PLUGIN_README.read_text(encoding="utf-8")
        for status in ("PASS", "FAIL", "NOT RUN", "BLOCKED"):
            self.assertIn(status, text)
        self.assertIn("安装成功不等于运行时可发现", text)
        self.assertIn("同名个人 Skill 会使路由来源变得不可确定", text)
        self.assertIn("可恢复的历史个人 Skill 备份", text)

    def test_each_lifecycle_section_preflights_the_exact_marketplace_source(self) -> None:
        text = PLUGIN_README.read_text(encoding="utf-8")
        source = 'repo_root="$(pwd -P)"'
        mutation_commands = {
            "安装": (
                "codex plugin marketplace add",
                "codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
            ),
            "更新": (
                "codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
                "codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
            ),
            "卸载": (
                "codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace",
                "codex plugin marketplace remove wechat-miniprogram-design-marketplace",
            ),
        }
        for heading, commands in mutation_commands.items():
            with self.subTest(heading=heading):
                section = self.section(text, heading)
                preflight = section.index('marketplaces_json="$(codex plugin marketplace list --json)"')
                self.assertIn("python3 -c", section)
                self.assertIn("marketplaceSource", section)
                self.assertIn('get("marketplaceSource", {}).get("source") == expected', section)
                self.assertIn(source, section)
                for command in commands:
                    self.assertLess(preflight, section.index(command))
        install = self.section(text, "安装")
        self.assertIn("缺失", install)
        self.assertIn("同路径", install)
        self.assertIn("异路径", install)
        self.assertIn("停止", install)
        for heading in ("更新", "卸载"):
            section = self.section(text, heading)
            self.assertIn("同名且同路径", section)
            self.assertIn("停止", section)

    def test_update_rechecks_the_plugin_list_after_reinstallation(self) -> None:
        text = PLUGIN_README.read_text(encoding="utf-8")
        update = self.section(text, "更新")
        readd = "codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace"
        listing = "codex plugin list --marketplace wechat-miniprogram-design-marketplace --json"
        self.assertIn(listing, update)
        self.assertLess(update.index(readd), update.index(listing))

    def test_public_update_replaces_the_pinned_marketplace_ref(self) -> None:
        text = PUBLIC_README.read_text(encoding="utf-8")
        update = self.section(text, "更新")
        remove_plugin = (
            "codex plugin remove "
            "wechat-miniprogram-design@wechat-miniprogram-design-marketplace"
        )
        remove_marketplace = (
            "codex plugin marketplace remove wechat-miniprogram-design-marketplace"
        )
        add_marketplace = (
            "codex plugin marketplace add "
            "cengjinglaiguo/wechat-miniprogram-design-plugin --ref \"$version\""
        )
        add_plugin = (
            "codex plugin add "
            "wechat-miniprogram-design@wechat-miniprogram-design-marketplace"
        )
        self.assertIn('version="v0.1.4"', update)
        self.assertNotIn("codex plugin marketplace upgrade", update)
        for command in (
            remove_plugin,
            remove_marketplace,
            add_marketplace,
            add_plugin,
        ):
            self.assertIn(command, update)
        self.assertLess(update.index(remove_plugin), update.index(remove_marketplace))
        self.assertLess(update.index(remove_marketplace), update.index(add_marketplace))
        self.assertLess(update.index(add_marketplace), update.index(add_plugin))

    def test_readme_documents_validated_transactional_sync_order(self) -> None:
        text = PLUGIN_README.read_text(encoding="utf-8")
        for statement in (
            "同步脚本先校验仓库源 Skill 与个人路由冲突",
            "只更新 Plugin 镜像这一个固定目标",
            "Plugin 镜像通过严格校验后才报告成功",
        ):
            with self.subTest(statement=statement):
                self.assertIn(statement, text)

    def test_readme_distinguishes_recovery_failure_diagnostics(self) -> None:
        text = PLUGIN_README.read_text(encoding="utf-8")
        for statement in (
            "旧目标已恢复但 staging 清理失败",
            "原目标不存在且新目标无法删除",
            "旧 backup 仍然存在时才报告其确切路径",
        ):
            with self.subTest(statement=statement):
                self.assertIn(statement, text)


if __name__ == "__main__":
    unittest.main()
