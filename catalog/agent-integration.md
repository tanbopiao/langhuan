# 智能体接入段 · Agent Integration Template

被琅嬛收录的项目，建议在自己仓库 README 里加一段标准化的「智能体接入段」：让任何 MCP 客户端（Claude Code、Codex、Cursor、OpenClaw 等）复制即用。格式统一，字段可空但不可缺位。

## 模板

```markdown
## 智能体接入

**安装**：

```bash
<可复制的安装命令；无包发布则写克隆与运行步骤>
```

**MCP 配置**（复制到客户端的 mcpServers）：

```json
{
  "mcpServers": {
    "<服务名>": {
      "command": "<启动命令>",
      "args": [<参数>],
      "env": { "<键>": "<值说明，不写真实密钥>" }
    }
  }
}
```

**依赖与边界**：<需要什么运行环境、什么账号或密钥、外发什么数据、不做什么。>

**实测状态**：<✅/🔍/⚠️/📦 + 一句话，与琅嬛目录保持一致。>
```

## 填写示例（以温故 wengu 为例）

```markdown
## 智能体接入

**安装**：

```bash
pip install wengu
```

**MCP 配置**（复制到客户端的 mcpServers）：

```json
{
  "mcpServers": {
    "wengu": {
      "command": "uvx",
      "args": ["--from", "wengu", "wengu-mcp"]
    }
  }
}
```

**依赖与边界**：纯 Python 标准库（>=3.8），零第三方依赖；数据落在本机记忆目录，不外发任何数据。

**实测状态**：✅ 2026-12-10 无背景新用户云端 MCP 全链路九工具零报错。
```

## 约定

- 远程 MCP 服务：`mcp_config` 处改写为远程端点 URL 与鉴权方式（OAuth 2.1 / API key / 免登录），不写真实凭据。
- 密钥一律写占位符与获取方式，不写真实值。
- 实测状态与琅嬛目录（catalog.json 的 `status` 字段）保持同步；项目侧更新后欢迎在目录侧开 PR 同步标记。
