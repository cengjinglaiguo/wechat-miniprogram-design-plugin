# Source registry

Last registry check: **2026-07-17**.

The URLs below are official platform documentation or the official upstream repository for the named Mini Program library. The check date confirms that the source was registered and reachable for this Skill version; it does not freeze changing platform behavior or substitute for the project's local package version.

| ID | Source | Official URL | Rule type | Last checked | Applicability/version note | Refresh risk |
| --- | --- | --- | --- | --- | --- | --- |
| WX-01 | WeChat Mini Program design guide | <https://developers.weixin.qq.com/miniprogram/design/> | 官方建议 | 2026-07-17 | Use for native Mini Program design guidance; verify the specific page and current platform behavior before calling a rule mandatory. | Guidance and linked pages may change. |
| WX-02 | DarkMode adaptation | <https://developers.weixin.qq.com/miniprogram/dev/framework/ability/darkmode.html> | 平台强制 | 2026-07-17 | Apply only when the project configuration/base-library and target scope enable the documented capability. | Configuration and capability details may change. |
| WX-03 | Resizable display area | <https://developers.weixin.qq.com/miniprogram/dev/framework/view/resizable.html> | 平台强制 | 2026-07-17 | Apply when `resizable`, iPad/PC/large-screen, or landscape scope is enabled; verify current project config. | Supported environments may change. |
| WX-04 | Skyline introduction | <https://developers.weixin.qq.com/miniprogram/dev/framework/runtime/skyline/introduction.html> | 平台强制 | 2026-07-17 | Check page/app renderer configuration and base-library applicability; do not infer WebView parity. | Renderer support and constraints may change. |
| WX-05 | Accessibility guide | <https://developers.weixin.qq.com/miniprogram/design/accessibility.html> | 官方建议 | 2026-07-17 | Use with the current component semantics, base library, reader, and target user scope. | Guidance/API details may change. |
| WX-06 | Elderly-friendly guide | <https://developers.weixin.qq.com/miniprogram/design/elderly.html> | 官方建议 | 2026-07-17 | Apply to approved elderly/large-text scope and verify real text scaling and reflow. | Guidance may change. |
| WX-07 | Large-screen adaptation guide | <https://developers.weixin.qq.com/miniprogram/design/adapt.html> | 官方建议 | 2026-07-17 | Apply when large-screen, iPad, PC, landscape, or resizable scope is relevant. | Device and adaptation guidance may change. |
| WX-08 | Privacy authorization development guide | <https://developers.weixin.qq.com/miniprogram/dev/framework/user-privacy/PrivacyAuthorize.html> | 平台强制 | 2026-07-17 | Verify current base-library/API, privacy agreement state, and review requirements; not legal advice. | High: API and review process can change. |
| WX-09 | Performance and experience | <https://developers.weixin.qq.com/miniprogram/dev/framework/performance/> | 官方建议 | 2026-07-17 | Use current tooling/project measurements; do not invent universal numeric targets. | Tooling and recommendations may change. |
| LIB-01 | TDesign MiniProgram | <https://github.com/Tencent/tdesign-miniprogram> | 组件库默认 | 2026-07-17 | For current behavior, use the installed package/tag and its release information; repository HEAD is upgrade context only. | Releases and renderer support change. |
| LIB-02 | WeUI WXSS | <https://github.com/Tencent/weui-wxss> | 组件库默认 | 2026-07-17 | Treat as WXSS/style baseline at the locally used revision; do not infer a full component API. | Releases/styles may change. |
| LIB-03 | WeUI MiniProgram | <https://github.com/wechat-miniprogram/weui-miniprogram> | 组件库默认 | 2026-07-17 | Use installed version/release information and distinguish its component role from WeUI WXSS. | Releases and compatibility may change. |
| LIB-04 | Vant Weapp | <https://github.com/youzan/vant-weapp> | 组件库默认 | 2026-07-17 | Use installed version, public variables/APIs, and project overrides; repository HEAD does not prove migration compatibility. | Releases and support may change. |

## Refresh rule

Before using a source for a changing platform mandate, privacy/review behavior, base-library capability, renderer support, or component API, re-open the official source and record the new check date plus applicable project/library version. If live verification is unavailable, retain the last date and label the conclusion “local snapshot, may be stale”; lower confidence as appropriate.

Project-local behavior is established from local package/config/code and runtime evidence. Upstream latest documentation is not a substitute.

Third-party design files, images, fonts, and other assets are linked at their upstream location when needed; they are not bundled in this Skill. Repository licenses and asset terms remain applicable.
