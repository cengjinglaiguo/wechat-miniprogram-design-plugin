#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import uuid
from pathlib import Path
from typing import Callable


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_SKILL = REPO_ROOT / "wechat-miniprogram-design-spec"
PLUGIN_SKILL = REPO_ROOT / "plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec"
PERSONAL_SKILL = Path.home() / ".codex/skills/wechat-miniprogram-design-spec"
PLUGIN_VALIDATOR_SCRIPT = Path(__file__).with_name(
    "validate_wechat_miniprogram_design_plugin.py"
)
EXCLUDED_NAMES = {".DS_Store", ".pytest_cache", "__pycache__"}


class _Replacement:
    def __init__(self, target: Path) -> None:
        nonce = uuid.uuid4().hex
        self.target = target
        self.staging = target.parent / f".{target.name}.sync-{nonce}"
        self.backup = target.parent / f".{target.name}.backup-{nonce}"
        self.had_target = target.exists()
        self.backup_created = False
        self.installed = False


def ignored_names(_directory: str, names: list[str]) -> set[str]:
    return {
        name
        for name in names
        if name in EXCLUDED_NAMES or name.endswith((".pyc", ".pyo"))
    }


def _configured_targets() -> tuple[Path, ...]:
    return (PLUGIN_SKILL,)


def _reject_personal_duplicate() -> None:
    duplicate = PERSONAL_SKILL.absolute()
    _reject_symlink_components(duplicate)
    if duplicate.exists():
        raise ValueError(
            f"personal Skill duplicate shadows Plugin routing: {duplicate}"
        )


def _reject_symlink_components(target: Path) -> None:
    for component in reversed((target, *target.parents)):
        if component.is_symlink():
            raise ValueError(f"refusing symlink sync target: {component}")


def _validate_fixed_target(target: Path) -> Path:
    requested_target = target.absolute()
    allowed_targets = tuple(candidate.absolute() for candidate in _configured_targets())
    if requested_target not in allowed_targets:
        raise ValueError(
            "refusing unexpected sync target: "
            f"{requested_target}; allowed targets are fixed"
        )
    _reject_symlink_components(requested_target)
    resolved_target = requested_target.resolve(strict=False)
    resolved_allowed_targets = {
        candidate.resolve(strict=False) for candidate in allowed_targets
    }
    if resolved_target not in resolved_allowed_targets:
        raise ValueError(
            "refusing unexpected sync target: "
            f"{resolved_target}; allowed targets are fixed"
        )
    return requested_target


def _preflight_replacement(source: Path, target: Path) -> tuple[Path, Path]:
    source = source.resolve()
    requested_target = target.absolute()
    _reject_symlink_components(requested_target)
    target = requested_target.resolve(strict=False)
    if not source.is_dir():
        raise ValueError(f"source skill directory does not exist: {source}")
    if target == source or target in source.parents or source in target.parents:
        raise ValueError("source and target must be independent directories")
    if target.exists() and not target.is_dir():
        raise ValueError(f"sync target exists but is not a directory: {target}")
    return source, target


def _prepare_replacements(source: Path, targets: tuple[Path, ...]) -> list[_Replacement]:
    prepared_targets: list[Path] = []
    resolved_source: Path | None = None
    for candidate in targets:
        source_path, target = _preflight_replacement(source, candidate)
        resolved_source = source_path
        prepared_targets.append(target)
    if len(set(prepared_targets)) != len(prepared_targets):
        raise ValueError("sync targets must be distinct")
    if resolved_source is None:
        return []

    states: list[_Replacement] = []
    try:
        for target in prepared_targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            state = _Replacement(target)
            states.append(state)
            shutil.copytree(resolved_source, state.staging, ignore=ignored_names)
    except Exception:
        for state in states:
            if state.staging.exists():
                shutil.rmtree(state.staging)
        raise
    return states


def _rollback_replacements(
    states: list[_Replacement],
) -> tuple[list[str], list[str]]:
    target_errors: list[str] = []
    for state in reversed(states):
        try:
            if state.installed and state.target.exists():
                shutil.rmtree(state.target)
            if state.backup_created and state.backup.exists():
                if state.target.exists():
                    raise OSError(
                        f"cannot restore backup while target exists: {state.target}"
                    )
                state.backup.rename(state.target)
            elif not state.had_target and state.target.exists():
                shutil.rmtree(state.target)
        except Exception as exc:
            target_errors.append(f"{state.target}: {exc}")
    staging_errors: list[str] = []
    for state in states:
        if state.staging.exists():
            try:
                shutil.rmtree(state.staging)
            except Exception as exc:
                staging_errors.append(f"{state.staging}: {exc}")
    return target_errors, staging_errors


def _rollback_failure_message(
    states: list[_Replacement],
    target_errors: list[str],
    staging_errors: list[str],
) -> str:
    details = ["sync failed"]
    retained_backups = [str(state.backup) for state in states if state.backup.exists()]
    if retained_backups:
        details.append(
            f"previous target backup retained at {', '.join(retained_backups)}"
        )
    unremoved_new_targets = [
        str(state.target)
        for state in states
        if not state.had_target and state.target.exists()
    ]
    if unremoved_new_targets:
        details.append(
            "original target did not exist; no previous backup existed; "
            "new target could not be removed: "
            f"{', '.join(unremoved_new_targets)}"
        )
    if not target_errors:
        details.append("previous targets restored")
    else:
        details.append(f"target rollback failed: {'; '.join(target_errors)}")
    if staging_errors:
        details.append(f"staging cleanup failed: {'; '.join(staging_errors)}")
    return "; ".join(details)


def _replace_trees(
    source: Path,
    targets: tuple[Path, ...],
    validate_after: Callable[[], None] | None = None,
) -> None:
    states = _prepare_replacements(source, targets)
    try:
        for state in states:
            if state.had_target:
                state.target.rename(state.backup)
                state.backup_created = True
        for state in states:
            state.staging.rename(state.target)
            state.installed = True
        if validate_after is not None:
            validate_after()
    except Exception as sync_error:
        target_errors, staging_errors = _rollback_replacements(states)
        if target_errors or staging_errors:
            raise RuntimeError(
                _rollback_failure_message(states, target_errors, staging_errors)
            ) from sync_error
        raise

    cleanup_errors: list[str] = []
    for state in states:
        if state.backup.exists():
            try:
                shutil.rmtree(state.backup)
            except Exception as exc:
                cleanup_errors.append(f"{state.backup}: {exc}")
    if cleanup_errors:
        retained_backups = [
            str(state.backup) for state in states if state.backup.exists()
        ]
        raise RuntimeError(
            "sync completed and validated; previous target backup retained at "
            f"{', '.join(retained_backups)}; backup cleanup failed: "
            f"{'; '.join(cleanup_errors)}"
        )


def _replace_tree(source: Path, target: Path) -> None:
    _replace_trees(source, (target,))


def _validate_source_skill() -> None:
    source = SOURCE_SKILL.absolute()
    _reject_symlink_components(source)
    validator = source / "scripts/validate_skill.py"
    _reject_symlink_components(validator)
    if not source.is_dir():
        raise ValueError(f"source skill directory does not exist: {source}")
    if not validator.is_file():
        raise ValueError(f"source Skill validator is missing: {validator}")
    result = subprocess.run(
        [sys.executable, str(validator), str(source)],
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0 or result.stdout.strip() != "SKILL_VALID":
        detail = (result.stdout + result.stderr).strip()
        raise ValueError(f"source Skill validation failed: {detail}")


def _validate_synced_copies() -> None:
    if not PLUGIN_VALIDATOR_SCRIPT.is_file():
        raise ValueError(f"Plugin validator is missing: {PLUGIN_VALIDATOR_SCRIPT}")
    spec = importlib.util.spec_from_file_location(
        "validate_synced_miniprogram_plugin",
        PLUGIN_VALIDATOR_SCRIPT,
    )
    if spec is None or spec.loader is None:
        raise ValueError(f"cannot load Plugin validator: {PLUGIN_VALIDATOR_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    errors = module.validate_plugin(REPO_ROOT, PERSONAL_SKILL)
    if errors:
        raise ValueError(f"post-sync validation failed: {'; '.join(errors)}")


def sync_all() -> None:
    _validate_source_skill()
    _reject_personal_duplicate()
    targets = tuple(_validate_fixed_target(target) for target in _configured_targets())
    _replace_trees(SOURCE_SKILL, targets, _validate_synced_copies)
    print(f"SYNCED plugin={PLUGIN_SKILL}")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print("ERROR: sync_wechat_miniprogram_design_plugin.py accepts no arguments")
        return 1
    try:
        sync_all()
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
