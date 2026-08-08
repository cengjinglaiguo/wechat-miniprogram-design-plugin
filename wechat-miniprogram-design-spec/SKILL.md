---
name: wechat-miniprogram-design-spec
description: Use when handling any native WeChat Mini Program UI task (微信小程序设计规范、界面审查、改版), including Design Token, screenshots, UX audits, contextual HTML/CSS browser prototypes intended for WeChat Mini Programs, redesign checklists, or WXML/WXSS implementation involving Vant Weapp, WeUI, TDesign MiniProgram, custom components, WebView, or Skyline.
---

# WeChat Mini Program Design Spec

## Overview

Use evidence to turn native WeChat Mini Program design work into versioned rules, auditable findings, best-supported changes, and layered proof.

On the first progress update after loading, state the complete Skill identity `wechat-miniprogram-design:wechat-miniprogram-design-spec` and the actual loaded `SKILL.md` path. Treat a Plugin cache path as Plugin-source evidence; never infer Plugin use from an unprefixed identity or a standalone personal path.

**Default action rule:** when the user asks to modify, fix, optimize, build, or implement and the goal, scope, and success criteria are sufficiently clear from the request plus project evidence, choose the best-supported, lowest-risk solution and implement it in the same turn. Do not request ceremonial confirmation and do not invent alternatives. Escalate only when a material unresolved decision cannot be determined responsibly.

## When to use

- Native WeChat Mini Program UI standards or a design system.
- Screenshot/design audit, UX audit, parity work, or redesign planning.
- An HTML/CSS or localhost browser prototype explicitly intended for later native WeChat Mini Program implementation; keep browser-prototype and native-runtime proof separate.
- Requested WXML, WXSS, page JSON, JavaScript/TypeScript, component, navigation, or TabBar changes.
- Vant Weapp, WeUI WXSS, WeUI MiniProgram, TDesign MiniProgram, custom components, WebView, or Skyline compatibility work.

Do not route an unrelated generic website or screenshot here without explicit WeChat Mini Program project context. Do not use it to modify Alipay, Douyin, Baidu, Taro, or uni-app code. You may give clearly labeled WeChat-side platform advice, but do not implement in those codebases. Do not use component-library defaults as a complete product specification.

## Route the task

| Primary mode | Observable input | Required action |
| --- | --- | --- |
| 建规模式 | New project or request for a standard | Draft a project-applicable standard; mark the audit as “无现状证据”. |
| 审查模式 | User asks only for an audit, critique, report, or plan | Record evidence, gaps, and a versioned redesign checklist; do not implement because no implementation was requested. |
| 实施模式 | User asks to modify, fix, optimize, build, or implement | Run read-only preflight, select the best-supported solution, implement without another confirmation unless an escalation condition is present, then produce proof states. |

When a screenshot/design is present, also choose one intent:

- **还原模式:** preserve structure, initial state, CTA, material cues, information order, and visible size relationships. Fix only explicit defects.
- **规范化模式:** create Token and component consistency within the approved direction.

Precise pixel-to-rpx inference or conversion is prohibited unless original dimensions, scale, content bounds, and the declared target environment are all known and evidenced. If any prerequisite is missing, record the limitation, preserve visible relationships, and do not treat a compressed screenshot or device identity alone as a 750-rpx canvas.

## Mandatory evidence baseline

Record what is known before conclusions:

- absolute project 路径; 分支/工作树; 基线 commit; existing uncommitted changes;
- AppID identifier without secrets, `project.config.json`, `app.json`, base-library target, renderer, and page scope;
- native/custom navigation and TabBar; WebView/Skyline; installed libraries and their local versions;
- screenshots/design files with original dimensions and scale when available; current runtime screenshot, initial data, and interaction state;
- users, brand constraints, key task, target devices, dark mode, large text, elderly, resizable, large-screen, and landscape scope;
- every missing input as an **unknown**, including which conclusion or proof layer it limits.

For current behavior, local installed versions outrank latest web docs. For changing platform/library rules, verify the official source; if offline, label it “local snapshot, may be stale”.

## Rule and evidence contract

Every rule and finding must identify:

1. **Rule type:** 平台强制 / 官方建议 / 项目规范 / 组件库默认 / 专业建议.
2. **Evidence type:** visible screenshot/design fact, locatable code/config fact, official/project document, reproduced runtime result, or inference.
3. **Source/location:** URL and applicability, or file/page/screenshot/state location.
4. **Confidence:** high for direct current evidence; medium for consistent indirect evidence; low for visual inference, missing context, or possibly stale material.
5. **Inspectable evidence pointer:** exact official URL; local absolute/relative file path plus line/section/key; screenshot/design artifact ID plus visible region; or current conversation message/test Scenario ID plus a short exact quote. The quote is one contiguous verbatim substring of the named input; ellipsis, stitched fragments, or paraphrase are invalid. Every row repeats its complete pointer; “同上” and a Scenario ID without its same-cell quote are incomplete.
6. **Inference:** when a professional conclusion is derived from inputs, cite those input pointers and state the inference separately. Unknown or absent evidence points to the message/scenario quote that shows what was supplied; “无项目证据” alone is not a pointer.

The rule-type field contains exactly one canonical value: `平台强制`, `官方建议`, `项目规范`, `组件库默认`, or `专业建议`. Put conditions such as “when DarkMode is enabled” in a separate applicability field, never inside the type value.

Never promote official guidance, a library default, or aesthetic preference to a platform mandate. Never invent code, runtime, device, performance, screenshot, or legal evidence.

## Claim-to-evidence closure

A claim such as “全部修复”, “同类控件均通过”, or an unqualified `PASS` requires a coverage ledger: component family, every applicable page/selector/instance, relevant state and environment, `checked/total`, executed acceptance, and evidence pointer. A sampled control, container rectangle, or static style declaration cannot be extrapolated to untested siblings.

Keep outcome proof separate from implementation choices. `min-height`, `line-height`, Flex/Grid, padding, or an added label wrapper may help implement alignment, but none alone proves rendered text/icon alignment. When internal content geometry applies, report its proof separately from touch-target size, overflow, and container bounds; use the control/content-group measurement and optical-review procedure in the [audit checklist](references/audit-checklist.md).

Newer or higher-fidelity evidence supersedes a conflicting earlier conclusion. A runtime screenshot or measured result that contradicts `PASS` reopens the finding immediately. Mark each affected proof layer `FAIL`, `NOT RUN`, or `BLOCKED` until the named acceptance and sibling regression scope are executed again.

## Mode-shaped output contract

Use the output shape that matches the user's task. Do not force a long audit report into a normal implementation turn.

- **建规模式 / 审查模式:** render **设计规范**, **审查报告**, and **改版清单** in that order. With no artifact, state “无现状证据”; unavailable values remain **未知/不适用 + reason**.
- **实施模式:** give a concise progress update with goal, material assumptions, and acceptance; implement; then report changed scope and the proof matrix. Do not repeat unchanged design/audit tables unless the user asks for them or they materially changed.
- **Decision/status questions:** answer the decision directly. If escalation is required, ask one consolidated question with the recommended default; do not surround it with invented alternatives or three empty output slots.

Use the paste-ready structures in [deliverable templates](references/deliverable-templates.md).

## Autonomy and escalation gate

### DEFAULT: AUTO-PROCEED

Treat a request to modify, fix, optimize, build, or implement as authorization for normal in-scope project writes. Before writing, inspect the repository and resolve discoverable facts yourself. Select one solution using current project conventions, local dependency versions, the smallest sufficient diff, reversibility, user-visible quality, and executable acceptance. State minor assumptions and proceed.

Do not manufacture alternatives. Present multiple options only when two or more materially different outcomes remain plausible after reasonable read-only investigation and the user must own that trade-off. A best option with weaker alternatives is not a reason to ask.

### ESCALATE: MATERIAL DECISION REQUIRED

Record this state as `ESCALATED`.

Pause and ask one consolidated question only when all are true:

1. the unresolved issue would materially change user-visible behavior, scope, architecture, dependency strategy, cost, permissions, external publication/message, data safety, or reversibility;
2. the request and project evidence do not establish a defensible direction;
3. safe read-only inspection cannot resolve it; and
4. choosing silently would exceed the user's requested authority or create a substantial risk of the wrong product outcome.

Lead with the recommended default and explain the consequence in one sentence. Ask only for the missing decision. Do not turn the question into a menu unless the choices are genuinely mutually exclusive and material.

For a component-library migration, keep `source library/current version` and `target library/target version` as separate evidence fields. Never name the current source library as the migration target. When the target is unknown, label it unknown; recommend retaining the evidenced source by default and ask whether replacement itself is required and, if so, what target or product outcome governs it.

An audit-only request, “do not modify”, or an unavailable required artifact is not an approval problem: respect the requested mode or report `BLOCKED`. Destructive deletion, paid purchase, production publish, external message, credential/permission change, irreversible migration, or legal/privacy/security decision still follows the surrounding platform and user-authorization rules; explicit authorization already present in the request does not need to be requested twice.

## Implementation preflight

Immediately before writes:

1. Re-read the user's requested outcome, scope, constraints, and success criteria.
2. Recheck absolute path, branch/worktree, baseline, status, 目标文件 snapshots, and requested 范围.
3. Confirm local library version, renderer, navigation/TabBar mode, and test commands.
4. Resolve small discrepancies through read-only inspection. If the discovered change stays within the requested outcome, update the working record and continue; if it triggers every escalation predicate, ask the consolidated question.
5. Preserve unrelated user changes; edit only files and behavior needed for the requested outcome.

Use retain → map → migrate for library governance. Activity, stars, or personal preference are background signals only. A broad library migration with unresolved behavior, version, renderer, rollback, or package-impact choices normally triggers the escalation test; a clearly requested and fully evidenced migration may proceed.

## Proof-state contract

Every verification layer uses exactly one state. The state cell contains only the exact token; put scope or qualifications in the evidence/reason column:

- `PASS`: the check ran and its evidence met acceptance.
- `FAIL`: the check ran and found a mismatch.
- `NOT RUN`: the check did not run; state why.
- `BLOCKED`: a tool, permission, device, data, or external condition prevented it; state the blocker.

Report separate rows for static rules, build/compile, runtime/interaction, control internal geometry, optical alignment, visual comparison, multi-size/environment, accessibility/elderly, privacy/permission, performance, and regression/scope. Include command/tool, environment, evidence, acceptance per row. Static or Python tests cannot prove DevTools compile, device behavior, internal content geometry, optical alignment, visual parity, or release readiness. If DevTools or a device was unavailable, those layers are `NOT RUN` or `BLOCKED`, never `PASS`.

An optical screenshot mismatch fails optical alignment only. It does not by itself fail runtime/interaction when no interaction was executed; that row remains `NOT RUN` or `BLOCKED`. Likewise, an interaction result cannot prove geometry or optical alignment.

Regression/scope is `NOT RUN` unless a named scope or regression check actually ran and its evidence met a stated acceptance criterion.

## Reference routing

- Platform constraints and official-guidance boundaries: [WeChat baseline](references/wechat-baseline.md)
- Token layers, units, states, hierarchy, and extremes: [design system](references/design-system.md)
- Device, renderer, mode, and proof matrices: [compatibility matrix](references/compatibility-matrix.md)
- Local-version-first component decisions: [library adapters](references/library-adapters.md)
- Audit order, severity, evidence, accessibility, privacy, and performance: [audit checklist](references/audit-checklist.md)
- All required output fields: [deliverable templates](references/deliverable-templates.md)
- Official URLs, applicability, and refresh dates: [source registry](references/source-registry.md)
- Full audit-to-autonomous-implementation-to-proof flow: [audit and implementation example](examples/audit-and-approval.md)

## Quick reference

| Situation | Required response |
| --- | --- |
| New project, no artifacts | Three outputs; audit says “无现状证据”; unknowns remain explicit. |
| Clear request says “直接改/修复/优化” | Inspect, choose the best-supported option, implement, and verify in the same turn. |
| Baseline or target changed | Recheck scope; continue if still within the requested outcome, otherwise apply the material-decision escalation test. |
| Several cosmetic options exist but one is best supported | Use the best option; do not ask the user to choose weaker alternatives. |
| Major migration has unresolved product/architecture consequences | Recommend a default and ask one consolidated material question. |
| Unknown screenshot geometry | Preserve visible relationships; no precise pixel-to-`rpx` claim. |
| Existing Vant/WeUI/TDesign | Inspect local version and mappings; do not migrate by popularity. |
| Only static tests ran | Static may be `PASS`; unrun runtime/visual layers are `NOT RUN` or `BLOCKED`. |
| One control or CSS rule passed | Inventory siblings; internal geometry and optical alignment remain separate proof rows. |

## Red flags and common mistakes

- “Every implementation needs checklist approval.” Normal requested implementation uses `AUTO-PROCEED`; approval theatre is not safety.
- “I should show three options to be thorough.” Do not manufacture alternatives when one option is best supported.
- “Any branch or file drift means ask again.” First inspect the drift; ask only when it creates a material unresolved decision.
- “The user omitted a fact I can read from the repository.” Discover it; do not transfer routine investigation back to the user.
- “TDesign is more active, so replace Vant.” Popularity is not compatibility evidence.
- “The screenshot width equals 750rpx.” Unknown screenshot geometry cannot prove that mapping.
- “Tests passed, so everything passed.” Proof layers cannot substitute for one another.
- “The button is 44px and has `line-height`, so its label is centered.” Container size and CSS presence do not prove rendered content geometry.
- “One sampled pill passed, so all pills passed.” Universal claims require `checked/total` coverage and no conflicting newer evidence.
- A Toast is not a substitute for loading, empty, error, and result states.
- Hard-coded capsule/safe-area/device values are not an environment strategy.
- Accessibility, privacy, and performance checks do not replace legal review or real measurements.
