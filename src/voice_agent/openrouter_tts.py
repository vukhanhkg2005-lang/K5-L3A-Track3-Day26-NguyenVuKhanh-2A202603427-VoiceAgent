"""Đọc luồng PCM mono do endpoint speech của OpenRouter trả về."""

from collections.abc import AsyncGenerator
from email.message import Message

import httpx
from pipecat.frames.frames import ErrorFrame, Frame, TTSAudioRawFrame
from pipecat.services.settings import TTSSettings
from pipecat.services.tts_service import TTSService
from pipecat.utils.tracing.service_decorators import traced_tts

from .config import OPENROUTER_BASE_URL


class OpenRouterTTSService(TTSService):
    def __init__(self, *, api_key: str, settings: TTSSettings):
        super().__init__(settings=settings, push_start_frame=True, push_stop_frames=True)
        self._api_key = api_key

    def can_generate_metrics(self) -> bool:
        return True

    @traced_tts
    async def run_tts(self, text: str, context_id: str) -> AsyncGenerator[Frame, None]:
        payload = {"model": self._settings.model, "input": text, "response_format": "pcm"}
        if self._settings.voice:
            payload["voice"] = self._settings.voice

        try:
            async with (
                httpx.AsyncClient(timeout=20) as client,
                client.stream(
                    "POST",
                    f"{OPENROUTER_BASE_URL}/audio/speech",
                    headers={"Authorization": f"Bearer {self._api_key}"},
                    json=payload,
                ) as response,
            ):
                response.raise_for_status()
                content = Message()
                content["Content-Type"] = response.headers.get("Content-Type", "")
                rate = content.get_param("rate")
                channels = content.get_param("channels", "1")
                if (
                    content.get_content_type() != "audio/pcm"
                    or not isinstance(rate, str)
                    or not rate.isdecimal()
                    or int(rate) <= 0
                    or channels != "1"
                ):
                    yield ErrorFrame(error="OpenRouter TTS không trả PCM mono có tần số mẫu.")
                    return

                sample_rate = int(rate)
                await self.start_tts_usage_metrics(text)
                async for chunk in response.aiter_bytes(self.chunk_size):
                    await self.stop_ttfb_metrics()
                    yield TTSAudioRawFrame(chunk, sample_rate, 1, context_id=context_id)
        except httpx.HTTPStatusError as exc:
            yield ErrorFrame(error=f"OpenRouter TTS trả HTTP {exc.response.status_code}.")
        except httpx.RequestError as exc:
            yield ErrorFrame(error=f"Lỗi kết nối OpenRouter TTS ({type(exc).__name__}).")
