# 多语言 README 维护

[简体中文](../README.md)和[英文](../README-EN.md)是完整参考版。繁体中文、德语、日语、韩语、俄语和土耳其语使用相同的章节顺序，重点介绍核心功能、快速上手和近期更新。精简版主 README 上限为 550 行，MCP FAQ 上限为 480 行。详细配置链接到对应语言的官网文档或英文完整版。

## 同步公共区块

在仓库根目录运行以下命令。可先加 `--dry-run` 查看将更新哪些文件。保留 `<!-- sync:* -->` 标记，直接修改标记之间的内容会在下次同步时被覆盖。

| 变更 | 修改来源 | 同步命令 |
| --- | --- | --- |
| 版本、徽章、导航和社区入口 | [项目元信息](readme_meta.yaml)、[主版本](../version)、[MCP 版本](../version_mcp) | `python scripts/readme_sync.py sync --scope meta` |
| 赞助商和 SanFrame 展示 | [赞助与推广配置](readme_sponsors.yaml)及对应图片 | `python scripts/readme_sync.py sync --scope sponsors` |

元信息同步会更新八份主 README 和八份 MCP FAQ。工具与资源数量从 [MCP 服务入口](../mcp_server/server.py) 读取。赞助展示变更须单独提交，包含配置、图片和相应的 README 区块，核对各语言的链接和 1400 × 300 像素横幅。

## 更新正文

- **补丁版本或徽章调整**只需同步元信息，无需重新翻译正文。
- **次版本发布**先更新中英文完整版。每一到两个次版本对照英文版的变化更新六份精简版。完成正文更新后，再调整精简版主 README 首行 `readme-meta` 中对应的 `synced-app` 或 `synced-mcp`。
- **主版本发布或破坏性变更**应同步更新全部语言的主 README 和对应的 MCP FAQ，包括 MCP 工具或安全策略的变更。

## 提交前检查

修改 `README*.md`、`version*`、`LICENSE`、`mcp_server/server.py` 或 `scripts/readme_*` 后运行以下命令。

```sh
python scripts/readme_sync.py check --scope all --strict --check-commit-boundary
```

脚本从工作区检查版本、文档锚点、图片路径、赞助横幅尺寸和各语言的章节结构。提交边界检查读取暂存区，请在暂存本次变更后执行。
