#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Sequence


REQUIRED_FILES = (
    "SKILL.md",
    "CHANGELOG.md",
    "references/wechat-baseline.md",
    "references/design-system.md",
    "references/compatibility-matrix.md",
    "references/library-adapters.md",
    "references/audit-checklist.md",
    "references/deliverable-templates.md",
    "references/source-registry.md",
    "examples/audit-and-approval.md",
    "tests/scenarios.md",
    "tests/evaluation-rubric.md",
    "tests/baseline-findings.md",
    "tests/behavior-results.md",
    "tests/task5-fresh-context-evidence.md",
)

DIRECT_LINKS = (
    "references/wechat-baseline.md",
    "references/design-system.md",
    "references/compatibility-matrix.md",
    "references/library-adapters.md",
    "references/audit-checklist.md",
    "references/deliverable-templates.md",
    "references/source-registry.md",
    "examples/audit-and-approval.md",
)

REQUIRED_SKILL_TERMS = (
    "建规模式", "审查模式", "实施模式", "还原模式", "规范化模式",
    "设计规范", "审查报告", "改版清单",
    "平台强制", "官方建议", "项目规范", "组件库默认", "专业建议",
    "PASS", "FAIL", "NOT RUN", "BLOCKED", "AUTO-PROCEED", "ESCALATED",
    "路径", "分支", "工作树", "基线", "目标文件", "范围",
)

AUTONOMY_CONTRACT_TERMS = (
    "## Autonomy and escalation gate",
    "DEFAULT: AUTO-PROCEED",
    "ESCALATE: MATERIAL DECISION REQUIRED",
    "Do not manufacture alternatives",
)

VISUAL_GEOMETRY_CONTRACT_TERMS = {
    "SKILL.md": ("## Claim-to-evidence closure",),
    "references/audit-checklist.md": ("Control internal geometry",),
    "references/design-system.md": (
        "Outcome criteria are separate from implementation choices",
    ),
    "references/deliverable-templates.md": (
        "Affected instances",
        "Checked/total",
        "| Control internal geometry |",
        "| Optical alignment |",
    ),
    "tests/scenarios.md": ("PRESSURE-12",),
    "tests/evaluation-rubric.md": ("M15：", "M16：", "M17：", "F6："),
    "tests/behavior-results.md": (
        "## PRESSURE-12",
        "RED evidence",
        "GREEN evidence",
    ),
}

AUTONOMY_CONTRACT_FILES = {
    "references/deliverable-templates.md": (
        "Decision status: AUTO-PROCEED",
        "Decision status: ESCALATED",
    ),
    "tests/scenarios.md": ("PRESSURE-13", "PRESSURE-14"),
    "tests/evaluation-rubric.md": ("M18：", "M19：", "F7：", "F8："),
    "tests/behavior-results.md": (
        "## PRESSURE-13 / PRESSURE-14",
        "RED evidence",
        "GREEN evidence",
    ),
}

DISCOVERY_KEYWORDS = (
    "wechat mini program", "ui", "design", "design token", "screenshot",
    "audit", "vant", "weui", "tdesign", "wxml", "wxss", "webview", "skyline",
)

SOURCE_URLS = (
    "https://developers.weixin.qq.com/miniprogram/design/",
    "https://developers.weixin.qq.com/miniprogram/dev/framework/ability/darkmode.html",
    "https://developers.weixin.qq.com/miniprogram/dev/framework/view/resizable.html",
    "https://developers.weixin.qq.com/miniprogram/dev/framework/runtime/skyline/introduction.html",
    "https://developers.weixin.qq.com/miniprogram/design/accessibility.html",
    "https://developers.weixin.qq.com/miniprogram/design/elderly.html",
    "https://developers.weixin.qq.com/miniprogram/design/adapt.html",
    "https://developers.weixin.qq.com/miniprogram/dev/framework/user-privacy/PrivacyAuthorize.html",
    "https://developers.weixin.qq.com/miniprogram/dev/framework/performance/",
    "https://github.com/Tencent/tdesign-miniprogram",
    "https://github.com/Tencent/weui-wxss",
    "https://github.com/wechat-miniprogram/weui-miniprogram",
    "https://github.com/youzan/vant-weapp",
)

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REFERENCE_DEFINITION_RE = re.compile(
    r"^[ \t]{0,3}\[([^\]]+)\]:[ \t]*(?:<([^>]+)>|(\S+))",
    re.MULTILINE,
)
URL_RE = re.compile(r"https?://[^\s<>()]+")
PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|PLACEHOLDER|FIXME)\b|<fill", re.IGNORECASE)


def external_urls(text: str) -> set[str]:
    return {match.rstrip(".,;:") for match in URL_RE.findall(text)}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("frontmatter must start on line 1")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("frontmatter closing delimiter is missing")
    raw = text[4:end]
    if end + 5 > 1024:
        raise ValueError("frontmatter exceeds 1024 characters")
    metadata: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip()
    if set(metadata) != {"name", "description"}:
        raise ValueError("frontmatter allows only name and description")
    return metadata, text[end + 5:]


def validate_skill(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"missing required file: {relative}")

    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        return errors
    skill_text = skill_path.read_text(encoding="utf-8")
    if len(skill_text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")

    try:
        metadata, _ = parse_frontmatter(skill_text)
    except ValueError as exc:
        errors.append(f"invalid frontmatter: {exc}")
        metadata = {}

    name = metadata.get("name", "")
    if name != "wechat-miniprogram-design-spec" or not re.fullmatch(r"[A-Za-z0-9-]+", name):
        errors.append("frontmatter name must be wechat-miniprogram-design-spec")
    description = metadata.get("description", "")
    if not description.startswith("Use when"):
        errors.append("frontmatter description must start with Use when")
    description_lower = description.lower()
    for keyword in DISCOVERY_KEYWORDS:
        if keyword not in description_lower:
            errors.append(f"description missing discovery keyword: {keyword}")
    if re.search(r"\b(?:I|we|you|my|our)\b", description, re.IGNORECASE):
        errors.append("frontmatter description must use third-person trigger wording")

    for term in REQUIRED_SKILL_TERMS:
        if term not in skill_text:
            errors.append(f"missing required contract term: {term}")
    for term in AUTONOMY_CONTRACT_TERMS:
        if term not in skill_text:
            errors.append(f"missing autonomy and escalation contract: {term}")
    for relative, terms in VISUAL_GEOMETRY_CONTRACT_TERMS.items():
        path = root / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for term in terms:
            if term not in text:
                errors.append(
                    f"missing visual geometry contract in {relative}: {term}"
                )
    for relative, terms in AUTONOMY_CONTRACT_FILES.items():
        path = root / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for term in terms:
            if term not in text:
                errors.append(f"missing autonomy contract in {relative}: {term}")

    link_targets = {target.split("#", 1)[0] for target in LINK_RE.findall(skill_text)}
    for relative in DIRECT_LINKS:
        if relative not in link_targets:
            errors.append(f"SKILL.md missing direct link: {relative}")
    for target in link_targets:
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        candidate = (root / target).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            errors.append(f"relative link escapes skill root: {target}")
            continue
        if not candidate.exists():
            errors.append(f"broken relative link in SKILL.md: {target}")

    operational_files = [skill_path, root / "CHANGELOG.md"]
    operational_files.extend((root / "references").glob("*.md"))
    operational_files.extend((root / "examples").glob("*.md"))
    for path in operational_files:
        if path.is_file() and PLACEHOLDER_RE.search(path.read_text(encoding="utf-8")):
            errors.append(f"placeholder found in {path.relative_to(root)}")

    registry = root / "references/source-registry.md"
    if registry.is_file():
        registry_text = registry.read_text(encoding="utf-8")
        for url in SOURCE_URLS:
            if url not in registry_text:
                errors.append(f"source registry missing official URL: {url}")
        registered_urls = external_urls(registry_text)
        for path in operational_files:
            if not path.is_file() or path == registry:
                continue
            for url in sorted(external_urls(path.read_text(encoding="utf-8"))):
                if url not in registered_urls:
                    errors.append(
                        "unregistered external URL in "
                        f"{path.relative_to(root)}: {url}"
                    )

    references_root = (root / "references").resolve()
    for path in (root / "references").glob("*.md"):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        inline_targets = LINK_RE.findall(text)
        reference_targets = [
            angle_target or bare_target
            for _, angle_target, bare_target in REFERENCE_DEFINITION_RE.findall(text)
        ]
        for target in [*inline_targets, *reference_targets]:
            bare_target = target.split("#", 1)[0]
            if not bare_target or bare_target.startswith(
                ("http://", "https://", "mailto:")
            ):
                continue
            candidate = (path.parent / bare_target).resolve()
            try:
                candidate.relative_to(references_root)
            except ValueError:
                continue
            if candidate.suffix.lower() == ".md":
                errors.append(
                    "reference file links to another reference: "
                    f"{path.relative_to(root)} -> {target}"
                )
    return errors


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("ERROR: usage: validate_skill.py [skill-root]")
        return 1
    root = Path(args[0]) if args else Path(__file__).resolve().parents[1]
    errors = validate_skill(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("SKILL_VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
