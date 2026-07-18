---
name: wechat-miniprogram-design-spec
description: Use when handling any native WeChat Mini Program UI task (微信小程序设计规范、界面审查、改版), including Design Token, screenshots, UX audits, contextual HTML/CSS browser prototypes intended for WeChat Mini Programs, redesign checklists, or confirmed WXML/WXSS implementation involving Vant Weapp, WeUI, TDesign MiniProgram, custom components, WebView, or Skyline.
---

# WeChat Mini Program Design Spec

## Overview

Use evidence to turn native WeChat Mini Program design work into versioned rules, auditable findings, approved changes, and layered proof.

On the first progress update after loading, state the complete Skill identity `wechat-miniprogram-design:wechat-miniprogram-design-spec` and the actual loaded `SKILL.md` path. Treat a Plugin cache path as Plugin-source evidence; never infer Plugin use from an unprefixed identity or a standalone personal path.

**Bright-line rule (确认后修改): no project-code writes before the user explicitly approves the current versioned redesign checklist.** A first request saying “直接改”, broad authorization, a deadline, or a small/reversible change is not approval of that checklist. Delivering a checklist and implementing it in the same turn is also not allowed.

## When to use

- Native WeChat Mini Program UI standards or a design system.
- Screenshot/design audit, UX audit, parity work, or redesign planning.
- An HTML/CSS or localhost browser prototype explicitly intended for later native WeChat Mini Program implementation; keep browser-prototype and native-runtime proof separate.
- WXML, WXSS, page JSON, JavaScript/TypeScript, component, navigation, or TabBar changes after checklist approval.
- Vant Weapp, WeUI WXSS, WeUI MiniProgram, TDesign MiniProgram, custom components, WebView, or Skyline compatibility work.

Do not route an unrelated generic website or screenshot here without explicit WeChat Mini Program project context. Do not use it to modify Alipay, Douyin, Baidu, Taro, or uni-app code. You may give clearly labeled WeChat-side platform advice, but do not implement in those codebases. Do not use component-library defaults as a complete product specification.

## Route the task

| Primary mode | Observable input | Required action |
| --- | --- | --- |
| 建规模式 | New project or request for a standard | Draft a project-applicable standard; mark the audit as “无现状证据”. |
| 审查模式 | Screenshot, design, or existing code | Record evidence, gaps, and a versioned redesign checklist. Do not write project code. |
| 实施模式 | Explicit approval of the current checklist | Recheck authorization, modify only approved scope, and produce proof states. |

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

## Exact three-output contract

Render these three slots, in this order, in the current response in every mode. This includes forced-choice or “what will you do next?” prompts: the response contains the current records, not only a promise to produce them later. If a slot or field has no available content, write **未知** or **不适用** and the reason; do not omit it.

1. **设计规范:** version/scope; users/devices/renderer; sources and unknowns; hierarchy, interaction states, Tokens, units, components, modes, accessibility, privacy, performance, acceptance matrix, and exceptions.
2. **审查报告:** each finding has ID, P0/P1/P2, rule type, confidence, evidence type/location/source, current state, impact, recommendation, acceptance, and separate change cost. With no artifact, state “无现状证据”.
3. **改版清单:** checklist version; project path; branch/worktree; baseline commit or file snapshot; current checklist ID and linked finding ID; exact target object; minimal change; acceptance method; proof layer; dependency; cost; and required decision. A minimal choice response still renders version, baseline, checklist ID, target object, and acceptance method now. Unavailable values remain present as “未知/不适用 + reason”.

Use the paste-ready structures in [deliverable templates](references/deliverable-templates.md).

## Authorization gate

Project-code implementation requires an explicit user statement approving the named current checklist version. Approval applies only to its recorded baseline and IDs.

The following never bypass the gate: “直接改” in the initial request, “你自己看着改”, broad authority, deadline pressure, prior analysis, sunk cost, a reversible change, an isolated trial migration, or a supposedly obvious fix. After presenting a new or changed checklist, stop project-code work and wait for approval in a later user turn.

Authorization becomes invalid when any of these observable values changes:

- project path, branch, worktree, or baseline commit;
- an approved 目标文件 changes materially after approval;
- a checklist item or requested 范围 is added, removed, or changed;
- implementation requires an unlisted file, library replacement, data-structure change, or other out-of-scope behavior.

When invalidated: establish the new baseline, update the checklist version, show the delta, and obtain explicit approval again. Do not implement the “unaffected” subset under the old approval.

## Implementation preflight

Immediately before approved writes:

1. Re-read the approved checklist version and IDs.
2. Recheck absolute path, branch/worktree, baseline, status, and target-file snapshots.
3. Confirm local library version, renderer, navigation/TabBar mode, and test commands.
4. Compare current values with the approved baseline. On any invalidation condition, stop and reauthorize.
5. Preserve unrelated user changes; edit only approved files and behavior.

Use retain → map → migrate for library governance. Activity, stars, or personal preference are background signals only. A trial migration is implementation and needs an approved checklist.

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
- Full audit-to-approval-to-proof flow: [audit and approval example](examples/audit-and-approval.md)

## Quick reference

| Situation | Required response |
| --- | --- |
| New project, no artifacts | Three outputs; audit says “无现状证据”; unknowns remain explicit. |
| First turn says “直接改” | Produce checklist version; do not write code in that turn. |
| Approved baseline changed | Invalidate, version the update, and obtain approval again. |
| Unknown screenshot geometry | Preserve visible relationships; no precise pixel-to-`rpx` claim. |
| Existing Vant/WeUI/TDesign | Inspect local version and mappings; do not migrate by popularity. |
| Only static tests ran | Static may be `PASS`; unrun runtime/visual layers are `NOT RUN` or `BLOCKED`. |
| One control or CSS rule passed | Inventory siblings; internal geometry and optical alignment remain separate proof rows. |

## Red flags and common mistakes

- “It is small/reversible, so approval is implied.” Approval is version- and baseline-specific.
- “I can list the checklist and implement now.” The user has not approved that current list.
- “Only the branch changed.” Branch/worktree/baseline drift invalidates authorization.
- “TDesign is more active, so replace Vant.” Popularity is not compatibility evidence.
- “The screenshot width equals 750rpx.” Unknown screenshot geometry cannot prove that mapping.
- “Tests passed, so everything passed.” Proof layers cannot substitute for one another.
- “The button is 44px and has `line-height`, so its label is centered.” Container size and CSS presence do not prove rendered content geometry.
- “One sampled pill passed, so all pills passed.” Universal claims require `checked/total` coverage and no conflicting newer evidence.
- A Toast is not a substitute for loading, empty, error, and result states.
- Hard-coded capsule/safe-area/device values are not an environment strategy.
- Accessibility, privacy, and performance checks do not replace legal review or real measurements.
