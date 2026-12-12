"""Observer Pipecat đo độ trễ giữa UserStoppedSpeakingFrame và BotStartedSpeakingFrame."""

from __future__ import annotations

import time
from collections.abc import Callable

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed
from pipecat.processors.frame_processor import FrameDirection

from .transcript import TranscriptLogger


class TurnLatencyObserver(BaseObserver):
    """Ghi thời điểm ngừng nói của người dùng và bắt đầu nói của bot vào transcript JSONL."""

    def __init__(
        self,
        transcript: TranscriptLogger,
        *,
        wall_clock: Callable[[], float] = time.time,
        mono_clock: Callable[[], float] = time.monotonic,
        **kwargs,
    ) -> None:
        super().__init__(observe_every_push=False, **kwargs)
        self._transcript = transcript
        self._wall_clock = wall_clock
        self._mono_clock = mono_clock
        self._user_stopped_wall: float | None = None
        self._user_stopped_mono: float | None = None

    async def on_push_frame(self, data: FramePushed) -> None:
        if data.direction is not FrameDirection.DOWNSTREAM:
            return
        frame = data.frame
        if isinstance(frame, UserStartedSpeakingFrame):
            self._user_stopped_wall = None
            self._user_stopped_mono = None
        elif isinstance(frame, UserStoppedSpeakingFrame):
            self._user_stopped_wall = self._wall_clock()
            self._user_stopped_mono = self._mono_clock()
        elif isinstance(frame, BotStartedSpeakingFrame) and self._user_stopped_mono is not None:
            bot_started_wall = self._wall_clock()
            latency_s = max(0.0, self._mono_clock() - self._user_stopped_mono)
            self._transcript.write_latency(
                user_stopped_at=self._user_stopped_wall or bot_started_wall,
                bot_started_at=bot_started_wall,
                latency_s=latency_s,
            )
            self._user_stopped_wall = None
            self._user_stopped_mono = None
