# Compatibility and proof matrix

## Build the scope from project evidence

Start with the minimum supported matrix, then add rows only when configuration, declared product scope, or implementation evidence requires them. An untested cell stays `NOT RUN` or `BLOCKED`; it is not implicitly supported.

### Core axes

| Axis | Minimum cells | Evidence needed |
| --- | --- | --- |
| OS | iOS, Android | Actual OS/device or simulator environment and replayable state. |
| Window | One small supported window, one main target window | Width/height, safe area, capsule/navigation values, screenshot or steps. |
| Appearance | Light; dark when supported | Project configuration, semantic colors, component/overlay/system surfaces. |
| Text | Normal, large/expanded text | Font setting, wrapping/reflow, truncation, information completeness. |
| Navigation | Native or custom Navigation Bar; native or custom TabBar | Actual project mode, capsule/status/safe-area/keyboard behavior. |
| Renderer | WebView and/or Skyline as actually enabled | Page configuration, local library support, runtime proof per renderer. |

### Conditional axes

Add iPad, PC, landscape, resizable window, mouse, and keyboard checks when the project enables or targets them. Add low-base-library behavior, privacy-update paths, accessibility reader checks, weak network, and offline states when relevant to the feature.

## Page/environment matrix

Use one row per meaningful combination; avoid a vague “all devices” claim.

| Matrix ID | Page/state | OS/device | Window | Light/dark | Text size | Nav/TabBar | Renderer | Expected behavior | State | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ENV-01 | Initial primary task | target | small/main | enabled modes | normal/large | actual mode | actual renderer | Measurable acceptance | PASS/FAIL/NOT RUN/BLOCKED | Tool, screenshot, command, or steps |

## High-risk combinations

- Custom navigation + capsule/status bar + large text.
- Fixed bottom CTA/custom TabBar + keyboard + bottom safe area.
- Overlay/dialog + scroll container + native component/`root-portal`.
- Skyline + locally installed third-party/custom component.
- Dark mode + image/icon states + native system surface.
- Resizable window + split/drag width + long content.
- Permission refusal/update + low base-library or unavailable API.

Test combinations that can interact; isolated axis checks do not prove combined behavior.

## Proof layers

| Layer | What it proves | Acceptable evidence | Does not prove |
| --- | --- | --- | --- |
| Static rules | Target files, selectors, Tokens, config, imports, scope | File/line, diff, linter, targeted assertion | Compile, runtime, visual parity |
| Build/compile | Current project compiles under the checked environment | Existing build command or DevTools result with version/config | Device interaction or appearance |
| Runtime/interaction | Initial and alternate states behave in the checked runtime | Replayable steps, logs, runtime capture | Other devices/renderers |
| Visual comparison | Known reference and runtime capture meet stated tolerance | Reference dimensions, environment, screenshots/overlay | Unknown-size source fidelity or all sizes |
| Multi-size/environment | Enabled axis cells behave as accepted | Filled matrix rows with environment evidence | Untested cells |
| Accessibility/elderly | Semantics, reading, large text, target and information checks ran | Tool/manual procedure and captures | Legal/privacy compliance |
| Privacy/permission | Requested permission states and recovery ran | State steps, config/API evidence | Legal sufficiency or review guarantee |
| Performance | Measured target meets approved baseline | DevTools/device measurements and method | Unmeasured devices/networks |
| Regression/scope | Approved change stayed scoped and checked neighbors | Diff scope, test results, baseline comparison | Unrun runtime layers |

## Allowed states

### State cell contract

Each State cell contains only one exact token: `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED`. Qualifications belong in the evidence/reason column, not beside or inside the token. Regression/scope is `NOT RUN` unless a named check was executed and its evidence met a stated acceptance criterion.

| State | Use only when | Required note |
| --- | --- | --- |
| `PASS` | The named check ran and met acceptance | Exact environment, action, and evidence. |
| `FAIL` | The named check ran and failed acceptance | Actual mismatch and reproduction. |
| `NOT RUN` | It was not executed | Reason and remaining risk. |
| `BLOCKED` | A named dependency prevented execution | Blocker and what would unblock it. |

Never collapse a proof table into “all passed” when one or more applicable rows are `NOT RUN`, `BLOCKED`, or absent. DevTools unavailable means DevTools compile/runtime/visual rows cannot be `PASS`; no device screenshot means device visual proof is not present.
