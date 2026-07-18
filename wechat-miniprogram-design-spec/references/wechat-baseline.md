# WeChat platform baseline

## Classification rule

Do not flatten platform material into one authority level.

| Label | Meaning | How to state it |
| --- | --- | --- |
| 平台强制 | Current platform, base-library, API, privacy, or review behavior makes it required | Cite the current official source, applicable version, and observed project configuration. |
| 官方建议 | WeChat design or adaptation guidance recommends it | Call it guidance; do not describe it as an audit or API hard limit. |
| 项目规范 | The user approved it for this product | Record version, scope, owner, and exceptions. |
| 组件库默认 | The locally installed library exposes or styles it by default | Cite local version/API; it is not a WeChat platform mandate. |
| 专业建议 | It follows from task usability, consistency, or evidence | Give rationale and confidence; keep it negotiable. |

Rules that may change must be refreshed against the official sources. Without network access, label the claim “local snapshot, may be stale”.

## Navigation and task completion

- Identify whether navigation bar and TabBar are native or custom before applying spacing or interaction rules.
- Preserve a clear page title, current location, return path, primary task, and process endpoint.
- Derive status bar, menu capsule, safe-area, keyboard, and window measurements from the current APIs/environment. Do not hard-code a device model.
- For custom navigation or TabBar, verify capsule overlap, text scaling, focus/reading order, safe-area padding, selected state, keyboard interaction, and return behavior.
- Separate primary and secondary CTA roles. Irreversible or dangerous actions need explicit consequence text and confirmation.

## Feedback and failure states

Define loading, skeleton, empty, error, success, offline, no-permission, unsupported-device, and retry states separately. Do not use one Toast for all outcomes.

For form or network actions, check submitting, repeated submission, cancellation, slow response, retry, failure recovery, and whether feedback remains perceptible to assistive technology. A disabled state must not be the only explanation of what is missing.

## Appearance and window constraints

### Dark mode

- First confirm whether the project enables/supports dark mode and how current colors are supplied.
- Map semantic roles for page/container backgrounds, primary/secondary text, borders, mask, brand, success, warning, and error.
- Test icons, images, native components, library components, overlays, and system navigation surfaces; color inversion alone is not proof.
- If dark mode is out of project scope, mark it not applicable with the scope decision rather than claiming support.

### Resizable, large screen, and landscape

- Only expand the matrix when the project enables `resizable`, iPad/PC, or landscape.
- Verify window resize, minimum/maximum useful width, reflow, scroll ownership, mouse/keyboard input where applicable, and transient overlays.
- Do not equate a phone-width screenshot with resizable-window evidence.

### Skyline and WebView

- Read renderer configuration and page-level use before making support claims.
- Treat overlay, scrolling, native components, `root-portal`, animation, selector behavior, and library support as environment-specific.
- WebView and Skyline evidence do not substitute for one another; test the renderer actually enabled on each target page.

## Accessibility and elderly users

- Give non-native content, actionable icons, and meaningful images appropriate names/ARIA semantics.
- Verify reading/focus order and that status changes are perceivable.
- Do not encode a critical result only by color, position, or an unlabeled icon.
- Test WeChat/system font scaling, long text, multiline buttons, truncation, container reflow, and preservation of complete information.
- Check continuous touch targets, spacing between adjacent actions, and targets staying inside their visual/container boundaries.
- Any numeric contrast or target-size threshold must carry its official source and applicable context. Do not copy a number into a universal mandate.

## Privacy and permission experience

Audit at least: not requested, requesting, agreed, refused, explanation/retry, open settings, API unavailable, privacy agreement updated, and lower base-library behavior.

- Ask only when the current task needs the permission.
- Explain purpose and recovery; do not use deceptive defaults, forced consent, or a dead end after refusal.
- Distinguish UX completeness, platform integration, privacy-policy content, and legal conclusions.

This Skill can check platform integration and experience completeness. **It does not replace legal, privacy, security, or app-review counsel and must not claim legal compliance or guaranteed review approval.**

## Performance experience

- Prioritize useful first-screen content and stable layout during loading.
- Check image sizing/loading, long-list strategy, animation risk, repeated rendering, cancellation/retry, weak network, offline state, and service unavailability.
- Use project measurements, DevTools/performance evidence, or user-approved targets for numeric gates. Do not invent launch time, package size, frame-rate, or memory thresholds.

## Acceptance evidence

Platform/design claims need a source and applicability note. Runtime claims need the actual renderer, base-library, OS/window, font/mode, page/state, and replayable steps. If those checks did not run, use `NOT RUN`; if access or tooling prevented them, use `BLOCKED` and name the blocker.
