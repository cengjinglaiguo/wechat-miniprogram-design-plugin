# WeChat Mini Program Design Plugin

微信原生小程序设计规范与 UI 审查 Codex Plugin。覆盖 Design Token、WXML/WXSS、Vant Weapp、WeUI、TDesign MiniProgram、截图审查，以及默认采用最优方案的实施与分层验证。

## 安装

要求当前 Codex CLI 支持 `codex plugin` 命令。运行：

```bash
codex plugin marketplace add cengjinglaiguo/wechat-miniprogram-design-plugin --ref v0.1.4
codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin list --marketplace wechat-miniprogram-design-marketplace --json
```

安装结果应包含：

```text
pluginId: wechat-miniprogram-design@wechat-miniprogram-design-marketplace
version: 0.1.4
installed: true
enabled: true
```

## 使用

新建 Codex 任务，直接描述微信小程序设计工作。例如：

```text
请审查这个微信原生小程序结果页的 WXML/WXSS，并输出设计规范、审查报告和版本化改版清单。
```

成功路由时，实际加载身份为：

```text
wechat-miniprogram-design:wechat-miniprogram-design-spec
```

该 Plugin 默认自动推进：目标、范围和成功标准明确时，选择证据最充分、改动最小且可验证的方案直接实施，不制造次选，也不要求形式化确认。只有仍存在会实质改变产品方向、架构、依赖、外部影响或不可逆范围的重大未决事项，且只读检查无法消解时，才给出推荐默认并合并询问一次。

`v0.1.4` 移除普通实施的强制确认门，新增 `AUTO-PROCEED` / `ESCALATED` 决策合同、禁止伪选项，并补上组件迁移时来源库与目标库必须分离的回归门禁。

`v0.1.3` 增加控件内部几何与光学对齐的独立证明层、组件族 `checked/total` 覆盖账本，以及“新运行证据推翻旧 PASS”重开机制。按钮高度、`line-height`、Flex 或单个样本不再能单独证明同类控件全部对齐。

## 更新

安装命令使用固定版本标签；`marketplace upgrade` 只会刷新当前标签，不会自动切换到新标签。升级时显式替换目标版本并重装 Marketplace：

```bash
version="v0.1.4"
codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin marketplace remove wechat-miniprogram-design-marketplace
codex plugin marketplace add cengjinglaiguo/wechat-miniprogram-design-plugin --ref "$version"
codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin list --marketplace wechat-miniprogram-design-marketplace --json
```

## 卸载

```bash
codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin marketplace remove wechat-miniprogram-design-marketplace
```

## 本地验证

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s wechat-miniprogram-design-spec/tests -p 'test_*.py'
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_*.py'
python3 wechat-miniprogram-design-spec/scripts/validate_skill.py wechat-miniprogram-design-spec
python3 scripts/validate_wechat_miniprogram_design_plugin.py
```

本仓库只包含一个 Skill Plugin，不包含 MCP Server、App、Hook、账号授权或后台服务。

## 参考来源与归属

本 Skill 在建立规则分类、组件审查维度和组件库适配边界时，研究并整合了以下开源项目的公开设计思想与组件体系：

- [Vant Weapp](https://github.com/youzan/vant-weapp)
- [TDesign MiniProgram](https://github.com/Tencent/tdesign-miniprogram)
- [WeUI WXSS](https://github.com/Tencent/weui-wxss)
- [WeUI MiniProgram](https://github.com/wechat-miniprogram/weui-miniprogram)

本仓库没有直接复制或打包上述项目的组件源码、图片和品牌资产，也不隶属于微信、腾讯、有赞或 TDesign。具体借鉴范围、许可证与使用边界见 [ATTRIBUTION.md](ATTRIBUTION.md)。

## License

[MIT](LICENSE)
