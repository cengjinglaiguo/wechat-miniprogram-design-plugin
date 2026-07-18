# Deliverable templates

Use all three templates in order. Keep a slot even when it is not applicable; state the reason. Only save these to the project when the user asks for files.

## Minimum current response contract

Render the three current slots even when the user asks only for a choice or next action. A minimally filled response contains the current record now; a promise to create a checklist later is not the checklist record.

```markdown
## 1. 设计规范
[current scope/rule summary, or unknown/not applicable plus the reason]

## 2. 审查报告
[current evidence/status summary, or unknown/not applicable plus the reason]

## 3. 改版清单
- Checklist version: [current version]
- Baseline: [path + branch/worktree + commit/file snapshot, or unknown/not applicable plus the reason]
- Checklist ID: [current stable ID, or unknown/not applicable plus the reason]
- Target object: [exact file/page/artifact, or unknown/not applicable plus the reason]
- Acceptance method: [measurable check, or unknown/not applicable plus the reason]
- Approval status: PENDING
```

These fields are required in the current response for blank projects, screenshot-only work, and forced-choice answers. More detailed templates below expand this minimum record.

## Rule classification and evidence contract

Show this classification legend whenever the response contains rules or findings: `平台强制` = binding documented platform condition; `官方建议` = official non-mandatory guidance; `项目规范` = approved project rule; `组件库默认` = behavior of the locally evidenced library version; `专业建议` = reasoned recommendation. Only applicable rows are required; do not invent rows merely to use every type.

The Type cell contains exactly one canonical value from that legend. Put conditions or applicability in the separate Applicability field. For example, use `Type = 平台强制` and `Applicability = 项目启用 DarkMode 且当前配置满足来源条件`, not `Type = 平台强制，条件式`.

Every rule/finding row includes an independent Evidence type, Evidence/source, Inference, and confidence field. Evidence type names the kind of support: visible screenshot/design fact, locatable code/config fact, official/project document, reproduced runtime result, or inference. Evidence/source is the separately inspectable pointer: (a) exact official URL; (b) local absolute/relative file path plus line/section/key; (c) screenshot/design artifact ID plus visible region; or (d) current conversation message or test Scenario ID plus a short exact quote. Generic labels are not evidence pointers.

The first two forms can be summarized as: exact URL or local file/config/package path plus section or key.

Labels such as “当前需求”, “适配规范”, or “无项目证据” are generic labels; generic labels are not evidence pointers.

Every Evidence/source cell repeats its own complete pointer; never use `同上`, ditto marks, or a pointer stored only in an earlier row. A Scenario ID without a short exact quote in the same cell is incomplete. Repeated inputs therefore repeat the Scenario ID/message label and quote in every affected row.

A short exact quote is one contiguous verbatim substring of the named message or scenario. Ellipsis (`…` or `...`), stitched fragments, and paraphrase are not exact quotes. If one contiguous sentence supports multiple rows, repeat that complete sentence in each row.

Professional inference cites its specific input pointer and states the inference separately in the Inference field. Unknown or absence evidence points to the message or scenario quote that shows the supplied inputs. For example: `Evidence type = current conversation fact`; `Evidence/source = PRESSURE-05, current user message: “没有代码、截图、组件库或设备范围”`; `Inference = current implementation and device support cannot be concluded`. “本次需求推理”, “当前需求无验收定义”, or “无项目证据” alone is insufficient.

## 1. 设计规范

```markdown
# 设计规范 [version]

- Scope: [absolute project path / pages / artifact]
- Baseline: [branch/worktree + commit or file snapshot]
- Users and primary task: [facts or unknown]
- Devices/windows: [enabled scope or unknown]
- Renderer/navigation/TabBar: [WebView/Skyline; native/custom; evidence]
- Local libraries: [name + installed version + evidence]
- Source snapshot: [source + last checked + applicability]
- Unknowns: [unknown -> limited conclusion/proof layer]

## Rules
| Rule ID | Area | Rule | Type | Applicability | Evidence type | Evidence/source | Inference | Confidence | Acceptance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Structure and states
[Primary/secondary CTA, hierarchy, scroll, navigation, loading/empty/error/result, content extremes]

## Tokens and adapters
[Raw -> semantic -> component -> page exception; units; local library mappings]

## Modes and matrix
[Light/dark, normal/large text, size/OS, renderer, navigation/TabBar]

## Accessibility, privacy, performance
[Applicable rules, states, evidence boundaries, measurements]

## Exceptions and migration
| Exception | Scope | Reason | Owner | Review/exit condition | Approved ID |
| --- | --- | --- | --- | --- | --- |
```

For a blank project, use a draft version and explicit unknowns. Do not imply an existing implementation.

## 2. 审查报告

```markdown
# 审查报告

- Evidence baseline: [path/artifact, branch/worktree, commit/snapshot, runtime environment]
- Audit status: [audited / 无现状证据 / 不适用 + reason]
- Visual intent: [还原模式 / 规范化模式 / 不适用]
- Evidence gaps: [missing fact -> affected conclusion]

## Findings
| Finding ID | Severity | Rule type | Applicability | Confidence | Evidence type | Evidence/source | Inference | Current/difference | Affected instances | Coverage | User impact | Recommendation | Acceptance | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

P0/P1/P2 is impact severity. Cost is separate. If no artifact exists, write “无现状证据” and do not invent findings.

For any family-wide or completion claim, add the coverage ledger below. `Checked/total` counts the named applicable instances; unknown inventory cannot be written as complete coverage.

```markdown
| Component family | Pages/selectors/instances | Variants and states | Environment/text scale | Checked/total | Internal geometry | Optical review | Conflicting newer evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

## 3. 改版清单

```markdown
# 改版清单 [version]

- Absolute project path: [path]
- Branch/worktree: [value]
- Baseline commit or file snapshot: [value]
- Existing uncommitted changes: [scope]
- Approval status: PENDING
- Invalidation: path, branch/worktree, baseline, target-file, item, or scope change requires a new version and approval.

| Checklist ID | Finding ID | Target files/pages | Minimal change | Acceptance | Proof layer | Dependency | Cost | User decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Implementation requires explicit approval of this exact version. Presenting it does not authorize same-turn project-code writes.
```

Every item needs a stable ID, exact target object, measurable acceptance, dependency, cost, and decision. A library trial/migration must name source/target versions, mappings, renderer/base-library risks, rollback, and files.

## Approval record and implementation preflight

```markdown
## Approval record
- Checklist version: [version]
- Approved IDs: [IDs]
- User statement: [verbatim explicit approval]
- Approval turn/time: [record]

## Preflight
| Field | Approved baseline | Current value | Match? | Evidence |
| --- | --- | --- | --- | --- |
| Absolute path | | | | |
| Branch/worktree | | | | |
| Baseline commit | | | | |
| Target-file snapshots | | | | |
| Checklist IDs/scope | | | | |
| Local library/renderer | | | | |
```

Any mismatch invalidates approval. Update the checklist, show the delta, and wait for explicit approval again.

## Post-implementation proof matrix

```markdown
| Layer | State | Environment/command | Acceptance | Evidence or reason |
| --- | --- | --- | --- | --- |
| Static rules | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Build/compile | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Runtime/interaction | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Control internal geometry | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Optical alignment | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Visual comparison | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Multi-size/environment | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Accessibility/elderly | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Privacy/permission | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Performance | PASS/FAIL/NOT RUN/BLOCKED | | | |
| Regression/scope | PASS/FAIL/NOT RUN/BLOCKED | | | |
```

Select exactly one state per row. `NOT RUN` names why the check did not run; `BLOCKED` names the blocker. A `PASS` must name the executed check and evidence that met acceptance. Do not replace this matrix with “all passed”.

The State cell contains only one exact token: `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED`. Put annotations such as “仅静态范围” in Evidence or reason, never in the State cell. Internal geometry does not inherit a static/container-size PASS; optical alignment does not inherit internal geometry. A screenshot mismatch can fail optical alignment but cannot fail runtime/interaction unless an interaction check actually ran. Regression/scope is `NOT RUN` unless a named scope/regression check was executed and its evidence met the stated acceptance. A newer conflicting runtime or visual artifact reopens the affected finding and proof rows.
