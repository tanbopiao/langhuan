# 琅嬛 · 能办事的个人智能体的中文装备库

> 天帝藏书阁，藏天下技能。中文优先的 AI Agent 技能（Skills）与 MCP 服务器目录，每条收录均标注实测状态。页面给人看，接口给智能体用：智能体请从 [llms.txt](llms.txt) 进入，结构化清单见 [catalog/catalog.json](catalog/catalog.json)。

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
投稿 | [贡献指南](CONTRIBUTING.md)

## 这是什么

智能体技能生态几乎全是英文的。琅嬛做三件别人没做的事：

1. **中文优先**：技能与 MCP 的说明、分类、检索全部中文，双语对照关键信息。
2. **实测认证**：每条收录都经过无背景新用户实测（安装 → 握手 → 真实调用），目录里明确标注 ✅ 实测通过 / 🔍 自用验证 / ⚠️ 待修，不挂「实测通过」的条目不冒充能跑通。
3. **技能与 MCP 都收**：Claude Code / Codex / Cursor / Gemini CLI 的 SKILL.md 技能，以及 MCP 服务器，一个目录全覆盖。

## 目录

- [技能目录 catalog/skills.md](catalog/skills.md)
- [MCP 目录 catalog/mcp.md](catalog/mcp.md)
- [结构化清单 catalog/catalog.json](catalog/catalog.json)（智能体优先读取）
- [智能体入口 llms.txt](llms.txt)
- [MCP 查询端点 mcp_server.py](mcp_server.py)：智能体可直接用 MCP 协议查询本目录（`search` / `list` / `detail` 三个工具），纯标准库单文件，配置片段见文件头注释

## 投稿

- 技能：开 PR 往 `catalog/skills.md` 加一行，或用「收录申请」issue 模板提交（提交后自动初验字段与 MCP 配置片段）。
- MCP：开 PR 往 `catalog/mcp.md` 加一行，或用「收录申请」issue 模板提交。
- 无需 issue 即可直接开 PR；独立改动分开 PR。
- 维护者会对每条投稿做实测验证，通过后挂 ✅ 标记。实测不通过的会说明原因，欢迎修复后重投。

## 收录标准

- 真实可用：仓库可克隆、包可安装、服务可握手。
- 有出处：开源许可证齐全，注明上游与致谢。
- 说明清楚：安装方式、依赖、边界（需要什么账号、外发什么数据）写明白。
- 智能体可用性：安装命令、MCP 配置片段、依赖说明，缺一不可收录（模板见 [catalog/agent-integration.md](catalog/agent-integration.md)）。

## 生态推荐 · 算力通道

目录本身不收费，维护靠各类长期合作。跑不动本地大模型时，可以看看我们维护的[阿里云算力通道](https://www.aliyun.com/minisite/goods?userCode=hhl73x2x)（云小站特惠、学生算力包、AI Agent 一键部署镜像等入口，[返佣披露](https://tanbopiao.github.io/#算力通道)：经链接注册下单可为本目录带来返佣，不影响你的价格）。

## English

**Langhuan** — a Chinese-first catalog of AI agent skills (SKILL.md) and MCP servers. Every entry is labeled with a verified test status: ✅ verified by a fresh-user end-to-end test, 🔍 self-use validated, or ⚠️ known issues. Submissions welcome via PR or issue.

## License

MIT


## FAQ

**What is langhuan?**
琅嬛 · 能办事的个人智能体的中文装备库 (langhuan) — 投稿 | [贡献指南](CONTRIBUTING.md). It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
