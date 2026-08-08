#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PERSONAL_SKILL = Path.home() / ".codex/skills/wechat-miniprogram-design-spec"
EXCLUDED_NAMES = {".DS_Store", ".pytest_cache", "__pycache__"}
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-(?P<prerelease>[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)

EXPECTED_MARKETPLACE = {
    "name": "wechat-miniprogram-design-marketplace",
    "interface": {"displayName": "微信小程序设计规范"},
    "plugins": [{
        "name": "wechat-miniprogram-design",
        "source": {"source": "local", "path": "./plugins/wechat-miniprogram-design"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "category": "Creativity",
    }],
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


def read_json(path: Path, label: str, errors: list[str]) -> object | None:
    try:
        if not path.is_file():
            errors.append(f"missing {label}: {path}")
            return None
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"invalid {label}: {exc}")
        return None


def is_strict_semver(value: str) -> bool:
    match = SEMVER_RE.fullmatch(value)
    if match is None:
        return False
    prerelease = match.group("prerelease")
    return prerelease is None or all(
        not (identifier.isdigit() and len(identifier) > 1 and identifier.startswith("0"))
        for identifier in prerelease.split(".")
    )


def snapshot_tree(
    root: Path,
    errors: list[str] | None = None,
    label: str = "Skill",
) -> dict[str, str]:
    errors = [] if errors is None else errors
    try:
        if root.is_symlink():
            errors.append(f"{label} skill symlink root: {root}")
            return {}
        root = root.resolve(strict=False)
        if not root.is_dir():
            return {}
    except OSError as exc:
        errors.append(f"{label} skill snapshot failed at .: {exc}")
        return {}
    snapshot: dict[str, str] = {}

    def walk(directory: Path) -> None:
        try:
            entries = sorted(os.scandir(directory), key=lambda entry: entry.name)
        except OSError as exc:
            relative = directory.relative_to(root).as_posix()
            errors.append(f"{label} skill snapshot failed at {relative}: {exc}")
            return
        for entry in entries:
            path = Path(entry.path)
            relative = path.relative_to(root).as_posix()
            if any(part in EXCLUDED_NAMES for part in relative.split("/")):
                continue
            try:
                if entry.is_symlink():
                    snapshot[relative] = f"symlink:{os.readlink(path)}"
                elif entry.is_dir(follow_symlinks=False):
                    snapshot[relative] = "directory"
                    walk(path)
                elif entry.is_file(follow_symlinks=False):
                    if not path.name.endswith((".pyc", ".pyo")):
                        digest = hashlib.sha256(path.read_bytes()).hexdigest()
                        snapshot[relative] = f"file:{digest}"
                else:
                    errors.append(
                        f"{label} skill contains unsupported special entry: {relative}"
                    )
            except OSError as exc:
                errors.append(f"{label} skill snapshot failed at {relative}: {exc}")

    walk(root)
    return snapshot


def first_tree_difference(
    source_snapshot: dict[str, str],
    copy_snapshot: dict[str, str],
) -> str | None:
    for path in sorted(source_snapshot):
        if path not in copy_snapshot:
            return f"missing {path}"
        if copy_snapshot[path] != source_snapshot[path]:
            return f"changed {path}"
    for path in sorted(copy_snapshot):
        if path not in source_snapshot:
            return f"extra {path}"
    return None


def inspect_symlink_components(
    start: Path,
    end: Path,
    label: str,
    errors: list[str],
) -> bool:
    try:
        relative_parts = end.relative_to(start).parts
    except ValueError:
        errors.append(f"{label} skill path is outside inspection root: {end}")
        return True
    current = start
    failed = False
    for part in ("", *relative_parts):
        if part:
            current /= part
        try:
            if current.is_symlink():
                location = "symlink root" if current == end else "symlink component"
                errors.append(f"{label} skill {location}: {current}")
                failed = True
                break
            if not current.exists():
                break
        except OSError as exc:
            errors.append(f"{label} skill component inspection failed: {current}: {exc}")
            failed = True
            break
    return failed


def inspect_absolute_symlink_components(
    path: Path,
    label: str,
    errors: list[str],
) -> bool:
    anchor = Path(path.anchor)
    return inspect_symlink_components(anchor, path, label, errors)


def validate_skill_tree(
    source_validator: Path,
    root: Path,
    label: str,
    errors: list[str],
) -> None:
    try:
        if source_validator.is_symlink() or not source_validator.is_file():
            errors.append(f"source Skill validator is missing: {source_validator}")
            return
        result = subprocess.run(
            [sys.executable, str(source_validator), str(root)],
            text=True,
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        errors.append(f"{label} Skill validation failed: {exc}")
        return
    if result.returncode != 0 or result.stdout.strip() != "SKILL_VALID":
        detail = (result.stdout + result.stderr).strip()
        errors.append(f"{label} Skill validation failed: {detail}")


def validate_plugin(repo_root: Path, personal_skill: Path) -> list[str]:
    errors: list[str] = []
    try:
        repo_root = Path(os.path.abspath(repo_root))
        personal_skill = Path(os.path.abspath(personal_skill))
    except OSError as exc:
        return [f"path resolution failed: {exc}"]
    marketplace_path = repo_root / ".agents/plugins/marketplace.json"
    plugin_root = repo_root / "plugins/wechat-miniprogram-design"
    manifest_path = plugin_root / ".codex-plugin/plugin.json"
    source_skill = repo_root / "wechat-miniprogram-design-spec"
    plugin_skill = plugin_root / "skills/wechat-miniprogram-design-spec"
    source_validator = source_skill / "scripts/validate_skill.py"

    component_inspection_failed = any((
        inspect_absolute_symlink_components(source_skill, "source", errors),
        inspect_absolute_symlink_components(plugin_skill, "plugin mirror", errors),
        inspect_absolute_symlink_components(personal_skill, "personal copy", errors),
        inspect_symlink_components(source_skill, source_validator, "source validator", errors),
    ))
    if component_inspection_failed:
        return errors

    marketplace = read_json(marketplace_path, "marketplace manifest", errors)
    if marketplace is not None and marketplace != EXPECTED_MARKETPLACE:
        errors.append("marketplace manifest differs from the approved contract")

    manifest = read_json(manifest_path, "plugin manifest", errors)
    if manifest is not None:
        if manifest != EXPECTED_PLUGIN_MANIFEST:
            errors.append("plugin manifest differs from the approved contract")
        if not isinstance(manifest, dict):
            errors.append("plugin manifest root must be an object")
        else:
            version = manifest.get("version")
            if not isinstance(version, str) or not is_strict_semver(version):
                errors.append("plugin version must be a strict semantic version")
            for capability in ("apps", "mcpServers", "hooks"):
                if capability in manifest:
                    errors.append(f"undeclared runtime capability: {capability}")
            if manifest.get("skills") != "./skills/":
                errors.append("plugin skills path must be ./skills/")

    source_snapshot = snapshot_tree(source_skill, errors, "source")
    plugin_snapshot = snapshot_tree(plugin_skill, errors, "plugin")
    if not source_snapshot:
        errors.append(f"source skill is missing or empty: {source_skill}")
    plugin_difference = first_tree_difference(source_snapshot, plugin_snapshot)
    if plugin_difference is not None:
        errors.append(f"plugin skill differs from source: {plugin_difference}")
    if personal_skill.exists():
        errors.append(
            f"personal Skill duplicate shadows Plugin routing: {personal_skill}"
        )

    for root, label in (
        (source_skill, "source"),
        (plugin_skill, "plugin mirror"),
    ):
        if root.is_dir():
            validate_skill_tree(source_validator, root, label, errors)
    return errors


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print("ERROR: validate_wechat_miniprogram_design_plugin.py accepts no arguments")
        return 1
    try:
        errors = validate_plugin(REPO_ROOT, PERSONAL_SKILL)
    except Exception as exc:
        print(f"ERROR: validation failed: {exc}")
        return 1
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PLUGIN_VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
