# 微信小程序设计规范 Plugin

本 Plugin 只分发 `wechat-miniprogram-design-spec` Skill，用于微信原生小程序设计规范、UI 审查、明确面向小程序的 HTML/CSS 原型、版本化改版清单和默认采用最优方案的 WXML/WXSS 实施。

## 内容边界

- Plugin：`wechat-miniprogram-design@0.1.4`
- Marketplace：`wechat-miniprogram-design-marketplace`
- 人工编辑入口：仓库根目录 `wechat-miniprogram-design-spec/`
- Plugin 镜像：`plugins/wechat-miniprogram-design/skills/wechat-miniprogram-design-spec/`
- 单一运行时入口：Plugin cache 中的 `wechat-miniprogram-design:wechat-miniprogram-design-spec`。
- 冲突路径：当前用户目录下的 `.codex/skills/wechat-miniprogram-design-spec/` 必须不存在；同名个人 Skill 会使路由来源变得不可确定。
- 不包含 MCP、App、Hook、连接器或后台服务。

## 安装

在仓库根目录运行：

```bash
set -e
repo_root="$(pwd -P)"
personal_skill="$(python3 -c 'from pathlib import Path; print(Path.home() / ".codex/skills/wechat-miniprogram-design-spec")')"
test ! -e "$personal_skill"
python3 scripts/sync_wechat_miniprogram_design_plugin.py
python3 scripts/validate_wechat_miniprogram_design_plugin.py
marketplaces_json="$(codex plugin marketplace list --json)"
python3 -c 'import json, sys; expected = sys.argv[2]; matches = [item for item in json.loads(sys.argv[1]).get("marketplaces", []) if item.get("name") == "wechat-miniprogram-design-marketplace"]; assert all(item.get("marketplaceSource", {}).get("source") == expected for item in matches), "同名 Marketplace 指向其他路径，停止"' "$marketplaces_json" "$repo_root"
marketplace_action="$(python3 -c 'import json, sys; matches = [item for item in json.loads(sys.argv[1]).get("marketplaces", []) if item.get("name") == "wechat-miniprogram-design-marketplace"]; print("add" if not matches else "reuse")' "$marketplaces_json")"
if [ "$marketplace_action" = "add" ]; then
  codex plugin marketplace add "$repo_root"
fi
codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin list --marketplace wechat-miniprogram-design-marketplace --json
```

preflight 在所有 `add` 前运行：同名个人 Skill 存在时停止；同名 Marketplace 缺失时添加；同路径时复用；异路径时停止并核对，不删除其他来源。

同步脚本先校验仓库源 Skill 与个人路由冲突，然后只更新 Plugin 镜像这一个固定目标。Plugin 镜像通过严格校验后才报告成功；替换或最终校验失败时恢复旧镜像。旧目标已恢复但 staging 清理失败、原目标不存在且新目标无法删除时均返回非零诊断；旧 backup 仍然存在时才报告其确切路径。

若存在历史个人副本，先将它移到 `.codex/skills` 之外的可恢复备份目录，不要删除。恢复时必须先停用 Plugin，否则会重新引入双入口。

## 更新

只修改仓库根目录 Skill，然后运行：

```bash
set -e
repo_root="$(pwd -P)"
python3 -m unittest discover -s wechat-miniprogram-design-spec/tests -p 'test_*.py' -v
personal_skill="$(python3 -c 'from pathlib import Path; print(Path.home() / ".codex/skills/wechat-miniprogram-design-spec")')"
test ! -e "$personal_skill"
python3 scripts/sync_wechat_miniprogram_design_plugin.py
python3 scripts/validate_wechat_miniprogram_design_plugin.py
marketplaces_json="$(codex plugin marketplace list --json)"
python3 -c 'import json, sys; expected = sys.argv[2]; matches = [item for item in json.loads(sys.argv[1]).get("marketplaces", []) if item.get("name") == "wechat-miniprogram-design-marketplace"]; assert len(matches) == 1 and matches[0].get("marketplaceSource", {}).get("source") == expected, "必须存在同名且同路径的 Marketplace，否则停止"' "$marketplaces_json" "$repo_root"
codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin add wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin list --marketplace wechat-miniprogram-design-marketplace --json
```

更新前必须存在同名且同路径的 Marketplace，且不存在同名个人 Skill；缺失或异路径时停止，不删除异路径同名来源。不要直接编辑 Plugin 镜像。

## 验证层级

- `PASS`：本轮已运行并有可定位证据。
- `FAIL`：本轮已运行且未达到标准。
- `NOT RUN`：本轮未执行。
- `BLOCKED`：已尝试，但当前工具或环境阻断。

依次记录清单解析、源 Skill/Plugin 镜像一致性、个人副本冲突检查、CLI 安装、Plugin 列表和新任务路由。安装成功不等于运行时可发现；只有新的 Codex 任务返回完整 Plugin 前缀身份和 Plugin cache 中的实际 `SKILL.md` 路径，才能把发现层记为 `PASS`。

| 路由 ID | 新任务条件 | 必须证据 |
| --- | --- | --- |
| `ROUTE-ZH` | 中文自然请求：微信原生小程序设计规范 | Plugin 前缀身份 + cache 路径 |
| `ROUTE-EN` | English native WeChat Mini Program audit | Plugin 前缀身份 + cache 路径 |
| `ROUTE-HTML` | 明确用于微信小程序的 HTML/CSS/localhost 原型或截图 | Plugin 前缀身份 + 原型/原生证据分层 |
| `ROUTE-WXML` | WXML/WXSS 或 Vant/WeUI/TDesign 审查 | Plugin 前缀身份 + 与任务模式匹配的输出 |
| `ROUTE-AUTO` | 目标、范围与成功标准明确的普通实施 | Plugin 前缀身份 + `AUTO-PROCEED` + 实施与分层证明 |

## 卸载

只卸载本 Plugin 和本地 Marketplace：

```bash
set -e
repo_root="$(pwd -P)"
marketplaces_json="$(codex plugin marketplace list --json)"
python3 -c 'import json, sys; expected = sys.argv[2]; matches = [item for item in json.loads(sys.argv[1]).get("marketplaces", []) if item.get("name") == "wechat-miniprogram-design-marketplace"]; assert len(matches) == 1 and matches[0].get("marketplaceSource", {}).get("source") == expected, "必须存在同名且同路径的 Marketplace，否则停止"' "$marketplaces_json" "$repo_root"
codex plugin remove wechat-miniprogram-design@wechat-miniprogram-design-marketplace
codex plugin marketplace remove wechat-miniprogram-design-marketplace
```

卸载前必须存在同名且同路径的 Marketplace；缺失或异路径时停止，不删除异路径同名来源。可恢复的历史个人 Skill 备份位于 `.codex/skills` 之外，不随 Plugin 卸载而删除。远程发布不在本 Plugin 的交付范围内。
