# Audit checklist

## Audit order

1. **Scope and action mode:** identify the requested outcome, mode, visual intent, absolute path/artifact, branch/worktree, baseline, target pages, and whether the task is audit-only, `AUTO-PROCEED`, or `ESCALATED`.
2. **Evidence baseline:** record configuration, local versions, renderer, navigation/TabBar mode, screenshots/design geometry, runtime state, device scope, existing changes, and unknowns.
3. **Sources and rule types:** refresh mutable official claims; label platform mandates, official guidance, project rules, library defaults, and professional recommendations separately.
4. **Primary task and hierarchy:** trace entry, current location, main action, return/recovery, endpoint, information order, and competing CTA.
5. **Components and states:** inspect navigation, form, list, search, selection, dialog, action sheet, feedback, loading, empty, error, success, danger, undo/recovery (撤销/恢复), permission, unsupported states, and internal content geometry for every applicable control family.
6. **System risks:** compatibility, accessibility/elderly, privacy/permissions, performance, content extremes, library boundaries, and regression scope.
7. **Deliverables:** use all three slots for standards/audits; use the compact implementation handoff for normal requested changes. Do not ask for ceremonial approval or manufacture alternatives.
8. **Implementation:** run preflight, implement the best-supported in-scope solution when `AUTO-PROCEED`, and record the proof layers without substituting one for another.

## Finding contract

Every finding contains:

- finding ID and P0/P1/P2 severity;
- rule type and applicable source/project rule;
- evidence type, exact location/environment, and confidence;
- current behavior and the specific difference;
- user/task impact;
- minimal recommendation;
- measurable acceptance and proof layer;
- change cost as a separate estimate;
- linked checklist ID or a reason no change is proposed.

### Severity

| Level | Definition |
| --- | --- |
| P0 | Likely review failure, core flow unavailable, high data/privacy risk, irreversible mistaken action, or a key user cannot complete the task. |
| P1 | Material harm to understanding, successful operation, state feedback, or cross-page consistency. |
| P2 | Non-blocking consistency, detail, or experience improvement. |

Severity is not implementation cost. A cheap fix can be P0; an expensive migration can be P2 or not justified.

### Confidence

| Level | Evidence |
| --- | --- |
| High | Current official/versioned rule, locatable code/config, reproduced runtime result, or direct known-dimension screenshot evidence. |
| Medium | Multiple consistent indirect signals, but incomplete current-environment reproduction. |
| Low | Visual inference, missing context, unknown screenshot geometry, or potentially stale material. Never phrase it as a confirmed fact. |

### Evidence types

- **Visible:** what is directly visible in a supplied screenshot/design; include file, state, original dimensions/scale when known.
- **Code/config:** exact file, relevant selector/component/config, and baseline.
- **Document:** official or approved project source plus applicability/version and check date.
- **Runtime:** tool/device, OS/window, renderer, mode, text scale, page/state, and replayable steps.
- **Inference:** the reasoning and missing fact that keeps confidence limited.

Never create supporting facts to fill a template. Unknown means unknown; an unrun check is `NOT RUN`, not a cautious `PASS`.

## Visual intent checks

For screenshot parity, determine from the request and project evidence whether the task is 还原模式 or 规范化模式. In restoration work, preserve structure, initial state, CTA, material cues, information order, and visible size relationships unless the requested scope says otherwise. Ask only if both intents remain materially plausible and would produce different results.

Precise pixel-to-rpx inference or conversion is prohibited unless original dimensions, scale, content bounds, and the declared target environment are all known and evidenced.

If any prerequisite is missing:

- record each unknown and affected conclusion;
- do not map the visible width to `750rpx` or produce a precise conversion formula;
- express acceptance as relationship/structure checks at a declared runtime size;
- request the smallest missing evidence needed for pixel-level comparison; device identity alone does not establish the target environment.

## Control internal geometry

Before claiming a component family is fixed, inventory every applicable page, selector/component, instance, content variant, interaction state, target environment, and text scale. Record `checked/total`; a sample never stands for untested siblings.

Use two independent proof channels when applicable:

1. **Measured geometry:** capture the rendered control rectangle and the complete text/icon content-group rectangle. Evaluate `dy = abs(centerY(content_group_rect) - centerY(control_rect))`, horizontal center when the design requires it, top/bottom padding symmetry, line-box clipping, and icon-label group alignment. Bind any numeric tolerance to the approved project acceptance and declared runtime/DPR/text scale; do not present a fixed tolerance as a platform mandate.
2. **Optical review:** inspect current runtime screenshots for baseline/font optical bias, native-control rendering, clipping, and states that geometric centers do not settle. Record the artifact, visible region, environment, and reviewer conclusion.

If bare text inside a native `button` has no separately measurable rectangle, measured geometry is `NOT RUN` or `BLOCKED` until a legitimate runtime measurement or approved instrumented wrapper exists. A screenshot can still make optical alignment `FAIL`; it cannot make the missing geometry measurement silently `PASS`.

Outcome criteria are implementation-independent. Flex/Grid, `line-height`, padding, or a `.button-label` wrapper are candidate fixes, not proof and not universal requirements. After one defect is found, sweep the same component family across every named sibling page/selector and reopen any older conflicting PASS.

## Accessibility and elderly checks

- Actionable icons, images, and non-native controls have meaningful labels/ARIA semantics.
- Reading/focus order matches task order; status changes are perceivable.
- Meaning is not conveyed only by color or an unlabeled icon.
- Normal and enlarged text preserve complete information, reflow, multiline actions, and container bounds.
- Touch targets are continuous, separated, and within visible/container boundaries.
- Custom navigation/TabBar remains usable with capsule, safe area, and large text.
- Any numeric contrast/target threshold states its official source and context.

## Privacy and permission checks

- Not requested, requesting, agreed, refused, explanation/retry, settings, API unavailable, agreement updated, and lower-base-library states.
- Request occurs at a task-relevant moment, with purpose and recovery.
- No induced/default consent and no dead end after refusal.
- Platform UX/integration findings are separated from legal conclusions. No guaranteed compliance or review claim.

## Performance and resilience checks

- First useful content and layout stability during loading.
- Images, long lists, animation risk, repeated render, cancellation/retry, duplicate submission.
- Slow/weak network, offline, service unavailable, stale/partial data.
- Numeric conclusions cite measured project/DevTools/device evidence or an approved baseline; otherwise remain qualitative and scoped.

## Library and renderer checks

- Installed version and actual import/declaration before latest documentation.
- Page-level WebView/Skyline use and public component support.
- Native/custom navigation and TabBar; overlays, scroll ownership, native components, and `root-portal`.
- Mixed-library inventory and retain → map → migrate decision.
- No migration based only on stars, activity, visual preference, or an unapproved trial.

## Completion check

Before reporting completion, confirm the response shape matches the mode, the decision status is recorded, writes match the requested outcome, every universal claim has complete `checked/total` coverage, no newer evidence contradicts the conclusion, and every proof row uses only `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED` with evidence or reason.
