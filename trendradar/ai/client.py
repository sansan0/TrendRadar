# coding=utf-8
"""
AI 客户端模块

基于 LiteLLM 的统一 AI 模型接口
支持 100+ AI 提供商（OpenAI、DeepSeek、Gemini、Claude、国内模型等）
"""

import os
import re
import sys
from functools import cache
from importlib.metadata import distribution
from tempfile import TemporaryDirectory
from typing import Any, Dict, List


@cache
def _windows_tokenizer_cache() -> TemporaryDirectory | None:
    """修复 LiteLLM Windows wheel 中被转成 CRLF 的 tiktoken 词表。"""
    source = distribution("litellm").locate_file("litellm/litellm_core_utils/tokenizers")
    tables = {
        path.name: path.read_bytes()
        for path in source.glob("*")
        if re.fullmatch(r"[0-9a-f]{40}", path.name)
    }
    if not any(b"\r\n" in data for data in tables.values()):
        return None

    # tiktoken 会校验内容哈希。保留上游校验，只在进程临时目录还原换行。
    directory = TemporaryDirectory(prefix="trendradar-tiktoken-")
    for name, data in tables.items():
        with open(os.path.join(directory.name, name), "wb") as output:
            output.write(data.replace(b"\r\n", b"\n"))
    return directory


def _adjust_temperature(params: dict) -> None:
    """只省略 LiteLLM 明确标记为不支持的温度参数，保留其他透传配置。"""
    from litellm import get_supported_openai_params

    temperature = params["temperature"]
    if temperature is None:
        return

    def supports_temperature(model: str) -> bool:
        supported = get_supported_openai_params(model=model)
        return supported is None or "temperature" in supported

    primary_supports = supports_temperature(params["model"])
    if not primary_supports:
        del params["temperature"]

    # LiteLLM 默认让备用模型继承主模型的温度。仅在能力不同时覆盖，避免改写原配置。
    fallbacks = params.get("fallbacks")
    if isinstance(fallbacks, list):
        adjusted = []
        for fallback in fallbacks:
            item = {"model": fallback} if isinstance(fallback, str) else fallback
            if isinstance(item, dict) and item.get("model") and "temperature" not in item:
                supports = supports_temperature(item["model"])
                if supports != primary_supports:
                    fallback = {**item, "temperature": temperature if supports else None}
            adjusted.append(fallback)
        params["fallbacks"] = adjusted


class AIClient:
    """统一的 AI 客户端（基于 LiteLLM）"""

    def __init__(self, config: Dict[str, Any]):
        """
        初始化 AI 客户端

        Args:
            config: AI 配置字典
                - MODEL: 模型标识（格式: provider/model_name）
                - API_KEY: API 密钥
                - API_BASE: API 基础 URL（可选）
                - TEMPERATURE: 采样温度
                - MAX_TOKENS: 最大生成 token 数
                - TIMEOUT: 请求超时时间（秒）
                - NUM_RETRIES: 重试次数（可选）
                - FALLBACK_MODELS: 备用模型列表（可选）
                - EXTRA_PARAMS: 透传给 LiteLLM 的额外参数（可选），如
                  extra_headers、top_p、presence_penalty、stop 等
        """
        self.model = config.get("MODEL", "deepseek/deepseek-flash")
        self.api_key = config.get("API_KEY") or os.environ.get("AI_API_KEY", "")
        self.api_base = config.get("API_BASE", "")
        self.temperature = config.get("TEMPERATURE", 1.0)
        self.max_tokens = config.get("MAX_TOKENS", 5000)
        self.timeout = config.get("TIMEOUT", 120)
        self.num_retries = config.get("NUM_RETRIES", 2)
        self.fallback_models = config.get("FALLBACK_MODELS", [])
        # config.yaml 中 ai.extra_params 的透传参数（如自定义请求头）
        self.extra_params = config.get("EXTRA_PARAMS") or {}
        if not isinstance(self.extra_params, dict):
            print(
                f"[AI] 配置错误: ai.extra_params 应为字典，"
                f"当前为 {type(self.extra_params).__name__}，已忽略"
            )
            self.extra_params = {}

    def chat(
        self,
        messages: List[Dict[str, str]],
        **kwargs
    ) -> str:
        """
        调用 AI 模型进行对话

        Args:
            messages: 消息列表，格式: [{"role": "system/user/assistant", "content": "..."}]
            **kwargs: 额外参数，会覆盖默认配置

        Returns:
            str: AI 响应内容

        Raises:
            Exception: API 调用失败时抛出异常
        """
        # 构建请求参数
        params = {
            "model": self.model,
            "messages": messages,
            "temperature": kwargs.get("temperature", self.temperature),
            "timeout": kwargs.get("timeout", self.timeout),
            "num_retries": kwargs.get("num_retries", self.num_retries),
        }

        # 添加 API Key
        if self.api_key:
            params["api_key"] = self.api_key

        # 添加 API Base（如果配置了）
        if self.api_base:
            params["api_base"] = self.api_base

        # 添加 max_tokens（如果配置了且不为 0）
        max_tokens = kwargs.get("max_tokens", self.max_tokens)
        if max_tokens and max_tokens > 0:
            params["max_tokens"] = max_tokens

        # 添加 fallback 模型（如果配置了）
        if self.fallback_models:
            params["fallbacks"] = self.fallback_models

        # 合并配置文件中的 extra_params（如自定义请求头 extra_headers），
        # 再用调用方 kwargs 覆盖；两者均不覆盖上方已确定的核心参数，
        # 因此未配置 extra_params 时行为与原先完全一致
        for key, value in {**self.extra_params, **kwargs}.items():
            if key not in params:
                params[key] = value

        # 仅在调用模型时加载 LiteLLM，避免 MCP 握手和普通查询等待模型库初始化。
        if sys.platform == "win32" and not os.getenv("CUSTOM_TIKTOKEN_CACHE_DIR"):
            directory = _windows_tokenizer_cache()
            if directory is not None:
                os.environ["CUSTOM_TIKTOKEN_CACHE_DIR"] = directory.name
        from litellm import completion

        _adjust_temperature(params)
        response = completion(**params)

        # 提取响应内容
        # 某些模型/提供商返回 list（内容块）而非 str，统一转为 str
        content = response.choices[0].message.content
        if isinstance(content, list):
            content = "\n".join(
                item.get("text", str(item)) if isinstance(item, dict) else str(item)
                for item in content
            )
        return content or ""

    def validate_config(self) -> tuple[bool, str]:
        """
        验证配置是否有效

        Returns:
            tuple: (是否有效, 错误信息)
        """
        if not self.model:
            return False, "未配置 AI 模型（model）"

        if not self.api_key:
            return False, "未配置 AI API Key，请在 config.yaml 或环境变量 AI_API_KEY 中设置"

        # 验证模型格式（应该包含 provider/model）
        if "/" not in self.model:
            return False, f"模型格式错误: {self.model}，应为 'provider/model' 格式（如 'deepseek/deepseek-flash'）"

        return True, ""
