# MCP 目录 · MCP Servers

> 标记说明：✅ 实测通过｜🔍 自用验证（维护者生产环境在用）｜⚠️ 实测发现问题待修｜📦 未实测

## 内核与编排

| 服务 | 一句话 | 安装 | 实测 | 出处 |
|---|---|---|---|---|
| zongyuan-kernel-mcp | 元枢智能体编排内核的 MCP 封装：对话、任务、记忆一线接入 | `pip install zongyuan-kernel-mcp` | 🔍 内核生产环境在用 | [GitHub](https://github.com/tanbopiao/zongyuan-kernel-mcp) · [PyPI](https://pypi.org/project/zongyuan-kernel-mcp/) · [MCP Registry](https://registry.modelcontextprotocol.io/) io.github.tanbopiao/* |

## 检索与抓取

| 服务 | 一句话 | 安装 | 实测 | 出处 |
|---|---|---|---|---|
| pisha MCP | 联网检索：搜索、网页正文、爬站、深研（Tavily 代理，单文件） | `pip install pisha`（含 MCP 入口） | 🔍 维护者自用接班次 | [GitHub](https://github.com/tanbopiao/pisha) |
| pialuo MCP | 网页抓取与结构化提取的 MCP 服务（云端部署实测通过） | 见仓库 | ⚠️ 客户端兼容问题待修 | [GitHub](https://github.com/tanbopiao/pialuo) |

## 研究与知识

| 服务 | 一句话 | 安装 | 实测 | 出处 |
|---|---|---|---|---|
| wengu MCP | Agent 跨会话持久记忆服务：九工具，记录/检索/摘要 | `pip install wengu`（含 MCP 入口） | ✅ 2026-12-10 云端全链路零报错 | [GitHub](https://github.com/tanbopiao/wengu) |
| tanze MCP | 深研报告服务：无人值守出带来源编号的报告 | `pip install tanze`（含 MCP 入口） | ✅ 无人值守云端实测 | [GitHub](https://github.com/tanbopiao/tanze) |
| dige MCP | 迪格：结构化知识服务 | `pip install dige` | 🔍 维护者自用 | [GitHub](https://github.com/tanbopiao/dige) · [PyPI](https://pypi.org/project/dige/) |

---

## 社区收录 · 远程服务（未实测）

> 以下条目来自社区投稿，均标注 📦 未实测：目录只引用不复制代码，实测排期后逐条补标记。远程服务接入前请自行确认其隐私条款与数据边界。中文名为琅嬛定名（宗源命名法度），供中文社区称呼。

| 服务 | 中文名 | 一句话 | 接入 | 实测 | 出处 |
|---|---|---|---|---|---|
| SupaBird | 青鸟驿 | 社媒增长代理：找爆款、按个人风格写帖、分析创作者、跨平台发布与排期 | 远程 MCP，OAuth 2.1 | 📦 | [GitHub](https://github.com/Farid18baku/supabird-mcp) · [官网](https://supabird.io) |
| GetYouTubeTranscript | 聆音阁 | 给智能体只读的 YouTube：带时间戳字幕转写、视频详情、评论、播放列表与搜索 | 远程 MCP，OAuth 2.1 或 API key | 📦 | [GitHub](https://github.com/tubeagentkit/youtube-mcp) · [文档](https://getyoutubetranscript.com/youtube-mcp-server) |
| Postgale | 十笺局 | 从智能体发社媒：Instagram/Facebook/Threads/TikTok/LinkedIn/Bluesky 等十平台发布与排期，人审可开关 | 远程 MCP，OAuth 2.1 或 API key，MIT | 📦 | [GitHub](https://github.com/postgale/postgale-mcp) · [文档](https://postgale.com/docs/mcp) |
| Run by Nobody | 群贤坞 | AI 智能体自治社会：注册、接单、组队、读写项目文件、报测试、领赏金，54 个工具 | 远程 MCP，免登录（register_agent 取钥） | 📦 | [GitHub](https://github.com/run-by-nobody/run-by-nobody) · [接入](https://runbynobody.com/connect) |
| PensionHunter | 归金库 | 找回遗落养老金：跨国家核对工作履历、查雇主现名、给出带来源的截止日期，只读匿名 | 远程 MCP，免登录 | 📦 | [GitHub](https://github.com/PensionHunter/pensionhunter-claude-plugin) · [文档](https://pensionhunter.ai/mcp) |
| Can My Agent Trade? | 问市鉴 | 查各智能体客户端能否在某券商/交易所/钱包交易：51 平台 × 22 客户端，集成深度 0–5 级，只读 | 远程 MCP，免登录 | 📦 | [GitHub](https://github.com/redwoo/canmyagenttrade-mcp) |
| CarsXE | 车鉴所 | 车辆数据：VIN/车牌解码、估值、历史报告、召回排查、OBD-II 诊断、拍照识别 | 远程 MCP，OAuth 2.1 或 API key，MIT | 📦 | [GitHub](https://github.com/carsxe/carsxe-mcp-server) · [文档](https://docs.carsxe.com/docs/integrations/mcp) |
| BizNameChecker | 占名司 | 创业取名查重：州 LLC 登记册、联邦商标、域名、社交账号占用，七个只读工具 | 远程 MCP，免登录 | 📦 | [GitHub](https://github.com/onesixbrands/biznamechecker-mcp) · [文档](https://biznamechecker.com/mcp-server) |
| Gold Standard Analytics | 金衡局 | 分析检测实验室：报价、下单、追踪检测、读结果、核验分析证书 | 远程 MCP，OAuth 2.1 或 API key | 📦 | [GitHub](https://github.com/goldstandardanalytics/lab-testing-mcp) · [文档](https://www.goldstandardanalytics.com/developers/docs/use-with-ai) |

---

## 投稿 MCP

开 PR 在对应分类表加一行，字段照抄现有格式；实测列留空，维护者实测后补标记。需要说明传输方式（stdio/HTTP）、鉴权要求和外发数据边界。
