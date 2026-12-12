"""Unit tests cho bài nâng cao C: TurnLatencyObserver, JSONL và voice-agent latency."""

from __future__ import annotations

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

from voice_agent.cli import main as cli_main
from voice_agent.latency import compute_latency_stats, expand_transcript_paths, extract_latencies
from voice_agent.observer import TurnLatencyObserver
from voice_agent.transcript import TranscriptLogger, read_transcript


class _DummyProcessor(FrameProcessor):
    pass


def _push(frame, direction: FrameDirection = FrameDirection.DOWNSTREAM) -> FramePushed:
    src = _DummyProcessor()
    dst = _DummyProcessor()
    return FramePushed(
        source=src,
        destination=dst,
        frame=frame,
        direction=direction,
        timestamp=0,
        first_push=True,
    )


async def test_turn_latency_observer_records_turn_and_ignores_greeting(tmp_path):
    wall = iter([1000.0, 1001.25, 1003.0, 1005.0, 1006.5])
    mono = iter([10.0, 11.25, 15.0, 20.0, 21.5])
    logger = TranscriptLogger("sess1", log_dir=tmp_path)
    observer = TurnLatencyObserver(
        logger,
        wall_clock=lambda: next(wall),
        mono_clock=lambda: next(mono),
    )

    # Lời chào đầu phiên (chưa có UserStoppedSpeakingFrame) không được ghi latency.
    await observer.on_push_frame(_push(BotStartedSpeakingFrame()))
    assert not logger.path.exists()

    # Upstream frame bị bỏ qua để không ghi trùng.
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame(), FrameDirection.UPSTREAM))

    # Lượt 1 hợp lệ.
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame()))
    await observer.on_push_frame(_push(BotStartedSpeakingFrame()))

    # Nếu user nói lại trước khi bot kịp nói, mốc cũ được reset.
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame()))
    await observer.on_push_frame(_push(UserStartedSpeakingFrame()))
    await observer.on_push_frame(_push(BotStartedSpeakingFrame()))

    # Lượt 2 hợp lệ.
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame()))
    await observer.on_push_frame(_push(BotStartedSpeakingFrame()))

    rows = read_transcript(logger.path)
    assert len(rows) == 2
    assert [r["role"] for r in rows] == ["latency", "latency"]
    assert rows[0]["latency_s"] == 1.25
    assert rows[1]["latency_s"] == 1.5
    assert rows[0]["user_stopped_at"] == 1000.0
    assert rows[0]["bot_started_at"] == 1001.25


def test_latency_stats_and_cli_glob(tmp_path, capsys):
    t1 = TranscriptLogger("a", log_dir=tmp_path)
    t1.write("user", "xin chào")
    t1.write_latency(user_stopped_at=10.0, bot_started_at=11.0, latency_s=1.0)
    t1.write_latency(user_stopped_at=20.0, bot_started_at=22.0, latency_s=2.0)

    t2 = TranscriptLogger("b", log_dir=tmp_path)
    t2.write_latency(user_stopped_at=30.0, bot_started_at=33.0, latency_s=3.0)
    t2.write_latency(user_stopped_at=40.0, bot_started_at=44.0, latency_s=4.0)

    pattern = str(tmp_path / "transcript-*.jsonl")
    paths = expand_transcript_paths([pattern])
    assert len(paths) == 2

    samples = [val for p in paths for val in extract_latencies(p)]
    stats = compute_latency_stats(samples)
    assert stats.count == 4
    assert stats.mean_s == 2.5
    assert stats.p90_s == 4.0

    rc = cli_main(["latency", pattern])
    out = capsys.readouterr().out
    assert rc == 0
    assert "Mean: 2.500s" in out
    assert "P90: 4.000s" in out


def test_latency_cli_returns_error_when_missing(tmp_path, capsys):
    rc = cli_main(["latency", str(tmp_path / "missing-*.jsonl")])
    assert rc == 1
    assert "Không tìm thấy" in capsys.readouterr().out
