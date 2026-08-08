# Design-system core

## Four Token layers

1. **Raw values:** palette, dimension scale, weight, radius, elevation, duration, and easing primitives. Raw names describe values, not UI intent.
2. **Semantic Tokens:** roles such as text-primary, text-secondary, surface-page, surface-container, border, mask, brand, success, warning, and error.
3. **Component Tokens:** semantic roles mapped to Button, Cell, navigation, TabBar, dialog, form, list, and feedback components.
4. **Page exceptions:** a scoped override with reason, affected page/component, owner, review/exit condition, and decision record or issue ID. An exception must not become an ownerless magic value.

Cover color, typography, spacing, size, radius, border, shadow/elevation, z-index, motion, safe area, and touch target roles. Register deprecated Tokens and migrations rather than silently repurposing names.

## Unit strategy

- Continue the project's approved `rpx`/`px` strategy for layout, spacing, and responsive dimensions.
- Keep hairlines, measured device pixels, and system/API-returned values in the units their implementation requires.
- Obtain capsule, status bar, safe area, window, and keyboard values from the current environment rather than copied device constants.
- Precise pixel-to-rpx inference or conversion is prohibited unless original dimensions, scale, content bounds, and the declared target environment are all known and evidenced.
- Validate typography under WeChat/system font scaling; a nominal design size does not prove rendered layout.
- If any screenshot-conversion prerequisite is missing, record only visible proportions and relationships. No 750-rpx assumption is valid, and device identity alone does not establish the declared target environment.

## Layout and information hierarchy

For each page, specify:

- primary user task and flow endpoint;
- navigation level, title, return/exit path, and interruption recovery;
- primary/secondary CTA role, placement, and competing actions;
- title/body/secondary text hierarchy and maximum content behavior;
- page/container nesting, width constraints, spacing rhythm, separators, density, and scroll ownership;
- fixed/sticky regions, keyboard avoidance, bottom safe area, and overlay behavior.

Avoid adding wrapper containers solely for visual depth. Exceptions need evidence that hierarchy or grouping requires them.

## Component contract

Every reusable component defines:

- role and supported content;
- structure, semantic labels, size/spacing, Token mappings, and internal text/icon content-group geometry;
- default, pressed/active, focused where applicable, selected, disabled, loading, error, and success states;
- long text, empty value, missing image, large number, multiline action, and localization behavior when applicable;
- interaction, cancellation, retry, destructive consequence, and accessibility feedback;
- library/version or custom-component boundary.

Loading, empty, error, and result feedback are different states. A visual disabled state is not enough if the user cannot understand why or recover.

Outcome criteria are separate from implementation choices. Define the required rendered relationship—content-group center, padding balance, baseline/optical alignment, clipping behavior, multiline reflow, and declared tolerance/environment—before selecting Flex, Grid, `line-height`, padding, or an extra label wrapper. Static declarations and touch-target dimensions do not prove the rendered outcome.

## Content extremes

Test the extremes actually relevant to the product, including:

- long Chinese, mixed Chinese/English, large numbers, empty values, long titles, multiline buttons, and clipped labels;
- keyboard overlap, pagination end, duplicate submission, slow request, weak network, offline, and service unavailable;
- missing/failed images, zero results, partial results, expired data, permission refusal, and unsupported capability.

Enable bilingual/multilingual rules only when the project needs them. Do not pretend generic text samples prove real business content.

## Safe area, motion, and stacking

- Express safe-area and capsule behavior as semantic layout rules backed by runtime values.
- Define motion purpose, duration/easing Token, reduced/disrupted-motion behavior where relevant, cancellation, and state after interruption.
- Treat animation smoothness as a runtime/performance question, not a static-style claim.
- Maintain a small semantic z-index scale for base content, sticky regions, navigation, overlays, dialogs, and critical system-like layers.
- Verify stacking with native/custom components, scroll containers, `root-portal`, WebView, and Skyline in the actual renderer. A large numeric z-index is not universal proof.

## Conflict and governance order

Resolve conflicts in this order:

1. current platform mandate and runtime capability;
2. user-approved project standard and task goal;
3. official WeChat guidance;
4. local component-library default;
5. professional recommendation.

Existing code is evidence of current state and change cost, not an automatic higher-priority standard. If implementation constraints prevent the approved result, report the impact and request a scoped checklist change.
