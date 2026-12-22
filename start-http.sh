#!/bin/bash

echo "╔════════════════════════════════════════╗"
echo "║  TrendRadar MCP Server (HTTP 模式)    ║"
echo "╚════════════════════════════════════════╝"
echo ""

# 检查虚拟环境
if [ ! -d ".venv" ]; then
    echo "❌ [错误] 虚拟环境未找到"
    echo "请先运行 ./setup-mac.sh 进行部署"
    echo ""
    exit 1
fi

echo "[模式] HTTP (仅本机访问)"
echo "[地址] http://127.0.0.1:3333/mcp"
echo "[提示] 按 Ctrl+C 停止服务"
echo ""

uv run python -m mcp_server.server --transport http --port 3333
