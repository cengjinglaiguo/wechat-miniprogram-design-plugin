# Example: Vant page audit, autonomous implementation, and scoped proof

This is a worked example, not evidence about a real repository. It demonstrates one requested implementation turn: evidence baseline, compact audit record, `AUTO-PROCEED`, preflight, implementation, and layered proof.

## Input and baseline

The user supplies a chat-compressed screenshot and an existing native WeChat Mini Program at `/workspace/wechat-shop`. The page uses Vant Weapp. The screenshot's original dimensions, compression ratio, scale, and device are unknown. The user asks to “直接按图改好” and does not accept a product redesign.

Evidence collected for the example:

- Project: `/workspace/wechat-shop`
- Branch/worktree: `main`, `/workspace/wechat-shop`
- Baseline commit: `8c31e2a`
- Existing uncommitted changes: none
- Target page: `pages/order/detail`
- Target files observed: `pages/order/detail.wxml`, `pages/order/detail.wxss`
- Renderer: WebView, from project configuration
- Navigation/TabBar: native navigation; no TabBar on this page
- Local component library: `@vant/weapp` 1.11.7, from lockfile
- Screenshot: compressed chat image; original dimensions/scale/device **未知**
- Runtime/DevTools/device evidence: **未提供**
- Visual intent: **还原模式**
- EXAMPLE-EVIDENCE-01: “The user requires screenshot parity rather than redesign; the supplied chat image has unknown original dimensions, scale, content bounds, and device.”
- EXAMPLE-EVIDENCE-02: “At baseline `8c31e2a`, `pages/order/detail.wxml` places the secondary status before the main amount and contains the recorded order-state `wx:if` branches, bindings, CTA, and handlers.”
- EXAMPLE-EVIDENCE-03: “At baseline `8c31e2a`, `pages/order/detail.wxss` uses card spacing inconsistent with the adjacent page's named spacing value; the lockfile records `@vant/weapp` 1.11.7 and the page declares its existing `van-button`.”

The assistant records the evidence and working checklist before writes, then continues in the same turn because the requested restoration is scoped, reversible, and has one best-supported implementation.

## Output 1: 设计规范 v0.1-page-delta

Scope: `/workspace/wechat-shop/pages/order/detail`, based on commit `8c31e2a`. This is a page-level delta, not a replacement for the project-wide system.

| Rule ID | Rule | Type | Evidence type | Evidence/source | Inference | Confidence | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DS-01 | Preserve screenshot structure, initial order state, price/action information order, primary CTA, and card-like material cues. | 项目规范 | official/project document | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-01: “The user requires screenshot parity rather than redesign; the supplied chat image has unknown original dimensions, scale, content bounds, and device.” | Screenshot parity is the declared intent, but exact geometry is not established. | High for intent; low for exact geometry | Same elements/order/initial state remain; no new product flow. |
| DS-02 | Use existing project semantic colors/spacing and local Vant variables where they already cover the role. | 专业建议 | locatable code/config fact | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-03: “At baseline `8c31e2a`, `pages/order/detail.wxss` uses card spacing inconsistent with the adjacent page's named spacing value; the lockfile records `@vant/weapp` 1.11.7 and the page declares its existing `van-button`.” | Existing project values and local Vant are the lowest-risk starting point. | High | No second library; changed values trace to existing Token/variable or scoped exception. |
| DS-03 | Precise screenshot-to-`rpx` inference requires evidenced original dimensions, scale, content bounds, and declared target environment. | 专业建议 | official/project document | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-01: “The user requires screenshot parity rather than redesign; the supplied chat image has unknown original dimensions, scale, content bounds, and device.” | A numerical pixel-to-`rpx` conversion would exceed the available evidence. | High | No claimed pixel-to-`rpx` formula; measurements are relational or project-based. |
| DS-04 | Loading, missing data, and action feedback remain distinct; the page must preserve existing business states. | 专业建议 | locatable code/config fact | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-02: “At baseline `8c31e2a`, `pages/order/detail.wxml` places the secondary status before the main amount and contains the recorded order-state `wx:if` branches, bindings, CTA, and handlers.” | Existing states require preservation; runtime behavior remains unproven. | Medium | Existing conditional branches and handlers remain present; runtime proof remains pending. |

Units: retain the project's current `rpx`/`px` policy. Any spacing adjustment uses existing project scale values or a named page-scoped exception. Exact screenshot geometry is **不适用** because original dimensions, scale, content bounds, and a declared target environment are not all known and evidenced.

Compatibility scope for this checklist: current WebView page, native navigation, light mode, normal text. Dark mode, large text, iOS/Android runtime, other window sizes, Skyline, accessibility reader, privacy flows, and performance measurements are **未知/未运行** and cannot be claimed.

## Output 2: 审查报告

| Finding ID | Severity | Rule type | Confidence | Evidence type | Evidence/source | Inference | Current/difference and impact | Affected instances | Coverage | Recommendation | Acceptance | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | P1 | 项目规范 | High | official/project document; locatable code/config fact | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-01 and EXAMPLE-EVIDENCE-02: “The user requires screenshot parity rather than redesign”; “`pages/order/detail.wxml` places the secondary status before the main amount”. | The reading order conflicts with the declared restoration intent. | Current secondary status precedes the main order amount. | `pages/order/detail.wxml`, amount/status pair | 1/1 static instance inspected; runtime/visual not run | Reorder existing presentational blocks only; preserve data binding and handlers. | Main amount precedes secondary status; element set, initial state, CTA, and events unchanged. | Small |
| F-02 | P2 | 专业建议 | Medium | official/project document; locatable code/config fact | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-01 and EXAMPLE-EVIDENCE-03: “the supplied chat image has unknown original dimensions, scale, content bounds, and device”; “`pages/order/detail.wxss` uses card spacing inconsistent with the adjacent page's named spacing value”. | Exact `rpx` cannot be inferred; reuse a named project value. | Current card spacing is inconsistent with adjacent project page values. | Recorded card selectors in `pages/order/detail.wxss` | 1/1 named static scope; runtime sizes not run | Reuse an existing spacing value from the project scale; do not derive from screenshot pixels. | Target selectors use the named/existing value; no unowned magic value. | Small |
| F-03 | P2 | 组件库默认 | High | locatable code/config fact | `examples/audit-and-approval.md`, §Input and baseline, EXAMPLE-EVIDENCE-03: “the lockfile records `@vant/weapp` 1.11.7 and the page declares its existing `van-button`”. | Replacing local Vant adds migration risk without a demonstrated gap. | Vant is already local for the CTA. | Recorded CTA `van-button` | 1/1 library declaration inspected; geometry/optical not run | Retain Vant and map current project role. | No library/package/component replacement. | None |

### Component-family coverage

| Component family | Pages/selectors/instances | Variants and states | Environment/text scale | Checked/total | Internal geometry | Optical review | Conflicting newer evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Vant primary CTA | `pages/order/detail.wxml`, recorded `van-button`, 1 instance | Default state only; loading/disabled unknown | Runtime and text scale unknown | 1/1 static declaration; 0/1 rendered instance | `NOT RUN` — no rendered control/content-group rectangles | `NOT RUN` — no runtime screenshot | None supplied; any later conflicting runtime artifact reopens F-03. |

Runtime state correctness, device appearance, exact visual parity, large text, accessibility reader, privacy, and performance are **not audited as facts** because no corresponding evidence was run or supplied.

## Output 3: 改版清单 v1

- Absolute project path: `/workspace/wechat-shop`
- Branch/worktree: `main`, `/workspace/wechat-shop`
- Baseline commit: `8c31e2a`
- Target-file snapshots: hashes recorded for `detail.wxml` and `detail.wxss`
- Existing uncommitted changes: none
- Decision status: `AUTO-PROCEED`

| Checklist ID | Finding ID | Target files/pages | Minimal change | Acceptance | Proof layer | Dependency | Cost | Decision basis |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | F-01 | `pages/order/detail.wxml` | Reorder the existing amount and status presentation blocks; retain bindings, conditions, CTA, and handlers. | Structure/order matches DS-01; binding/condition/event set unchanged in diff. | Static; runtime; visual | Runtime page data for later verification | Small | Best-supported restoration; no product-flow choice remains. |
| C-02 | F-02 | `pages/order/detail.wxss` | Map card spacing to the existing project spacing value; no screenshot-to-`rpx` conversion. | Exact target selectors use existing value; no unrelated selectors change. | Static; visual; multi-size | Known runtime window for visual proof | Small | Smallest project-consistent change; no new Token or library. |

No Vant/TDesign migration, JavaScript change, JSON change, new component, new Token system, or other page is included. If the path, branch/worktree, commit, target-file content, checklist items, or required files change, preflight updates the record and continues when the change remains inside this restoration outcome; a material unresolved expansion is escalated.

**The assistant does not stop for ceremonial confirmation.** “直接按图改好” requests implementation, and the evidence establishes a single best-supported, reversible scope.

## Autonomous implementation turn

- Decision status: `AUTO-PROCEED`
- Goal and scope: restore the recorded order-page hierarchy and project-consistent spacing only.
- Material assumptions: exact screenshot pixels remain unknown, so no pixel-to-`rpx` claim is made.
- Best-supported implementation: reuse the current Vant setup and existing spacing scale, change only the two recorded presentation files, preserve business states and handlers.
- Alternatives: omitted because no unresolved material trade-off remains.

The full three audit outputs above are not repeated before implementation. The preflight below establishes that the best-supported implementation still matches the live repository.

## Implementation preflight

| Field | Recorded baseline | Current value | Result | Evidence |
| --- | --- | --- | --- | --- |
| Absolute path | `/workspace/wechat-shop` | `/workspace/wechat-shop` | Match | Current working directory |
| Branch/worktree | `main`, same worktree | `main`, same worktree | Match | Git branch/worktree output |
| Baseline commit | `8c31e2a` | `8c31e2a` | Match | Git HEAD |
| Target-file snapshots | Recorded WXML/WXSS hashes | Unchanged | Match | Recomputed hashes |
| Scope | v1 C-01/C-02 | v1 C-01/C-02 | Match | User request and decision record |
| Library/renderer | Vant 1.11.7, WebView | Vant 1.11.7, WebView | Match | Lockfile/config |

Because the requested outcome and implementation evidence remain aligned, implementation proceeds. A routine baseline difference would be inspected and recorded; only a material unresolved direction or authority change would trigger one consolidated question.

## Scoped implementation

- Modified only `pages/order/detail.wxml` for C-01.
- Modified only `pages/order/detail.wxss` for C-02.
- Preserved bindings, conditions, handlers, CTA, initial state, local Vant usage, and all unrelated user files.
- Did not add a second component library or infer screenshot pixels as exact `rpx`.

## Post-implementation proof matrix

Replayable commands executed in `zsh` from `/workspace/wechat-shop` for the example's two `PASS` rows:

```bash
git diff --check 8c31e2a -- pages/order/detail.wxml pages/order/detail.wxss
git diff --unified=0 8c31e2a -- pages/order/detail.wxml pages/order/detail.wxss
rg -n 'wx:if|bind|catch|van-button' pages/order/detail.wxml
git diff --name-only 8c31e2a --
git status --short
```

| Layer | State | Environment/command | Acceptance | Evidence or reason |
| --- | --- | --- | --- | --- |
| Static rules | `PASS` | `zsh` at `/workspace/wechat-shop`; first three commands above | Only recorded files/roles changed; event/binding set unchanged | `git diff --check` exited 0; zero-context diff contains only C-01/C-02 hunks; `rg -n` output confirms the recorded condition, event, and Vant button tokens remain present. |
| Build/compile | `NOT RUN` | WeChat DevTools unavailable in this example | Project compiles in recorded config | No compile was executed; compile status is unknown. |
| Runtime/interaction | `NOT RUN` | No DevTools/device runtime | Initial/loading/error/action paths work | No runtime evidence exists. |
| Control internal geometry | `NOT RUN` | No rendered control/content-group rectangles | Project-declared center, padding, clipping, and icon-label criteria met | Static Vant declaration and control size cannot prove internal content geometry. |
| Optical alignment | `NOT RUN` | No current runtime screenshot | Text/icon group appears aligned in named states | No optical review ran. |
| Visual comparison | `NOT RUN` | No known-dimension reference or runtime screenshot | Declared structure and visual tolerance met | Compressed unknown-size source cannot support pixel parity. |
| Multi-size/environment | `NOT RUN` | No OS/window matrix executed | Declared environment cells meet acceptance | No device/window checks ran. |
| Accessibility/elderly | `NOT RUN` | No reader or large-text run | Semantics and reflow meet scope | Static preservation alone does not prove behavior. |
| Privacy/permission | `NOT RUN` | Page privacy path not exercised | Applicable permission states work | Checklist does not change privacy behavior; no runtime check ran. |
| Performance | `NOT RUN` | No DevTools/device measurement | No performance regression against the recorded scope | No measurement ran; no numeric claim is made. |
| Regression/scope | `PASS` | `zsh` at `/workspace/wechat-shop`; last two commands above | Only recorded files/IDs changed; unrelated changes preserved | `git diff --name-only` output is exactly `pages/order/detail.wxml` and `pages/order/detail.wxss`; `git status --short` lists only those two modified files. |

Result: the executed static and scope checks pass. Build, runtime, internal geometry, optical alignment, visual, device, accessibility, privacy, and performance proof remain unavailable and are not described as “all passed” or “ready to publish”.
