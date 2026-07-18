# Component-library adapters

## Local version first

For an existing project, inspect the installed package/version, import path, theme variables, component declarations, renderer, page usage, and project overrides before consulting latest documentation. The local version explains current behavior; newer official material supports an upgrade proposal only.

For a new project, compare business density, brand requirements, WeChat-native feel, component coverage, current maintenance, renderer/base-library support, bundle cost, and team experience. Stars and activity are background signals, never sufficient migration evidence.

## Governance sequence

1. **Retain:** keep the current library/component when it meets the approved semantic role and acceptance.
2. **Map:** map project semantic Tokens and component roles onto the local API/theme surface.
3. **Migrate:** propose replacement only with capability gaps, mapping, file/page scope, bundle and theme cost, renderer risk, regression plan, rollback, and explicit checklist approval.

An isolated proof-of-concept or trial page still writes implementation code and therefore needs an approved versioned checklist. Mixed libraries require a page/component inventory before any consolidation.

## Adapter boundaries

### TDesign MiniProgram

- Treat it as the Mini Program-specific component and Token/theme surface.
- Do not apply TDesign APIs from web, React, or another platform to the Mini Program package.
- Verify the locally installed version, page JSON declarations, theme variables, renderer support, and project overrides.

### WeUI WXSS

- Treat it as a WXSS/style baseline that can express WeChat-native visual language.
- Do not report stylesheet classes as if they supplied a full Mini Program component API or interaction behavior.
- Record which styles are copied/imported and which project overrides own their behavior.

### WeUI MiniProgram

- Treat it as the Mini Program component layer.
- Distinguish its API/components from WeUI WXSS styles and record any dependency or overlap.
- Check local component declarations, versioned API, theme/customization boundaries, and renderer behavior.

### Vant Weapp

- Treat it as a mature mobile-business component layer, not a reason to copy web/Vue APIs.
- Map project semantics using variables/APIs exposed by the installed version and existing overrides.
- Do not replace it merely because TDesign or another library appears more active.

### Custom components

- Map semantic role, states, Tokens, accessibility, and content extremes first.
- Then decide whether the existing API needs a scoped extension or whether a library component can replace it.
- Preserve public behavior and consumers unless the approved checklist explicitly changes them.

## Mixed-library inventory

| Field | Record |
| --- | --- |
| Library/local version | Package source, exact installed version, lockfile/config evidence |
| Scope | Pages and components using it |
| Duplicate roles | Buttons, forms, cells, dialogs, feedback, navigation, etc. |
| Theme ownership | Variables, WXSS overrides, custom Tokens, page exceptions |
| Costs | Bundle, duplicate styles, maintenance, test and migration effort |
| Risks | Visual conflict, event/API difference, renderer/base-library support |
| Decision | Retain, map, or propose approved migration |

## Migration checklist fields

A migration item must name source and target component/version, behavior/API mapping, missing capability, data/event changes, target files, visual/state acceptance, base-library/renderer matrix, package impact method, rollback, dependencies, and proof layers. If any necessary file or structural change is discovered after approval, authorization is invalid until the checklist is updated and approved again.
