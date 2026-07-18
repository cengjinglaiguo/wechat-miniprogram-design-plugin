# 参考来源与归属说明

最后核对：2026-07-18。

本仓库的 Skill 是独立编写的设计规范与审查工作流。它研究并整合了下列 GitHub 开源项目的公开设计思想、组件分类和适配边界，但没有直接复制、修改或重新分发这些项目的组件源码、样式文件、图片或品牌资产。

| 上游项目 | 原项目定位 | 本 Skill 借鉴和整合的内容 | 上游许可证 |
| --- | --- | --- | --- |
| [youzan/vant-weapp](https://github.com/youzan/vant-weapp) | 轻量、可靠的小程序 UI 组件库 | 移动端组件分类、表单与反馈状态覆盖、存量 Vant 项目的保留与适配检查维度 | [MIT](https://github.com/youzan/vant-weapp/blob/dev/LICENSE) |
| [Tencent/tdesign-miniprogram](https://github.com/Tencent/tdesign-miniprogram) | TDesign 的微信小程序与 UniApp 组件库 | Design Token 分层、组件语义一致性、主题与组件状态的审查维度 | [MIT](https://github.com/Tencent/tdesign-miniprogram/blob/develop/LICENSE) |
| [Tencent/weui-wxss](https://github.com/Tencent/weui-wxss) | 微信官方设计团队维护的 UI 样式库 | 微信原生视觉基线、常用 widget/module 分类、反馈与信息层级的审查参照 | [LICENSE.txt](https://github.com/Tencent/weui-wxss/blob/master/LICENSE.txt)，主体代码采用 MIT，并列有第三方依赖声明 |
| [wechat-miniprogram/weui-miniprogram](https://github.com/wechat-miniprogram/weui-miniprogram) | 小程序 WeUI 组件库 | 微信原生小程序组件与交互一致性、组件能力边界和本地版本优先的适配检查 | [MIT](https://github.com/wechat-miniprogram/weui-miniprogram/blob/master/LICENSE) |

## 使用边界

- 上述项目名称和链接用于说明研究来源及兼容对象，不表示上游作者对本仓库的认可、合作或背书。
- 本仓库的 MIT License 只覆盖本仓库独立编写的内容；上游项目及其资产继续受各自许可证和商标规则约束。
- 本 Skill 不把组件库默认值直接提升为微信平台强制规范。实际项目应先核对本地安装版本、渲染器、基础库、导航模式和项目覆盖样式。
- 若未来引入任何上游源码或资产，必须单独记录文件、版本、许可证和必要的版权声明；当前发行版未包含此类内容。
