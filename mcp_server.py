#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""琅嬛 MCP 查询端点 · Langhuan Catalog MCP Server

让智能体用 MCP 协议直接查询琅嬛目录：搜索条目、按类型/分类过滤、
取单条完整信息（含可直接复制的 MCP 配置片段）。

按琅嬛收录标准实现：纯标准库、单文件、零第三方依赖。
数据源：catalog/catalog.json（与本文件同目录，或环境变量 LANGHUAN_CATALOG 指定）。

接入（客户端 mcpServers 配置片段）：
{
  "mcpServers": {
    "langhuan": {
      "command": "python3",
      "args": ["/path/to/langhuan/mcp_server.py"]
    }
  }
}
"""

import json
import os
import sys
from pathlib import Path

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "langhuan", "version": "1.1.0"}

# ---------------------------------------------------------------- data

_CATALOG_PATH = Path(
    os.environ.get("LANGHUAN_CATALOG", Path(__file__).resolve().parent / "catalog" / "catalog.json")
)
_catalog_cache = None


def load_catalog():
    global _catalog_cache
    if _catalog_cache is None:
        with open(_CATALOG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        _catalog_cache = data.get("entries", [])
    return _catalog_cache


def entry_brief(e):
    return {
        "id": e.get("id"),
        "name": e.get("name"),
        "name_zh": e.get("name_zh"),
        "type": e.get("type"),
        "category": e.get("category"),
        "status": e.get("status"),
        "one_liner": e.get("one_liner"),
    }


def match_filters(e, ftype=None, category=None, status=None):
    if ftype and e.get("type") != ftype:
        return False
    if status and e.get("status") != status:
        return False
    if category and category not in (e.get("category") or ""):
        return False
    return True


def search_entries(query, ftype=None, category=None, status=None):
    query = (query or "").strip().lower()
    out = []
    for e in load_catalog():
        if not match_filters(e, ftype, category, status):
            continue
        if query:
            hay = " ".join(
                str(e.get(k) or "") for k in ("id", "name", "name_zh", "one_liner", "category")
            ).lower()
            if query not in hay:
                continue
        out.append(e)
    return out


# ---------------------------------------------------------------- tools

TOOLS = [
    {
        "name": "search",
        "description": "在琅嬛目录中按关键词搜索条目（匹配名称、中文名、一句话简介、分类），可叠加类型/分类/状态过滤。返回精简列表，取完整信息（含 MCP 配置片段）用 detail。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "关键词，如 记忆、抓取、wengu；空串配合过滤条件可当列表用"},
                "type": {"type": "string", "enum": ["skill", "mcp", "remote-mcp"], "description": "条目类型过滤"},
                "category": {"type": "string", "description": "分类子串过滤，如 知识、内核"},
                "status": {"type": "string", "enum": ["verified", "self-use", "issues", "untested"], "description": "实测状态过滤"},
            },
        },
    },
    {
        "name": "list",
        "description": "列出琅嬛目录条目，支持按类型/分类/实测状态过滤；不带条件返回全部。返回精简列表。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "type": {"type": "string", "enum": ["skill", "mcp", "remote-mcp"], "description": "条目类型过滤"},
                "category": {"type": "string", "description": "分类子串过滤"},
                "status": {"type": "string", "enum": ["verified", "self-use", "issues", "untested"], "description": "实测状态过滤"},
            },
        },
    },
    {
        "name": "detail",
        "description": "取单条收录的完整信息：安装方式、可直接复制进客户端 mcpServers 的 MCP 配置片段、实测状态与备注、仓库与链接。",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string", "description": "条目 id，如 wengu"}},
            "required": ["id"],
        },
    },
]


def call_tool(name, args):
    if name == "search":
        hits = search_entries(
            args.get("query", ""),
            args.get("type"), args.get("category"), args.get("status"),
        )
        payload = {"count": len(hits), "entries": [entry_brief(e) for e in hits]}
        return json.dumps(payload, ensure_ascii=False, indent=2)

    if name == "list":
        hits = [e for e in load_catalog()
                if match_filters(e, args.get("type"), args.get("category"), args.get("status"))]
        payload = {"count": len(hits), "entries": [entry_brief(e) for e in hits]}
        return json.dumps(payload, ensure_ascii=False, indent=2)

    if name == "detail":
        eid = args.get("id", "")
        for e in load_catalog():
            if e.get("id") == eid or e.get("name") == eid:
                return json.dumps(e, ensure_ascii=False, indent=2)
        return json.dumps({"error": "not_found", "id": eid,
                           "hint": "用 search 或 list 先查可用 id"}, ensure_ascii=False)

    return json.dumps({"error": "unknown_tool", "tool": name}, ensure_ascii=False)


# ---------------------------------------------------------------- stdio loop

def handle(req):
    method = req.get("method")
    rid = req.get("id")

    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        }}
    if method in ("notifications/initialized",):
        return None
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        args = params.get("arguments") or {}
        try:
            text = call_tool(params.get("name"), args)
            return {"jsonrpc": "2.0", "id": rid, "result": {
                "content": [{"type": "text", "text": text}], "isError": False}}
        except Exception as exc:  # noqa: BLE001
            return {"jsonrpc": "2.0", "id": rid, "result": {
                "content": [{"type": "text", "text": json.dumps(
                    {"error": str(exc)}, ensure_ascii=False)}], "isError": True}}
    if method == "ping":
        return {"jsonrpc": "2.0", "id": rid, "result": {}}
    if rid is not None:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "method not found"}}
    return None


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
