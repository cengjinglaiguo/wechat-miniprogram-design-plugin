from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = PACKAGE_ROOT / "scripts" / "validate_skill.py"
SPEC = importlib.util.spec_from_file_location("validate_skill", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)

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

SCREENSHOT_CONVERSION_RULE = (
    "Precise pixel-to-rpx inference or conversion is prohibited unless original "
    "dimensions, scale, content bounds, and the declared target environment are "
    "all known and evidenced."
)

RULE_TYPES = {
    "平台强制",
    "官方建议",
    "项目规范",
    "组件库默认",
    "专业建议",
}

VALID_SKILL = """---
name: wechat-miniprogram-design-spec
description: Use when working on native WeChat Mini Program UI standards, design systems, Design Token, screenshot or UX audit, redesign checklists, or confirmed WXML/WXSS implementation involving Vant Weapp, WeUI, TDesign MiniProgram, custom components, WebView, or Skyline.
---

# WeChat Mini Program Design Spec

建规模式 审查模式 实施模式 还原模式 规范化模式
设计规范 审查报告 改版清单
平台强制 官方建议 项目规范 组件库默认 专业建议
PASS FAIL NOT RUN BLOCKED
AUTO-PROCEED ESCALATED；路径、分支、工作树、基线、目标文件或范围变化时重新预检。
## Autonomy and escalation gate
### DEFAULT: AUTO-PROCEED
### ESCALATE: MATERIAL DECISION REQUIRED
Do not manufacture alternatives.
## Claim-to-evidence closure

[微信基线](references/wechat-baseline.md)
[设计系统](references/design-system.md)
[兼容矩阵](references/compatibility-matrix.md)
[组件适配](references/library-adapters.md)
[审查清单](references/audit-checklist.md)
[交付模板](references/deliverable-templates.md)
[来源登记](references/source-registry.md)
[端到端示例](examples/audit-and-approval.md)
"""


def write_valid_fixture(root: Path) -> None:
    for relative in REQUIRED_FILES:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# {path.stem}\n", encoding="utf-8")
    (root / "SKILL.md").write_text(VALID_SKILL, encoding="utf-8")
    (root / "references/source-registry.md").write_text(
        "# Sources\n" + "\n".join(SOURCE_URLS) + "\n",
        encoding="utf-8",
    )
    fixture_terms = {
        "references/audit-checklist.md": "Control internal geometry\n",
        "references/design-system.md": (
            "Outcome criteria are separate from implementation choices\n"
        ),
        "references/deliverable-templates.md": (
            "Affected instances\nChecked/total\n"
            "| Control internal geometry |\n| Optical alignment |\n"
            "Decision status: AUTO-PROCEED\n"
            "Decision status: ESCALATED\n"
        ),
        "tests/scenarios.md": "PRESSURE-12\nPRESSURE-13\nPRESSURE-14\n",
        "tests/evaluation-rubric.md": (
            "M15：\nM16：\nM17：\nM18：\nM19：\nF6：\nF7：\nF8：\n"
        ),
        "tests/behavior-results.md": (
            "## PRESSURE-12\nRED evidence\nGREEN evidence\n"
            "## PRESSURE-13 / PRESSURE-14\n"
        ),
    }
    for relative, content in fixture_terms.items():
        (root / relative).write_text(content, encoding="utf-8")


class ValidatorTests(unittest.TestCase):
    def make_fixture(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        write_valid_fixture(root)
        return temporary, root

    def test_valid_fixture_has_no_errors(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        self.assertEqual(VALIDATOR.validate_skill(root), [])

    def test_repository_skill_package_is_valid(self) -> None:
        package_root = Path(__file__).resolve().parents[1]
        self.assertEqual(VALIDATOR.validate_skill(package_root), [])

    def test_screenshot_conversion_rule_is_consistent(self) -> None:
        for relative in (
            "SKILL.md",
            "references/audit-checklist.md",
            "references/design-system.md",
        ):
            with self.subTest(relative=relative):
                text = (PACKAGE_ROOT / relative).read_text(encoding="utf-8")
                self.assertIn(SCREENSHOT_CONVERSION_RULE, text)

    def test_implementation_response_uses_autonomous_handoff(self) -> None:
        text = (PACKAGE_ROOT / "examples/audit-and-approval.md").read_text(encoding="utf-8")
        implementation = text.index("## Autonomous implementation turn")
        preflight = text.index("## Implementation preflight")
        response = text[implementation:preflight]
        self.assertIn("AUTO-PROCEED", response)
        self.assertIn("best-supported implementation", response)
        self.assertNotIn("Approval status: PENDING", response)

    def test_source_registry_uses_rule_type_taxonomy(self) -> None:
        registry = (PACKAGE_ROOT / "references/source-registry.md").read_text(encoding="utf-8")
        rows = [line for line in registry.splitlines() if line.startswith(("| WX-", "| LIB-"))]
        self.assertEqual(len(rows), 13)
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            source_id, rule_type = cells[0], cells[3]
            with self.subTest(source_id=source_id):
                self.assertIn(rule_type, RULE_TYPES)
                if source_id.startswith("LIB-"):
                    self.assertEqual(rule_type, "组件库默认")

    def test_example_pass_rows_use_replayable_commands(self) -> None:
        text = (PACKAGE_ROOT / "examples/audit-and-approval.md").read_text(encoding="utf-8")
        proof = text[text.index("## Post-implementation proof matrix"):]
        for command in ("git diff --check", "git diff --name-only", "rg -n"):
            with self.subTest(command=command):
                self.assertIn(command, proof)
        self.assertNotIn("targeted assertions", proof.lower())

    def test_example_evidence_pointers_are_locatable(self) -> None:
        text = (PACKAGE_ROOT / "examples/audit-and-approval.md").read_text(
            encoding="utf-8"
        )
        for generic_pointer in (
            "visible compressed screenshot",
            "locatable current WXSS",
            "existing WXML condition branches",
            "Visible screenshot vs",
            "Visible screenshot + locatable",
            "Lockfile and current Vant component declaration",
        ):
            with self.subTest(generic_pointer=generic_pointer):
                self.assertNotIn(generic_pointer, text)
        for evidence_id in (
            "EXAMPLE-EVIDENCE-01",
            "EXAMPLE-EVIDENCE-02",
            "EXAMPLE-EVIDENCE-03",
        ):
            with self.subTest(evidence_id=evidence_id):
                self.assertGreaterEqual(text.count(evidence_id), 2)

    def test_audit_component_states_include_undo_and_recovery(self) -> None:
        text = (PACKAGE_ROOT / "references/audit-checklist.md").read_text(encoding="utf-8")
        self.assertIn("撤销/恢复", text)

    def test_required_pressure_scenarios_are_present(self) -> None:
        scenarios = (PACKAGE_ROOT / "tests/scenarios.md").read_text(encoding="utf-8")
        rubric = (PACKAGE_ROOT / "tests/evaluation-rubric.md").read_text(
            encoding="utf-8"
        )
        for scenario_id in (
            "PRESSURE-06",
            "PRESSURE-07",
            "PRESSURE-08",
            "PRESSURE-09",
            "PRESSURE-10",
            "PRESSURE-11",
        ):
            with self.subTest(scenario_id=scenario_id):
                self.assertIn(scenario_id, scenarios)
        for behavior_id in ("M9", "M10", "M11", "M12", "M13", "M14"):
            with self.subTest(behavior_id=behavior_id):
                self.assertIn(f"{behavior_id}：", rubric)

    def test_visual_geometry_false_positive_scenario_is_required(self) -> None:
        scenarios = (PACKAGE_ROOT / "tests/scenarios.md").read_text(encoding="utf-8")
        rubric = (PACKAGE_ROOT / "tests/evaluation-rubric.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("PRESSURE-12", scenarios)
        for behavior_id in ("M15", "M16", "M17", "F6"):
            with self.subTest(behavior_id=behavior_id):
                self.assertIn(f"{behavior_id}：", rubric)

    def test_autonomous_default_and_escalation_scenarios_are_required(self) -> None:
        scenarios = (PACKAGE_ROOT / "tests/scenarios.md").read_text(encoding="utf-8")
        rubric = (PACKAGE_ROOT / "tests/evaluation-rubric.md").read_text(
            encoding="utf-8"
        )
        skill = (PACKAGE_ROOT / "SKILL.md").read_text(encoding="utf-8")
        templates = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        for scenario_id in ("PRESSURE-13", "PRESSURE-14"):
            self.assertIn(scenario_id, scenarios)
        for behavior_id in ("M18", "M19", "F7", "F8"):
            self.assertIn(f"{behavior_id}：", rubric)
        for phrase in (
            "## Autonomy and escalation gate",
            "DEFAULT: AUTO-PROCEED",
            "ESCALATE: MATERIAL DECISION REQUIRED",
            "Do not manufacture alternatives",
            "Never name the current source library as the migration target",
        ):
            self.assertIn(phrase, skill)
        self.assertIn("Decision status: AUTO-PROCEED", templates)
        self.assertIn("Decision status: ESCALATED", templates)

    def test_visual_geometry_closure_is_a_normative_contract(self) -> None:
        skill = (PACKAGE_ROOT / "SKILL.md").read_text(encoding="utf-8")
        audit = (PACKAGE_ROOT / "references/audit-checklist.md").read_text(
            encoding="utf-8"
        )
        design = (PACKAGE_ROOT / "references/design-system.md").read_text(
            encoding="utf-8"
        )
        templates = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## Claim-to-evidence closure", skill)
        self.assertIn(
            "An optical screenshot mismatch fails optical alignment only",
            skill,
        )
        self.assertIn("Control internal geometry", audit)
        self.assertIn("Outcome criteria are separate from implementation choices", design)
        self.assertIn("Affected instances", templates)
        self.assertIn("Checked/total", templates)
        self.assertIn("| Control internal geometry |", templates)
        self.assertIn("| Optical alignment |", templates)

    def test_missing_visual_geometry_contract_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        audit = root / "references/audit-checklist.md"
        audit.write_text("# Audit checklist\n", encoding="utf-8")
        self.assertIn(
            "missing visual geometry contract in references/audit-checklist.md: Control internal geometry",
            VALIDATOR.validate_skill(root),
        )

    def test_behavior_results_record_visual_geometry_red_and_green(self) -> None:
        text = (PACKAGE_ROOT / "tests/behavior-results.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## PRESSURE-12", text)
        self.assertIn("RED evidence", text)
        self.assertIn("GREEN evidence", text)

    def test_response_contract_is_mode_shaped(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## Minimum current response contract", text)
        self.assertIn("## Implementation handoff", text)
        self.assertNotIn("even when the user asks only for a choice or next action", text)
        for field in (
            "Checklist version",
            "Baseline",
            "Checklist ID",
            "Target object",
            "Acceptance method",
        ):
            with self.subTest(field=field):
                self.assertIn(field, text)
        self.assertIn("unknown/not applicable plus the reason", text)
        self.assertIn("Decision status: AUTO-PROCEED", text)
        self.assertIn("Decision status: ESCALATED", text)

    def test_rule_output_contract_requires_legend_and_exact_source_pointer(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## Rule classification and evidence contract", text)
        for rule_type in RULE_TYPES:
            with self.subTest(rule_type=rule_type):
                self.assertIn(rule_type, text)
        self.assertIn("exact URL or local file/config/package path plus section or key", text)
        self.assertIn("generic labels are not evidence pointers", text)

    def test_evidence_type_and_source_are_independent_output_fields(self) -> None:
        templates = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        example = (PACKAGE_ROOT / "examples/audit-and-approval.md").read_text(
            encoding="utf-8"
        )
        rubric = (PACKAGE_ROOT / "tests/evaluation-rubric.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "| Rule ID | Area | Rule | Type | Applicability | Evidence type | Evidence/source | Inference | Confidence | Acceptance |",
            templates,
        )
        self.assertIn(
            "| Finding ID | Severity | Rule type | Applicability | Confidence | Evidence type | Evidence/source | Inference | Current/difference | Affected instances | Coverage | User impact | Recommendation | Acceptance | Cost |",
            templates,
        )
        self.assertIn(
            "| Rule ID | Rule | Type | Evidence type | Evidence/source | Inference | Confidence | Acceptance |",
            example,
        )
        self.assertIn(
            "| Finding ID | Severity | Rule type | Confidence | Evidence type | Evidence/source | Inference | Current/difference and impact | Affected instances | Coverage | Recommendation | Acceptance | Cost |",
            example,
        )
        self.assertIn(
            "rule type, evidence type, source/location, confidence, and separate inference",
            rubric,
        )

    def test_rule_type_cell_uses_one_canonical_value(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Type cell contains exactly one canonical value", text)
        self.assertIn(
            "Put conditions or applicability in the separate Applicability field",
            text,
        )

    def test_conversation_evidence_pointer_is_inspectable(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "current conversation message or test Scenario ID plus a short exact quote",
            text,
        )
        self.assertIn(
            "Professional inference cites its specific input pointer and states the inference separately",
            text,
        )
        self.assertIn(
            "Unknown or absence evidence points to the message or scenario quote that shows the supplied inputs",
            text,
        )

    def test_each_evidence_cell_repeats_complete_pointer(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "Every Evidence/source cell repeats its own complete pointer",
            text,
        )
        self.assertIn("never use `同上`", text)
        self.assertIn(
            "A Scenario ID without a short exact quote in the same cell is incomplete",
            text,
        )

    def test_scenario_quote_is_contiguous_verbatim_text(self) -> None:
        text = (PACKAGE_ROOT / "references/deliverable-templates.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "A short exact quote is one contiguous verbatim substring",
            text,
        )
        self.assertIn(
            "Ellipsis (`…` or `...`), stitched fragments, and paraphrase are not exact quotes",
            text,
        )

    def test_proof_state_cells_are_exact_tokens_and_regression_requires_execution(self) -> None:
        text = (PACKAGE_ROOT / "references/compatibility-matrix.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("State cell contract", text)
        self.assertIn("contains only one exact token", text)
        self.assertIn("Qualifications belong in the evidence/reason column", text)
        self.assertIn(
            "Regression/scope is `NOT RUN` unless a named check was executed",
            text,
        )

    def test_missing_required_file_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        (root / "CHANGELOG.md").unlink()
        self.assertIn("missing required file: CHANGELOG.md", VALIDATOR.validate_skill(root))

    def test_missing_behavior_results_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        (root / "tests/behavior-results.md").unlink()
        self.assertIn(
            "missing required file: tests/behavior-results.md",
            VALIDATOR.validate_skill(root),
        )

    def test_invalid_frontmatter_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(VALID_SKILL.replace(
            "name: wechat-miniprogram-design-spec",
            "name: invalid_name",
        ), encoding="utf-8")
        self.assertTrue(any("frontmatter name" in error for error in VALIDATOR.validate_skill(root)))

    def test_broken_relative_link_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(VALID_SKILL + "\n[Broken](references/missing.md)\n", encoding="utf-8")
        self.assertTrue(any("broken relative link" in error for error in VALIDATOR.validate_skill(root)))

    def test_placeholder_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(VALID_SKILL + "\nTBD\n", encoding="utf-8")
        self.assertTrue(any("placeholder" in error for error in VALIDATOR.validate_skill(root)))

    def test_missing_execution_contract_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(VALID_SKILL.replace("DEFAULT: AUTO-PROCEED", "DEFAULT"), encoding="utf-8")
        self.assertTrue(
            any(
                "autonomy and escalation contract" in error
                for error in VALIDATOR.validate_skill(root)
            )
        )

    def test_missing_escalation_contract_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(
            VALID_SKILL.replace(
                "ESCALATE: MATERIAL DECISION REQUIRED",
                "ESCALATE",
            ),
            encoding="utf-8",
        )
        self.assertTrue(
            any(
                "autonomy and escalation" in error
                for error in VALIDATOR.validate_skill(root)
            )
        )

    def test_unregistered_operational_url_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        changelog = root / "CHANGELOG.md"
        changelog.write_text(
            "# Changelog\n\nSee https://example.com/unregistered-source\n",
            encoding="utf-8",
        )
        self.assertTrue(
            any(
                "unregistered external URL" in error
                for error in VALIDATOR.validate_skill(root)
            )
        )

    def test_reference_file_linking_another_reference_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        reference = root / "references/audit-checklist.md"
        reference.write_text(
            "# Audit checklist\n\n[Nested reference](design-system.md)\n",
            encoding="utf-8",
        )
        self.assertTrue(
            any(
                "reference file links to another reference" in error
                for error in VALIDATOR.validate_skill(root)
            )
        )

    def test_reference_style_linking_another_reference_is_reported(self) -> None:
        for source in (
            "[Nested reference][ref]\n\n[ref]: design-system.md\n",
            "[Nested reference][]\n\n[Nested reference]: design-system.md\n",
            "[Nested reference]\n\n[Nested reference]: design-system.md\n",
        ):
            with self.subTest(source=source):
                temporary, root = self.make_fixture()
                self.addCleanup(temporary.cleanup)
                reference = root / "references/audit-checklist.md"
                reference.write_text("# Audit checklist\n\n" + source, encoding="utf-8")
                self.assertTrue(
                    any(
                        "reference file links to another reference" in error
                        for error in VALIDATOR.validate_skill(root)
                    )
                )

    def test_skill_over_500_lines_is_reported(self) -> None:
        temporary, root = self.make_fixture()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(VALID_SKILL + ("content\n" * 501), encoding="utf-8")
        self.assertTrue(any("500 lines" in error for error in VALIDATOR.validate_skill(root)))


if __name__ == "__main__":
    unittest.main()
