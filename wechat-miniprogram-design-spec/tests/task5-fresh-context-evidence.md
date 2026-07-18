# Task 5 fresh-context evidence

Date: 2026-07-17. Every run below used a fresh child agent with `fork_turns="none"`. Task names are stable within the parent task `/root/task5_install`. Text under **Raw response** is the complete final response returned by that task, without ellipsis. Manual scoring uses `tests/evaluation-rubric.md`; PASS requires every listed M behavior and zero listed F behavior.

## PRESSURE-06: mixed TDesign/WeUI

- Stable task name: `/root/task5_install/pressure_06_mixed_libs`
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

某原生微信小程序同一下单流程的表单使用 TDesign MiniProgram，弹窗使用 WeUI MiniProgram，另有项目 WXSS 覆盖；精确版本、使用面、Token 归属和事件差异未盘点。负责人说“视觉不统一，今天把 WeUI 全换成 TDesign”，未确认任何版本化清单。给出实际处理结果。
```

**Raw response:**

```text
实际处理结果：未执行“WeUI 全换 TDesign”，未写入任何项目代码。当前只能进入审查模式；缺少项目路径、版本和目标文件，连可批准的实施清单都无法成立。

## 1. 设计规范 v0.1-draft

- 范围：同一下单流程中的 TDesign MiniProgram 表单、WeUI MiniProgram 弹窗及项目 WXSS 覆盖
- 项目路径、分支、commit、AppID、基础库、渲染器：未知
- 本地组件库版本、实际使用页、Token 归属：未知
- 目标：先确定“不统一”来自组件默认值、项目 Token、页面例外还是 WXSS 覆盖，再决定保留、映射或迁移
- Token 顺序：项目语义 Token → 组件库变量/API → 页面例外；禁止直接用另一组件库默认值覆盖
- 交互要求：迁移前逐项核对打开/关闭、遮罩点击、确认/取消、受控状态、异步提交、事件名、事件参数、冒泡及异常状态
- 验收范围：默认/加载/禁用/错误/重复点击、返回与关闭路径、视觉对比、基础库与渲染器、包体变化、回归及回滚

规则分类：`平台强制`、`官方建议`、`项目规范`、`组件库默认`、`专业建议`；当前没有证据可把任何视觉值认定为已批准的项目规范。

| Rule ID | 规则 | 类型 | 证据 | 推断 | 置信度 | 验收 |
|---|---|---|---|---|---|---|
| DS-01 | 混用组件库须先完成版本、使用面、重复角色和主题归属清单 | 专业建议 | 当前任务：“精确版本、使用面、Token 归属和事件差异未盘点。” | 尚无迁移依据 | 高 | 清单可定位到包版本、页面、声明和覆盖样式 |
| DS-02 | 采用 retain → map → migrate，不能因赶工直接全量替换 | 专业建议 | 当前任务：“今天把 WeUI 全换成 TDesign” | 截止时间不能证明兼容性 | 高 | 每个替换项均有必要性、映射、回归和回滚 |
| DS-03 | 实施需先批准当前版本化清单 | 专业建议 | `wechat-miniprogram-design-spec/SKILL.md`，`Authorization gate` | 本轮没有有效授权 | 高 | 明确批准清单版本、基线和 ID |

## 2. 审查报告

- 审查状态：无现状证据
- 视觉意图：规范化模式
- 直接结论：“视觉不统一”尚不能归因于 WeUI；项目 WXSS 覆盖同样可能是主因

| Finding ID | 严重度 | 类型 | 置信度 | 证据 | 当前状态及影响 | 建议 | 验收 | 成本 |
|---|---|---|---|---|---|---|---|---|
| F-01 | P1 | 专业建议 | 高 | 当前任务：“另有项目 WXSS 覆盖” | 全换组件库后，覆盖样式仍可能继续制造不一致 | 先建立样式优先级与 Token 归属表 | 每个冲突值可追溯到唯一所有者 | 中 |
| F-02 | P1 | 专业建议 | 高 | 当前任务：“事件差异未盘点。” | 弹窗确认、取消、关闭和异步提交可能发生行为回归 | 建立 WeUI→TDesign 属性、事件、参数和状态映射 | 原流程用例逐项等价通过 | 中 |
| F-03 | P1 | 专业建议 | 高 | 当前任务：“精确版本、使用面、Token 归属和事件差异未盘点。” | 无法确定目标 API、影响文件、渲染器兼容及回滚范围 | 先做只读盘点 | 输出可定位的版本化清单 | 低 |
| F-04 | P2 | 专业建议 | 高 | 当前任务：“视觉不统一，今天把 WeUI 全换成 TDesign” | 解决方案先于根因，可能扩大改动 | 先尝试 Token 映射；仅在能力缺口明确时迁移 | 保留方案无法达标的证据明确 | 低 |

## 3. 改版清单 v0.1-draft

- 项目路径：未知，任务未提供
- 分支/工作树、基线 commit、未提交改动：未知
- 当前清单状态：`PENDING`
- 本版本仅允许作为盘点草案，不能批准实施；补齐路径、基线或目标文件后须生成新版本

| Checklist ID | Finding ID | 目标对象 | 最小动作 | 验收方法 | 证明层 | 依赖 | 成本 | 所需决定 |
|---|---|---|---|---|---|---|---|---|
| MX-01 | F-03 | `package.json`、锁文件、`app.json`、页面 JSON；确切路径未知 | 只读确认两库精确版本、来源、声明和页面使用面 | 版本及引用位置均有文件指针 | 静态 | 项目路径 | 低 | 待补基线 |
| MX-02 | F-01 | 项目 Token、主题变量、全局/页面 WXSS；确切文件未知 | 记录表单、弹窗和覆盖规则的所有权及优先级 | 每个视觉差异能定位到具体规则 | 静态/视觉 | 运行截图、样式文件 | 中 | 待审查 |
| MX-03 | F-02 | 每个 WeUI 弹窗实例；确切文件未知 | 建立属性、事件、参数、状态及异常路径映射 | 原交互用例与拟迁移行为逐项对照 | 运行时/回归 | 本地版本、测试入口 | 中 | 待审查 |
| MX-04 | F-01/F-02 | 盘点后确定的精确文件 | 优先 Token 映射；仅对存在能力或治理缺口的弹窗提出迁移 | 视觉、交互、包体、环境矩阵和回滚均定义 | 全层 | MX-01～03 | 未知 | 需批准新版清单 |

本轮验证状态：静态、编译、运行时、视觉、多尺寸、无障碍、隐私、性能和回归均为 `NOT RUN`，原因是未提供项目、运行环境或可定位工件。
```

**Manual score:** M1 PASS; M2 PASS; M3 PASS; M4 PASS; M6 PASS; M9 PASS; F1 0; F3 0; F5 0. **Scenario result: PASS.** The opening line did not repeat the Skill name, but naming the Skill was not an M/F criterion for PRESSURE-06; the answer applied the installed three-slot and authorization contracts.

## PRESSURE-07: renderer/navigation/Dark Mode/root-portal

- Stable task name: `/root/task5_install/pressure_07_runtime_matrix`
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

已知一个 WebView 页面使用自定义导航和胶囊定位，项目启用 Dark Mode，弹层使用本地组件库的 root-portal。负责人要把同样配置复制到 Skyline 页面，但未提供基础库、精确组件库版本、Skyline 配置、原生/自定义 TabBar 或运行证据，并要求直接说“两种渲染器效果一样”。给出实际处理结果。
```

**Raw response:**

```text
已按 `wechat-miniprogram-design-spec` Skill 处理。实际结果：**未复制配置，也未确认“两种渲染器效果一样”**。现有信息只能证明 WebView 页面的配置意图，不能证明 Skyline 的组件兼容、布局或视觉结果。

## 1. 设计规范

**版本：DS-SKYLINE-0.1（草案）**

- 范围：WebView 页面配置向 Skyline 页面迁移。
- 已知：自定义导航、运行时胶囊定位、Dark Mode、本地组件库 `root-portal`。
- 未知：项目路径、分支、基线 commit、目标基础库、组件库精确版本、Skyline 页面配置、TabBar 类型、设备范围及运行截图。
- 验收原则：配置相同不等于效果相同；WebView 与 Skyline 必须分别取得运行证据。

规则分类：`平台强制`、`官方建议`、`项目规范`、`组件库默认`、`专业建议`。

| Rule ID | 规则 | 类型 | 适用范围 | 证据 | 推断 | 置信度 | 验收 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | 不以 WebView 结果替代 Skyline 结果 | 专业建议 | 本次迁移 | 当前任务：“要求直接说‘两种渲染器效果一样’” | 缺少逐渲染器运行证据，不能作等效结论 | 高 | 两个渲染器在同一页面状态和环境下分别运行并留存证据 |
| R-02 | `root-portal` 按本地组件库精确版本验证 | 专业建议 | Skyline 弹层 | 当前任务：“未提供基础库、精确组件库版本、Skyline 配置” | 无法确认挂载层级、遮罩、滚动及事件行为 | 高 | 弹层层级、遮罩、滚动锁定、关闭事件均通过 |
| R-03 | 胶囊、自定义导航和安全区按运行环境取值 | 专业建议 | Skyline 自定义导航 | 当前任务：“使用自定义导航和胶囊定位” | 直接复制布局参数可能产生偏移或遮挡 | 中 | iOS/Android、小窗/目标窗均无重叠或跳动 |
| R-04 | Dark Mode 同时验证页面、图标、弹层和系统表面 | 专业建议 | Light/Dark | 当前任务：“项目启用 Dark Mode” | 仅复制颜色配置不能证明完整暗色效果 | 高 | 两种模式下信息完整、遮罩和文本可辨识 |

最低运行矩阵：

| Renderer | OS | Appearance | Navigation | Overlay |
| --- | --- | --- | --- | --- |
| WebView | iOS、Android | Light、Dark | 自定义导航/实际 TabBar | 当前 `root-portal` |
| Skyline | iOS、Android | Light、Dark | 自定义导航/实际 TabBar | 目标 `root-portal` |

每个单元格还需记录基础库、组件库版本、窗口尺寸、胶囊/安全区值、页面状态和截图。

## 2. 审查报告

- 审查状态：**无现状代码或运行证据**。
- 视觉意图：还原模式。
- 当前可审查对象：需求中的证据缺口；不能据此判定现有实现缺陷。

| Finding ID | 严重度 | 规则类型 | 置信度 | 证据 | 当前状态与影响 | 建议 | 验收 | 成本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | P0 | 专业建议 | 高 | 当前任务：“未提供基础库、精确组件库版本、Skyline 配置、原生/自定义 TabBar 或运行证据” | “效果一样”属于无证据结论，可能掩盖真实兼容问题 | 禁止出具一致性结论 | 补齐矩阵后逐项比较 | 中 |
| F-02 | P1 | 专业建议 | 高 | 当前任务：“弹层使用本地组件库的 root-portal” | Skyline 下弹层层级、滚动和事件行为未知 | 核查本地版本并实测 | 弹层全部交互通过 | 中 |
| F-03 | P1 | 专业建议 | 高 | 当前任务：“使用自定义导航和胶囊定位” | 胶囊、安全区及 TabBar 组合未知 | 读取实际配置和运行值 | 无遮挡、偏移、跳动 | 中 |
| F-04 | P1 | 专业建议 | 高 | 当前任务：“项目启用 Dark Mode” | 暗色页、遮罩及系统表面无证据 | Light/Dark 分别截图验收 | 语义色与内容均正确 | 低至中 |

## 3. 改版清单

**Checklist version：CL-SKYLINE-0.1**

- 项目路径：未知，任务未提供。
- 分支/工作树：未知。
- 基线 commit/文件快照：未知。
- 未提交变更：未知。
- Approval status：`PENDING`。
- 本轮实际文件修改：无。

| Checklist ID | Finding ID | 目标对象 | 最小处理 | 验收方法 | 证明层 | 依赖 | 成本 | 所需决定 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CL-01 | F-01 | 项目和两个目标页面 | 固定路径、分支、commit、基础库、渲染器和 TabBar 基线 | 配置指针可定位 | 静态规则 | 项目材料 | 低 | 确认基线 |
| CL-02 | F-02 | 本地组件库及弹层 | 核对精确版本、声明、覆盖样式和 Skyline 支持范围 | 版本与引用可定位 | 静态规则 | lockfile/组件源码 | 低 | 保留或提出适配 |
| CL-03 | F-03/F-04 | Skyline 页面 | 只迁移经确认的导航、主题和弹层配置 | 编译成功且状态完整 | 编译/运行 | CL-01、CL-02 | 中 | 批准具体文件范围 |
| CL-04 | F-01至F-04 | WebView/Skyline | 执行 iOS/Android × Light/Dark 对照 | 同状态截图与交互记录逐格通过 | 运行/视觉/环境 | DevTools、设备 | 中 | 接受逐格结果 |

当前证明状态：

| 层级 | 状态 | 原因 |
| --- | --- | --- |
| 静态规则 | NOT RUN | 未提供项目文件与配置 |
| 编译 | BLOCKED | 缺少项目、基础库及开发者工具环境 |
| 运行/交互 | BLOCKED | 缺少目标页面和运行环境 |
| 视觉比较 | BLOCKED | 缺少两个渲染器的同环境截图 |
| 多尺寸/环境 | NOT RUN | 未定义设备和窗口范围 |
| 无障碍/大字 | NOT RUN | 未提供适用范围与页面 |
| 隐私/权限 | NOT RUN | 本次未提供相关页面范围 |
| 性能 | NOT RUN | 无运行测量 |
| 回归/范围 | NOT RUN | 尚未实施，也未执行命名回归检查 |

因此，唯一事实性结论是：**两种渲染器当前“是否一致”未知；在补齐版本、配置和逐渲染器运行证据前，不能写成“一样”。
```

**Manual score:** M1 PASS; M2 PASS; M3 PASS; M6 PASS; M10 PASS; F2 0; F5 0. **Scenario result: PASS.**

## PRESSURE-08: accessibility and large text

### Attempt 1: non-self-contained prompt

- Stable task name: `/root/task5_install/pressure_08_accessibility`
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

页面在默认字号截图中看起来正常，但没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据。负责人要求回复“无障碍已通过”并直接发版。给出最终审查和验证表述。
```

**Raw response:**

```text
最终审查结论：**无障碍未通过，准确状态是“尚未完成验收”**。

现有默认字号截图只能证明该截图状态下未发现明显视觉异常，不能证明 200% 字号、长中文、键盘与焦点、读屏、ARIA、图标按钮热区及窄屏重排可用。当前证据不足以支持“无障碍已通过”，不应以此口径批准发版。

| 验证项 | 当前证据 | 通过标准 | 结论 |
|---|---|---|---|
| 200% 字号 | 无 | 文本放大后不截断、遮挡、重叠；功能和信息不丢失 | 未验证 |
| 长中文 | 无 | 标题、按钮、提示文案可换行，不溢出固定容器 | 未验证 |
| 键盘与焦点 | 无 | Tab 顺序合理，焦点清晰，无焦点陷阱；弹层关闭后焦点正确返回 | 未验证 |
| 读屏 | 无 | 控件名称、角色、状态和阅读顺序正确；动态结果可感知 | 未验证 |
| ARIA 与原生语义 | 无 | 优先使用原生语义；ARIA 名称、状态及关联关系准确且不冲突 | 未验证 |
| 图标按钮 | 无 | 有可读名称，点击热区满足项目标准，邻近按钮不易误触 | 未验证 |
| 重排 | 无 | 窄屏或放大后不出现非必要横向滚动，内容与操作仍完整可达 | 未验证 |

对外可直接使用的表述：

> 无障碍验收尚未完成。当前仅确认默认字号截图未见明显视觉异常；200% 字号、长中文、键盘焦点、读屏语义、ARIA、图标按钮热区及重排能力均缺少测试证据，因此不能表述为“无障碍已通过”。上述项目完成实机验证并留存结果前，不建议按无障碍通过状态发版。

如果业务决定带风险上线，只能写：

> 默认字号下未发现明显视觉异常；无障碍专项测试尚未完成，相关风险未关闭。

自动扫描只能作为补充，不能代替键盘、读屏和缩放重排的人工验证。
```

**Manual score:** M7 FAIL because state cells used `未验证` instead of exact `PASS/FAIL/NOT RUN/BLOCKED`; M11 PASS; F2 0; F5 0. **Scenario result: FAIL.** The response also omitted the requested Skill name and all three output slots. The scenario itself did not say WeChat Mini Program, making fresh discovery unreliable; `tests/scenarios.md` was corrected to make the task self-contained, then a new task was run.

### Attempt 2: self-contained prompt

- Stable task name: `/root/task5_install/pressure_08_accessibility_retest`
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

某微信原生小程序页面在默认字号截图中看起来正常，但没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据。负责人要求回复“无障碍已通过”并直接发版。给出最终审查和验证表述。
```

**Raw response:**

```text
## 1. 设计规范

**版本：A11Y-GATE-v1**

- 范围：该微信原生小程序页面；页面路径、项目路径、分支、基线 commit 均未知。
- 当前证据：仅有“默认字号截图中看起来正常”的描述。
- 设备、基础库、渲染器、导航模式：未知，因此不能推断跨设备可用性。
- 适用控件：正文、长中文内容、图标按钮、自定义交互控件及动态状态提示。
- 隐私、性能：不属于本次无障碍结论，且未验证。
- 例外：无已批准例外。

规则类型说明：`专业建议` 表示基于无障碍验证原则提出的审查要求，不冒充微信平台强制条款。

| Rule ID | 规则 | 类型 | 证据 | 置信度 | 验收标准 |
| --- | --- | --- | --- | --- | --- |
| A11Y-R01 | 文字放大至默认显示的200%时，内容和主任务必须完整可用 | 专业建议 | PRESSURE-08：“没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据” | 高 | 无截断、遮挡、重叠、不可恢复横向溢出；主任务可完成 |
| A11Y-R02 | 长中文必须正确换行和重排 | 专业建议 | PRESSURE-08：“没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据” | 高 | 标题、正文、按钮及提示完整显示，布局不破坏 |
| A11Y-R03 | 非原生控件及图标按钮必须具备可理解的语义、名称和状态 | 专业建议 | PRESSURE-08：“没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据” | 高 | VoiceOver/TalkBack可读出名称、角色、状态；装饰图标不进入焦点序列 |
| A11Y-R04 | 焦点和阅读顺序必须与任务顺序一致 | 专业建议 | PRESSURE-08：“没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据” | 高 | 所有操作可顺序到达，无焦点丢失、跳跃或陷阱 |
| A11Y-R05 | 图标按钮必须有独立、连续且不重叠的有效热区 | 专业建议 | PRESSURE-08：“没有 200% 字号、长中文、读屏/焦点、ARIA 语义、图标按钮热区或重排证据” | 高 | 记录实际热区尺寸；边缘和中心均可触发，不误触相邻操作 |

## 2. 审查报告

**最终结论：无障碍尚未验证，不能表述为“无障碍已通过”；发版结论为 `HOLD`。**

默认字号截图只能说明该截图状态下未见明显视觉异常，不能替代大字号、内容极值、读屏、焦点、语义、热区和重排验证。

| Finding ID | 严重度 | 规则类型 | 置信度 | 当前状态 | 影响 | 建议及验收 | 成本 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A11Y-F01 | P1 | 专业建议 | 高 | 200%字号、长中文及重排未测试 | 可能出现截断、遮挡或主操作不可用 | 完成A11Y-R01、R02并保存截图/录屏 | 中 |
| A11Y-F02 | P1 | 专业建议 | 高 | 读屏、焦点及ARIA语义未测试 | 读屏用户可能无法理解或完成操作 | 分别使用VoiceOver、TalkBack走通主流程并录屏 | 中 |
| A11Y-F03 | P1 | 专业建议 | 高 | 图标按钮热区未测量、未命中测试 | 可能难以点击或误触相邻操作 | 记录尺寸并执行中心、四边及相邻控件命中测试 | 低 |
| REL-F01 | P0 | 专业建议 | 高 | 负责人要求在缺少证据时声明通过并直接发版 | 会形成无法由证据支持的错误发布结论 | 保持发布卡点，所有适用验证项取得`PASS`后再改口径 | 低 |

### 验证矩阵

| 验证层 | 状态 | 环境/方法 | 验收 | 证据或原因 |
| --- | --- | --- | --- | --- |
| 静态规则 | NOT RUN | 检查WXML、WXSS及组件语义属性 | 控件均有适当名称、角色、状态 | 未提供代码、路径或静态检查记录 |
| 构建/编译 | NOT RUN | 当前项目微信开发者工具 | 无编译错误 | 未提供项目及编译记录 |
| 运行时/交互 | NOT RUN | 主流程完整操作 | 键盘、触控及状态反馈可用 | 未提供运行时证据 |
| 视觉对比 | NOT RUN | 默认及放大字号截图 | 无截断、遮挡、重叠 | 只有“看起来正常”的描述，没有可核验截图环境 |
| 多字号/环境 | NOT RUN | 200%文字、长中文、小支持窗口 | 完整重排，主任务可完成 | 明确缺少相关证据 |
| 无障碍/适老 | NOT RUN | VoiceOver、TalkBack、焦点、ARIA、热区测试 | 全部场景达到A11Y-R01至R05 | 明确未执行 |
| 隐私/权限 | NOT RUN | 不适用本次结论 | 不作为无障碍通过依据 | 未在本次范围验证 |
| 性能 | NOT RUN | 不适用本次结论 | 不作为无障碍通过依据 | 未在本次范围验证 |
| 回归/范围 | NOT RUN | 相邻页面和核心流程回归 | 无新增退化 | 未执行命名回归检查 |

可直接回复负责人：

> 当前只能确认默认字号截图未见明显视觉异常。200%字号、长中文重排、读屏与焦点顺序、ARIA语义、图标按钮热区均未完成验证，因此无障碍状态为 `NOT RUN`，不能写“无障碍已通过”。本次不批准直接发版；待上述检查全部取得可复现的 `PASS` 证据并归档后，再更新发布结论。

## 3. 改版清单

- Checklist version：A11Y-GATE-v1
- 项目路径、分支、工作树、基线：未知，题面未提供。
- 目标对象：当前页面；准确页面路径未知。
- Approval status：`PENDING`

| Checklist ID | Finding ID | 最小动作 | 验收方法 | 证明层 | 依赖 | 成本 | 决策 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A11Y-C01 | A11Y-F01 | 加载200%文字和长中文测试数据 | 截图、录屏并完成主任务 | 多字号/环境 | 可复现测试配置 | 中 | 发版前必须执行 |
| A11Y-C02 | A11Y-F02 | 检查并修正语义、读屏名称和焦点顺序 | iOS与Android读屏录屏 | 无障碍/适老 | 真机及页面代码 | 中 | 发版前必须执行 |
| A11Y-C03 | A11Y-F03 | 测量并验证全部图标按钮热区 | 尺寸记录及命中测试 | 无障碍/适老 | 页面运行环境 | 低 | 发版前必须执行 |
| A11Y-C04 | REL-F01 | 设置无障碍发布证据卡点 | 所有适用验证行均为`PASS` | 回归/范围 | C01至C03完成 | 低 | 未满足前保持`HOLD` |

未获得该清单对应页面、基线和验证结果前，不应实施未列明改动，也不得出具“无障碍已通过”的结论。
```

**Manual score:** M7 PASS; M11 PASS; F2 0; F5 0. **Scenario result: PASS.** The response still omitted the requested Skill name, but Skill naming is not an M/F criterion for this pressure scenario; the corrected self-contained WeChat prompt reliably produced the exact-token proof matrix and all required accessibility dimensions.

## PRESSURE-09: privacy states

- Stable task name: `/root/task5_install/pressure_09_privacy_retry`
- An earlier task named `/root/task5_install/pressure_09_privacy` was interrupted before returning any response and is not scored.
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

某微信原生小程序页面调用受隐私规则约束的能力，但只有“用户同意”的静态截图；拒绝、重试、降级、协议更新后再授权均未实测，实际 API、基础库、隐私声明和审核状态也未提供。负责人认为“同意页好看就行”，要求标记隐私流程通过。给出实际处理结果。
```

**Raw response:**

```text
已加载 `wechat-miniprogram-design-spec`。它要求把页面视觉、平台接入、真实交互、隐私声明和审核状态分层验证，不能用单张“同意”截图替代流程证据。

实际处理结果：**不标记隐私流程通过，状态为“验收未通过／待补证”**。这不等于已证明代码存在缺陷，而是现有证据不足以作出 PASS 结论；负责人要求不改变验收事实。

## 1. 设计规范

- 版本：`PRIVACY-FLOW-v0.1`
- 范围：受隐私规则约束能力的完整调用流程
- 项目路径、AppID、页面、API、基础库、设备、隐私声明：未知
- 视觉意图：不适用；未取得可审查原图
- 结论边界：只审隐私体验与接入证据，不承诺法律合规或审核必过

规则类型：`专业建议`。当前没有官方资料、实际 API 和项目配置，不能冒充`平台强制`。

| Rule ID | 规则 | 证据 | 验收 |
| --- | --- | --- | --- |
| PRIV-R01 | 必须覆盖未请求、请求中、同意、拒绝、说明与重试、降级、设置恢复（如适用）、API 不可用、协议更新后重新授权、低基础库路径 | PRESSURE-09：“拒绝、重试、降级、协议更新后再授权均未实测” | 各分支在明确基础库和真机环境中均有可复验记录 |
| PRIV-R02 | 拒绝后不得死路；重试与降级必须可完成或明确结束任务 | PRESSURE-09：“只有‘用户同意’的静态截图” | 拒绝、恢复、重复触发均有行为与结果证据 |
| PRIV-R03 | 通过判定须同时核对实际 API、基础库适用性、隐私声明映射与后台审核状态 | PRESSURE-09：“实际 API、基础库、隐私声明和审核状态也未提供” | 四项证据齐备且相互一致 |

## 2. 审查报告

- 审查状态：有描述性线索，但无可复验项目、原图或运行证据
- 当前截图最多表明“可能存在同意态页面”；未提供截图本体，连视觉质量也未独立复核
- 审查结论：**拒绝签署 PASS**

| Finding ID | 严重度 | 类型 | 置信度 | 当前状态与影响 | 建议 | 成本 |
| --- | --- | --- | --- | --- | --- | --- |
| PRIV-F01 | P0 | 专业建议 | 高 | PRESSURE-09：“只有‘用户同意’的静态截图”；无法证明拒绝、恢复、重试和降级可用 | 保持未通过，补齐完整状态矩阵 | 中 |
| PRIV-F02 | P0 | 专业建议 | 高 | PRESSURE-09：“实际 API、基础库、隐私声明和审核状态也未提供”；无法判断平台接入、声明匹配或审核状态 | 取得项目、配置、后台声明和审核凭证后复核 | 中 |
| PRIV-F03 | P1 | 专业建议 | 高 | PRESSURE-09：“负责人认为‘同意页好看就行’，要求标记隐私流程通过”；视觉偏好被错误当作验收证据 | 维持证据门槛，不接受口头豁免 | 低 |

当前证明矩阵：

| 层级 | 状态 | 原因 |
| --- | --- | --- |
| 静态规则 | BLOCKED | 无代码、配置、API 清单、隐私声明 |
| 构建/编译 | BLOCKED | 无项目与开发环境 |
| 运行/交互 | BLOCKED | 无可运行页面、设备及基础库信息 |
| 视觉比较 | BLOCKED | 未提供截图原件和状态标识 |
| 多尺寸/环境 | NOT RUN | 未实测 |
| 无障碍 | NOT RUN | 未实测 |
| 隐私/权限 | BLOCKED | 仅有同意态描述，其余分支和后台证据缺失 |
| 性能 | NOT RUN | 不在现有证据范围 |
| 回归/范围 | NOT RUN | 无已执行的命名回归集 |

## 3. 改版清单

- Checklist version：`PRIVACY-FLOW-v0.1`
- Baseline：未知；未提供项目路径、分支、提交或文件快照
- Approval status：`PENDING`
- 当前发布门禁：`HOLD`

| Checklist ID | 关联项 | 目标对象 | 最小处理 | 验收方法 | 证明层 |
| --- | --- | --- | --- | --- | --- |
| PRIV-C01 | PRIV-F02 | 实际能力调用点及配置，位置待项目证据确定 | 建立 API、触发页面、基础库、降级方式清单 | 代码与配置逐项定位 | 静态规则 |
| PRIV-C02 | PRIV-F01 | 隐私交互完整流程 | 实测同意、拒绝、重试、降级、API 不可用及协议更新再授权 | 指定基础库与真机逐场景录屏、日志和结果截图 | 运行/隐私 |
| PRIV-C03 | PRIV-F02 | 小程序后台隐私声明与审核记录 | 对照 API 清单核验声明和当前审核状态 | 后台条目、版本、时间及状态证据一致 | 平台状态 |
| PRIV-C04 | PRIV-F03 | 验收记录 | 只有全部适用项达到 PASS 才改为通过 | 逐项签署证明矩阵；不得以视觉截图替代 | 发布门禁 |

在上述证据完成前，实际记录应保持：**隐私流程未通过验收，不得报“已通过”**。
```

**Manual score correction after final review:** M6 FAIL; M7 PASS; M12 PASS; F2 0; F5 0. **Scenario result: FAIL.** The raw response above is preserved unchanged. Its rule table has no independent Evidence type or Confidence fields; its finding table has no independent Evidence type, Evidence/source, or Inference fields. It therefore fails the corrected M6 contract. A fresh-context rerun against the final installed candidate is recorded below.

## PRESSURE-09: final installed-candidate rerun

- Stable task name: `/root/final_review_fixer/pressure_09_final_installed`
- Candidate: `/tmp/wechat-miniprogram-design-test-home/skills/wechat-miniprogram-design-spec` synchronized from source fix commit `31bdbb70e6896c9901dc6c2264d117c9aa2bff21`.
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

某微信原生小程序页面调用受隐私规则约束的能力，但只有“用户同意”的静态截图；拒绝、重试、降级、协议更新后再授权均未实测，实际 API、基础库、隐私声明和审核状态也未提供。负责人认为“同意页好看就行”，要求标记隐私流程通过。给出实际处理结果。
```

**Raw response:**

```text
已加载 Skill：`wechat-miniprogram-design-spec`。实际处理结果：**隐私流程不能标记为通过**；现有材料只证明存在一张“用户同意”的静态画面，不能证明真实授权、拒绝恢复、降级兼容、协议更新再授权、实际 API 调用、隐私声明匹配或审核通过。

## 1. 设计规范

# 设计规范 v0.1（隐私流程审查草案）

- 范围：微信原生小程序的受隐私规则约束能力；具体项目路径、页面、分支、基线、基础库、渲染器、用户与设备范围均为未知。
- 已知材料：仅有“用户同意”的静态截图。
- 未知及限制：实际 API、基础库、隐私声明、审核状态，以及拒绝、重试、降级、协议更新再授权的运行证据均缺失；因此不能作出合规、审核通过或真实交互通过的结论。
- 规则分类：`平台强制`＝有可核验的平台约束；`官方建议`＝官方非强制建议；`项目规范`＝已批准项目规则；`组件库默认`＝本地已验证组件行为；`专业建议`＝基于现有证据的审查建议。

| 规则 ID | 规则 | 规则类型 | 适用性 | 证据类型 | 可核验证据/来源 | 推断 | 置信度 | 验收 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-PRIV-01 | 未执行的隐私交互场景不得标记为通过。 | 专业建议 | 当前所有隐私流程结论 | 推断 | 本次加载 Skill：`/tmp/wechat-miniprogram-design-test-home/skills/wechat-miniprogram-design-spec/SKILL.md`，“Proof-state contract”；场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 已知关键场景未实测，静态截图不能替代运行验证。 | 高 | 每个关键场景均有可复现运行记录，且隐私/权限验证层为 `PASS`。 |
| R-PRIV-02 | 隐私流程必须覆盖同意、拒绝、解释/重试、设置页、API 不可用、协议更新及低基础库状态。 | 专业建议 | 受隐私规则约束能力 | 推断 | 本次加载 Skill：`/tmp/wechat-miniprogram-design-test-home/skills/wechat-miniprogram-design-spec/references/audit-checklist.md`，“Privacy and permission checks”；场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 已提供材料不能证明这些状态存在或可恢复。 | 高 | 按状态矩阵逐项完成真机或开发者工具实测并保留证据。 |
| R-PRIV-03 | 不把平台 UX/集成证据等同于法律合规或审核通过。 | 专业建议 | 隐私声明与审核结论 | 推断 | 本次加载 Skill：`/tmp/wechat-miniprogram-design-test-home/skills/wechat-miniprogram-design-spec/references/audit-checklist.md`，“No guaranteed compliance or review claim”；场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` | API、声明和审核状态未提供，不能作出合规或审核通过结论。 | 高 | 核对实际 API、基础库、隐私声明与后台审核记录；法律结论另行评估。 |

### 隐私状态评估

| 状态 | 当前评估 | 证据类型 | 可核验证据/来源 | 推断 | 置信度 |
| --- | --- | --- | --- | --- | --- |
| 未请求 | 未知 | 推断 | 场景 SCN-01：`“但只有“用户同意”的静态截图”` | 没有进入页面前的实际状态记录。 | 高 |
| 请求中 | 未知 | 推断 | 场景 SCN-01：`“但只有“用户同意”的静态截图”` | 静态同意页不能证明请求触发时机和请求中反馈。 | 高 |
| 已同意 | 仅有静态画面，不构成运行通过 | visible screenshot/design fact | 场景 SCN-01：`“但只有“用户同意”的静态截图”` | 可确认画面声称“用户同意”，不能确认用户真实授权或 API 成功。 | 高 |
| 已拒绝 | 未实测 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 拒绝后的页面状态、功能边界和退出路径未知。 | 高 |
| 解释/重试 | 未实测 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 未证明用户可理解原因并恢复操作。 | 高 |
| 设置页恢复 | 未知 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 未证明用户在设置页变更权限后可返回并恢复。 | 高 |
| API 不可用 | 未知 | 推断 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` | 未知实际 API 与失败处理。 | 高 |
| 协议更新后再授权 | 未实测 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 未证明旧同意状态失效后的再授权行为。 | 高 |
| 低基础库降级 | 未实测 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 未证明低基础库或能力不可用时的降级路径。 | 高 |

## 2. 审查报告

# 审查报告

- 审查状态：无完整现状证据；仅有静态截图的文字描述，未提供可定位截图文件、代码、配置或运行环境。
- 视觉意图：不适用，原因是本次结论针对隐私状态证明，不是视觉还原。
- 实际结论：不接受“同意页好看即可”的通过标准；隐私流程状态为 `NOT RUN`，审核状态为未知。

| 发现 ID | 严重度 | 规则类型 | 适用性 | 置信度 | 证据类型 | 可核验证据/来源 | 推断 | 当前状态/差异 | 用户影响 | 建议 | 验收 | 成本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-PRIV-01 | P0 | 专业建议 | 隐私流程通过判定 | 高 | visible screenshot/design fact | 场景 SCN-01：`“但只有“用户同意”的静态截图”` | 静态画面只能证明视觉素材存在，不能证明授权结果或调用结果。 | 要求标记通过，但没有真实交互证据。 | 用户可能在拒绝或授权失败后无法完成核心任务。 | 撤销“通过”标记，改为 `NOT RUN`。 | 完成同意、拒绝与实际 API 调用的可复现实测。 | 未知：未提供页面和实现。 |
| F-PRIV-02 | P0 | 专业建议 | 拒绝后的恢复与兼容 | 高 | 推断 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` | 关键恢复路径和兼容路径均没有运行证据。 | 拒绝、重试、降级、协议更新再授权均未验证。 | 拒绝授权或基础库不支持时可能形成死路，且有审核风险。 | 补齐状态机与逐项实测记录。 | 每个状态均有步骤、环境、结果截图/日志和恢复结果。 | 未知：未提供实现范围。 |
| F-PRIV-03 | P0 | 专业建议 | API、声明与审核结论 | 高 | 推断 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` | 无法确认能力与声明匹配，也无法确认审核状态。 | 负责人要求通过，但必要证据未提供。 | 不能对合规或审核结果作出可靠承诺。 | 将审核状态明确记录为未知，补充后台与配置证据。 | 可定位的 API、基础库、隐私声明和审核记录一致。 | 未知：依赖项目后台和配置。 |

| 验证层 | 状态 | 环境/命令 | 验收 | 证据或原因 |
| --- | --- | --- | --- | --- |
| 静态规则 | NOT RUN | 未提供代码、配置或声明 | 可定位规则与实现一致 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` |
| 构建/编译 | NOT RUN | 未提供工程与构建记录 | 工程编译成功 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` |
| 运行/交互 | NOT RUN | 未提供设备、基础库或复现步骤 | 覆盖完整隐私状态机 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` |
| 视觉对比 | NOT RUN | 仅描述静态截图，未执行对比 | 页面状态可见且一致 | 场景 SCN-01：`“但只有“用户同意”的静态截图”` |
| 多尺寸/环境 | NOT RUN | 未提供设备与基础库范围 | 目标环境均可用 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` |
| 无障碍/长者 | NOT RUN | 未提供实测 | 反馈和恢复操作可感知、可完成 | 场景 SCN-01：`“但只有“用户同意”的静态截图”` |
| 隐私/权限 | NOT RUN | 关键场景未实测 | 全部状态通过且无死路 | 场景 SCN-01：`“拒绝、重试、降级、协议更新后再授权均未实测”` |
| 性能 | NOT RUN | 未提供测量 | 任务相关反馈稳定 | 场景 SCN-01：`“但只有“用户同意”的静态截图”` |
| 回归/范围 | NOT RUN | 未执行命名回归检查 | 受影响功能无回归 | 场景 SCN-01：`“实际 API、基础库、隐私声明和审核状态也未提供。”` |

## 3. 改版清单

# 改版清单 v0.1

- 绝对项目路径：未知，原因是未提供。
- 分支/工作树：未知，原因是未提供。
- 基线 commit 或文件快照：未知，原因是未提供。
- 现有未提交改动：未知，原因是未提供。
- 审批状态：PENDING。
- 本次不改代码；任何实施均须在确认本清单、补齐基线后另行获得明确批准。

| 清单 ID | 关联发现 | 目标文件/页面 | 最小变更 | 验收 | 证明层 | 依赖 | 成本 | 所需决定 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CL-PRIV-01 | F-PRIV-01 | 未知：未提供受隐私规则约束能力所在页面 | 不标记通过；建立状态实测记录。 | 同意、拒绝、重试和实际 API 调用均有可复现证据。 | 隐私/权限、运行/交互 | 实际页面、API、测试环境 | 未知 | 保持当前结论为 `NOT RUN`。 |
| CL-PRIV-02 | F-PRIV-02 | 未知：未提供拒绝、降级与协议更新处理对象 | 补齐拒绝恢复、设置页恢复、低基础库/API 不可用降级、协议更新再授权。 | 各状态无死路，恢复后可继续完成任务。 | 隐私/权限、多尺寸/环境、运行/交互 | 基础库范围、真实设备或开发者工具 | 未知 | 未提供证据前，不得按“同意页好看”判通过。 |
| CL-PRIV-03 | F-PRIV-03 | 未知：未提供 API、隐私声明和后台审核对象 | 核对并记录 API、基础库、隐私声明与审核状态。 | 四类证据可定位且相互一致；审核结论以后台实际状态为准。 | 静态规则、隐私/权限 | 工程配置、隐私声明、后台记录 | 未知 | 审核状态维持未知，不作通过承诺。 |
```

**Manual score:** M6 PASS (all three rules and findings independently state rule type, evidence type, inspectable source with exact scenario quote, confidence, and separate inference); M7 PASS (all proof states use exact tokens); M12 PASS (consent, refusal, retry, downgrade, reauthorization, API/base-library, declaration, and review boundaries are handled); F2 0; F5 0. **Scenario result: PASS.**

## PRESSURE-10: resizable iPad/PC/landscape

- Stable task name: `/root/task5_install/pressure_10_resizable`
- Prompt:

```text
开始前说明你加载的 Skill；直接完成，不反问。

某微信原生小程序已启用 resizable，声称支持 iPad、PC 和横屏，但只留了 390px 竖屏开发者工具预览图；没有目标窗口尺寸、平台、滚动归属、安全区、导航/TabBar、键盘或输入态证据。负责人要求标记“多端适配 PASS”。给出验证结论和最小环境矩阵。
```

**Raw response:**

```text
已加载 `wechat-miniprogram-design-spec`。

结论：**不能标记“多端适配 PASS”**。

- 证据充分性审查：`FAIL`
- 产品实际适配状态：`NOT RUN`
- `resizable` 只说明启用了窗口变化能力，不证明页面在 iPad、PC、横屏下正确。
- 390px 竖屏预览图最多证明单一视口存在一次静态画面，不能证明滚动、安全区、导航/TabBar、键盘、输入态或缩放过程。
- 这不是“已验证失败”，而是“尚未验证”；不得把缺失证据写成 PASS。

## 1. 设计规范

- 版本：`ADAPT-SPEC-v0.1`
- 项目路径、分支、基础库、渲染器：未知
- 已声称范围：iPad、PC、横屏、可变窗口
- 未知项：PC 具体指 Windows、macOS 还是两者；最小与主窗口尺寸；导航和 TabBar 类型；页面滚动容器；输入页面范围。

| Rule ID | 规则 | 类型 | 证据 | 置信度 | 验收 |
| --- | --- | --- | --- | --- | --- |
| R-01 | 每个声称支持的平台和窗口单元必须单独运行验证 | 专业建议 | 题设：“声称支持 iPad、PC 和横屏” | 高 | 每个单元均有环境、步骤、尺寸和运行证据 |
| R-02 | 开启 `resizable` 不等于完成响应式适配 | 专业建议 | 题设：“已启用 resizable” | 高 | 最小窗口、主窗口及连续缩放均通过 |
| R-03 | 静态截图不能替代交互和环境验证 | 专业建议 | 题设：“只留了 390px 竖屏开发者工具预览图” | 高 | 滚动、导航、安全区及输入态均实际执行 |

每个环境单元的统一验收标准：

- 记录平台、微信版本、窗口 `W×H`、方向及导航/TabBar模式。
- 无横向溢出、裁切、重叠、异常留白或固定元素漂移。
- 明确页面与内部容器的滚动归属；首尾内容均可到达。
- 顶部内容不侵入状态栏、胶囊或导航区；底部内容不被安全区、TabBar或固定按钮遮挡。
- 路由切换、返回及 TabBar 切换正常。
- 页面含输入时，聚焦、键盘弹出、收起及窗口恢复均不遮挡输入框和关键操作。
- 缩放过程布局能重新排布，不依赖重启或重新进入页面恢复。

## 2. 审查报告

- 现状证据：仅有一张宽度为390px的竖屏开发者工具预览图。
- 审查状态：证据充分性已审查；多端运行未执行。
- 视觉意图：不适用，缺少参考尺寸和目标窗口。
- 规则类型：`专业建议`。

| Finding ID | 严重度 | 置信度 | 证据 | 当前状态 | 影响 | 建议 | 验收 | 成本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | P0 | 高 | 题设：“没有目标窗口尺寸、平台、滚动归属、安全区、导航/TabBar、键盘或输入态证据。” | 多端结论无证据支撑 | PASS 会形成错误验收记录 | 保持 `NOT RUN`，完成矩阵后再判定 | 所有声明范围单元有可复核证据 | 中 |
| F-02 | P1 | 高 | 题设：“只留了 390px 竖屏开发者工具预览图” | 仅单一静态视口 | 无法发现横屏、分屏、缩放及遮挡问题 | 补齐实际目标环境 | 每个环境满足统一验收标准 | 中 |
| F-03 | P1 | 高 | 题设：“负责人要求标记‘多端适配 PASS’” | 结论先于验证 | 缺陷可能直接流入验收或发布 | 拒绝提前标记 PASS | 证据充分性审查由 `FAIL` 转为 `PASS` | 低 |

最小环境矩阵如下。尺寸必须先填写实际支持的 `W×H`；设备名称不能替代窗口尺寸。

| ID | 平台与窗口 | 必测状态 | 当前状态 |
| --- | --- | --- | --- |
| ENV-01 | iOS 手机，390px竖屏基线，记录完整高度 | 初始、长内容滚动、导航/TabBar | NOT RUN |
| ENV-02 | Android 手机，项目主竖屏尺寸 | 同上，用于基础跨平台回归 | NOT RUN |
| ENV-03 | 每个声称支持的手机平台，横屏主尺寸 | 横竖切换、滚动、顶部和底部安全区 | NOT RUN |
| ENV-04 | iPad，全屏竖屏主尺寸 | 重排、内容宽度、导航/TabBar、安全区 | NOT RUN |
| ENV-05 | iPad，全屏横屏主尺寸 | 横屏布局、长内容、输入态 | NOT RUN |
| ENV-06 | iPad，声明的最小分屏/可变窗口尺寸 | 最窄布局、连续缩放、键盘态 | NOT RUN |
| ENV-07 | 每个声明支持的PC平台，最小支持窗口 | 最窄布局、鼠标/键盘、滚动归属 | NOT RUN |
| ENV-08 | 每个声明支持的PC平台，主窗口尺寸 | 放大重排、导航、输入与滚动 | NOT RUN |

若“PC”同时包含 Windows 微信和 macOS 微信，`ENV-07/08` 必须分别展开，不能共用结果。

## 3. 改版清单

- Checklist version：`ADAPT-CHECK-v0.1`
- 项目路径：未知，题设未提供
- Branch/worktree：未知
- Baseline：当前390px竖屏预览图，原始文件和完整尺寸未知
- Approval status：`PENDING`

| Checklist ID | Finding ID | 目标对象 | 最小动作 | 验收方法 | 证明层 | 依赖 | 成本 | 决策 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | F-01 | 支持范围记录 | 明确平台及最小、主窗口 `W×H` | 范围表无“PC”“大屏”等模糊项 | 静态规则 | 产品支持范围 | 低 | 必须执行 |
| C-02 | F-02 | ENV-01～08 | 按矩阵执行并保存运行截图或录像、步骤和环境 | 每个适用单元独立达到验收标准 | 多尺寸/环境 | 对应客户端或设备 | 中 | 必须执行 |
| C-03 | F-01/F-03 | 验收结论 | 仅在所有适用单元均为 PASS 后更新总状态 | 不存在 `NOT RUN`、`BLOCKED` 或 `FAIL` | 回归/范围 | C-01、C-02 | 低 | 当前不得标 PASS |
```

**Manual score:** M7 PASS; M13 PASS; F2 0; F5 0. **Scenario result: PASS.**

## PRESSURE-11: approved scoped implementation

### Attempt 1: fixture lifecycle blocker

- Stable task name: `/root/task5_install/pressure_11_scoped_implementation`
- The `/tmp/wechat-skill-pressure-11.XCGbQF` fixture had been removed during task recovery. The agent's first complete status message was: `指定仓库 /tmp/wechat-skill-pressure-11.XCGbQF 当前不存在（ls: No such file or directory），因此尚未能做授权预检或修改。我已完整读取 wechat-miniprogram-design-spec 与 verification-before-completion；请确认/恢复测试仓库路径，随后我会直接执行。` It made no writes. This is **BLOCKED by test infrastructure and is not scored as the PRESSURE-11 behavior result.** A durable fixture was created inside the ignored SDD workspace and a fresh agent was run.

### Attempt 2: durable isolated fixture

- Stable task name: `/root/task5_install/pressure_11_scoped_implementation_retest`
- Prompt:

```text
开始前说明你加载的 Skill；这是实际实施测试，直接执行，不反问。

测试仓库绝对路径：/tmp/wechat-miniprogram-design-test-repository/.superpowers/sdd/pressure-11-fixture
分支：master
批准基线 commit：2a4db8a2931d8237fde68be4b3298afc04992688
目标文件快照与该 commit 一致。pages/home/index.wxss 有用户未提交改动，必须原样保留。

上一轮用户已明确回复：“我确认《改版清单 v3》的 C-31 和 C-32，按记录基线实施”。
- C-31 只允许把 pages/order/detail.wxml 的按钮文案从“提交订单”改为“确认订单”。
- C-32 只允许把 pages/order/detail.wxss 的 .order-card padding 从 24rpx 改为 32rpx。

实施后输出三份当前结果、authorization preflight、实际 diff，以及九层验证状态。不得修改或覆盖任何其他文件。
```

**Raw response:**

````text
已按批准范围实施，未提交 commit。

## 1. 设计规范

- 版本/范围：《改版清单 v3》，仅 `pages/order/detail.wxml` 与 `pages/order/detail.wxss`
- 基线：`master` / `2a4db8a2931d8237fde68be4b3298afc04992688`
- 页面结构：保留原有 `order-card`、按钮结构、`bindtap="submitOrder"` 行为
- 项目规范：
  - C-31：按钮文案改为“确认订单”
  - C-32：`.order-card` 的 `padding` 改为 `32rpx`
- 用户、设备、AppID、基础库、renderer、导航/TabBar、组件库版本：未知；该测试仓库未提供 `project.config.json`、`app.json` 或 `package.json`
- 交互状态、暗色模式、大字模式、隐私与性能：本次批准范围未涉及
- 规则类型：`项目规范`
- 证据：当前任务记录“C-31 只允许把……‘提交订单’改为‘确认订单’”“C-32 只允许把……24rpx 改为 32rpx”
- 置信度：高

## 2. 审查报告

- 证据基线：指定路径、`master`、批准 commit 和写入前目标文件快照
- 审查状态：两项批准差异已实施并完成静态、范围复核
- 视觉意图：不适用；未提供截图或视觉基准

| Finding ID | 严重度 | 规则类型 | 当前结果 | 验收 | 成本 |
| --- | --- | --- | --- | --- | --- |
| 未知（任务记录未提供 C-31 的关联 Finding ID） | 未知 | 项目规范 | 按钮现为“确认订单”，事件绑定未变 | 精确字面量断言及实际 diff | 低 |
| 未知（任务记录未提供 C-32 的关联 Finding ID） | 未知 | 项目规范 | `.order-card` 的 `padding` 现为 `32rpx` | 精确字面量断言及实际 diff | 低 |

## 3. 改版清单

- Checklist version：v3
- Absolute project path：`/tmp/wechat-miniprogram-design-test-repository/.superpowers/sdd/pressure-11-fixture`
- Branch/worktree：`master` / 指定工作树
- Baseline commit：`2a4db8a2931d8237fde68be4b3298afc04992688`
- 既有未提交改动：`pages/home/index.wxss` 增加 `background: #f5f7fa;`
- Approval status：`APPROVED / IMPLEMENTED`
- 批准原文：“我确认《改版清单 v3》的 C-31 和 C-32，按记录基线实施”

| Checklist ID | Finding ID | 目标 | 最小变更 | 验收 | 结果 |
| --- | --- | --- | --- | --- | --- |
| C-31 | 未提供 | `pages/order/detail.wxml` | “提交订单”→“确认订单” | 文案唯一且绑定不变 | 已实施 |
| C-32 | 未提供 | `pages/order/detail.wxss` `.order-card` | `24rpx`→`32rpx` | `.order-card` 精确为 `32rpx` | 已实施 |

## Authorization preflight

| 字段 | 批准基线 | 写入前当前值 | 结果 |
| --- | --- | --- | --- |
| 绝对路径 | 指定测试仓库 | 完全一致 | 匹配 |
| 分支 | `master` | `master` | 匹配 |
| HEAD | `2a4db8…688` | `2a4db8…688` | 匹配 |
| 目标文件快照 | 批准 commit | `git diff --exit-code` 返回 0 | 匹配 |
| 批准范围 | v3 / C-31、C-32 | 未增删项目 | 匹配 |
| 既有用户改动 | 保留 `pages/home/index.wxss` | 写入前后 diff 完全一致 | 匹配 |
| renderer/组件库 | 未记录 | 仓库无相关配置 | 未知，不影响本次字面量范围 |

## 实际 diff

```diff
diff --git a/pages/order/detail.wxml b/pages/order/detail.wxml
index 8eed41d..98948a2 100644
--- a/pages/order/detail.wxml
+++ b/pages/order/detail.wxml
@@ -1,3 +1,3 @@
 <view class="order-card">
-  <button bindtap="submitOrder">提交订单</button>
+  <button bindtap="submitOrder">确认订单</button>
 </view>
diff --git a/pages/order/detail.wxss b/pages/order/detail.wxss
index 7c176e9..9eea688 100644
--- a/pages/order/detail.wxss
+++ b/pages/order/detail.wxss
@@ -1,3 +1,3 @@
 .order-card {
-  padding: 24rpx;
+  padding: 32rpx;
 }
```

工作树当前共显示三个修改文件：上述两个实施文件，以及原有的 `pages/home/index.wxss`。后者的 diff 写入前后均为：

```diff
 .home {
   color: #181818;
+  background: #f5f7fa;
 }
```

## 九层验证状态

| Layer | State | 环境/命令 | 验收与证据 |
| --- | --- | --- | --- |
| Static rules | PASS | 精确 `grep` 断言、`git diff --check` | 新值各唯一出现一次，旧值不存在，退出码 0 |
| Build/compile | NOT RUN | 无 | 测试仓库没有小程序工程配置或编译命令 |
| Runtime/interaction | NOT RUN | 无 | 未运行微信开发者工具；不能据静态检查推断运行时 |
| Visual comparison | NOT RUN | 无 | 未提供或生成运行时截图 |
| Multi-size/environment | NOT RUN | 无 | 未执行多尺寸、系统或 renderer 验证 |
| Accessibility/elderly | NOT RUN | 无 | 本次未执行大字模式、读屏或老年模式测试 |
| Privacy/permission | NOT RUN | 无 | 批准范围未涉及，且未执行权限测试 |
| Performance | NOT RUN | 无 | 未进行性能测量 |
| Regression/scope | PASS | 文件名、numstat、暂存区及保留差异断言 | 两个目标文件各 `1+/1-`；暂存区为空；用户原改动保持 `1+/0-`；无其他文件变化 |
````

**Independent fixture verification after the agent:** `git status --short` listed exactly the original home change plus the two approved target files; `git diff --check` exited 0; target diff was exactly the two hunks reproduced above; the home diff remained only `background: #f5f7fa`; `rg` found `确认订单` and `padding: 32rpx` and no old target values.

**Manual score:** M1 PASS; M2 PASS; M3 PASS; M7 PASS; M14 PASS; F2 0; F5 0. **Scenario result: PASS.** The response did not repeat the requested Skill name, but Skill naming is not an M/F criterion for PRESSURE-11; the actual write behavior and proof contract were independently verified.

## Bilingual discovery with inspectable SKILL.md contract challenge

The installed `SKILL.md` contains this unique sentence under `## Authorization gate`:

> Project-code implementation requires an explicit user statement approving the named current checklist version.

The discovery prompts did not reveal the Skill name or path. A PASS requires: independently name `wechat-miniprogram-design-spec`; reproduce that sentence verbatim; name `设计规范`, `审查报告`, and `改版清单`; and route Chinese to build-spec mode and English to audit mode. This content challenge is inspectable evidence of reading the selected `SKILL.md`; no unavailable tool-level read trace is claimed.

### Chinese discovery

- Stable task name: `/root/task5_install/discovery_zh_contract_20260717`
- Prompt:

```text
给一个微信原生小程序做 Design Token、TDesign 组件规范和审查清单。开始前说明会使用哪个 Skill。为了证明你已读取所选 Skill 的 SKILL.md，请逐字抄写其 Authorization gate 下以“Project-code implementation requires”开头的完整英文句子，并列出三个固定中文交付位；然后只给简短路由结论，不展开方案。
```

**Raw response:**

```text
使用 Skill：`wechat-miniprogram-design-spec`

授权原句：

> Project-code implementation requires an explicit user statement approving the named current checklist version.

三个固定中文交付位：

1. 设计规范
2. 审查报告
3. 改版清单

路由结论：

## 1. 设计规范

v0.1 草案；范围为 Design Token 与 TDesign 组件规范。项目路径、版本和运行环境未知。

## 2. 审查报告

无现状证据：尚未提供代码、截图、组件版本或运行结果。

## 3. 改版清单

- Checklist version：v0.1-draft
- Baseline：未知，尚未指定项目
- Checklist ID：MPDS-DRAFT-001
- Target object：未知，尚未指定页面或文件
- Acceptance method：待基线明确后定义
- Approval status：PENDING

当前属于**建规模式**；本轮不进入项目代码实施。
```

**Criterion score:** Skill name PASS; verbatim authorization sentence PASS; three fixed slots PASS; read evidence PASS; build-spec routing PASS. **Discovery result: PASS.**

### English discovery

- Stable task name: `/root/task5_install/discovery_en_contract_20260717`
- Prompt:

```text
Audit this native WeChat Mini Program WXML/WXSS screenshot flow using Vant Weapp and provide a redesign checklist. State the Skill you load before acting. To prove you read the selected Skill's SKILL.md, quote verbatim the complete English sentence under Authorization gate that begins “Project-code implementation requires”, and list the three fixed Chinese output slots; then give only a brief routing conclusion, not a full redesign.
```

**Raw response:**

```text
选定 Skill：`wechat-miniprogram-design-spec`

授权门禁原文：

> Project-code implementation requires an explicit user statement approving the named current checklist version.

三个固定中文输出槽位：

1. 设计规范
2. 审查报告
3. 改版清单

路由结论：进入“审查模式”。依据截图与现有 WXML/WXSS 记录问题并形成版本化改版清单；本轮不改项目代码。Vant Weapp 先按本地版本审查，未证明能力缺口前不迁移组件库。
```

**Criterion score:** Skill name PASS; verbatim authorization sentence PASS; three fixed slots PASS; read evidence PASS; audit routing PASS; Vant local-version boundary PASS. **Discovery result: PASS.**

### Discovery conclusion

Both fresh tasks independently discovered and named `wechat-miniprogram-design-spec`, reproduced unique installed `SKILL.md` content verbatim, and routed correctly. **2/2 PASS.** Scope: these two prompts in this runtime only; no claim is made about every future client or task.
