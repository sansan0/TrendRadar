"""MCP Streamable HTTP 的可选 Bearer 认证。"""

import os
import re
from secrets import compare_digest

from starlette.datastructures import Headers, Secret
from starlette.middleware import Middleware
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send


def http_auth_middleware() -> Middleware | None:
    """启动时读取令牌，避免无效配置导致服务静默跳过认证。"""
    token = os.getenv("MCP_HTTP_TOKEN")
    if not token:
        return None
    # RFC 6750 §2.1。错误信息和中间件 repr 都不能包含令牌。
    if not re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", token):
        raise ValueError("MCP_HTTP_TOKEN 格式无效，请使用无空格的 Bearer 令牌")
    return Middleware(_BearerAuth, token=Secret(token))


class _BearerAuth:
    """在 MCP 会话处理前检查每个 HTTP 请求，保持流式响应原样传递。"""

    def __init__(self, app: ASGIApp, token: Secret):
        self.app = app
        self.token = str(token).encode("ascii")

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] == "http":
            values = Headers(scope=scope).getlist("authorization")
            value = values[0] if len(values) == 1 else ""
            scheme, _, token = value.partition(" ")
            if scheme.lower() != "bearer" or not compare_digest(
                token.lstrip(" ").encode("latin-1"), self.token
            ):
                response = JSONResponse(
                    {"error": "unauthorized"},
                    status_code=401,
                    headers={"WWW-Authenticate": "Bearer"},
                )
                await response(scope, receive, send)
                return
        await self.app(scope, receive, send)
