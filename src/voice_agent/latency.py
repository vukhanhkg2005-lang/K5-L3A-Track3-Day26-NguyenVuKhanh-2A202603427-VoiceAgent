"""Đọc và tổng hợp số liệu latency từ transcript JSONL (bài nâng cao C)."""

from __future__ import annotations

import glob
import math
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from .transcript import read_transcript


@dataclass(frozen=True)
class LatencyStats:
    count: int
    mean_s: float
    p90_s: float
    min_s: float
    max_s: float


def percentile(values: Sequence[float], q: float) -> float:
    """Tính phân vị (0..1) theo phương pháp nearest-rank trên dãy đã sắp xếp."""
    if not values:
        raise ValueError("Cần ít nhất một mẫu latency để tính phân vị.")
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, math.ceil(q * len(ordered)) - 1))
    return ordered[index]


def compute_latency_stats(samples: Sequence[float]) -> LatencyStats:
    if not samples:
        raise ValueError("Không có mẫu latency nào.")
    ordered = sorted(samples)
    return LatencyStats(
        count=len(ordered),
        mean_s=sum(ordered) / len(ordered),
        p90_s=percentile(ordered, 0.9),
        min_s=ordered[0],
        max_s=ordered[-1],
    )


def extract_latencies(path: Path) -> list[float]:
    """Lấy danh sách latency_s hợp lệ từ một file transcript JSONL."""
    values: list[float] = []
    for row in read_transcript(path):
        if row.get("role") == "latency" and isinstance(row.get("latency_s"), (int, float)):
            values.append(float(row["latency_s"]))
    return values


def expand_transcript_paths(raw_paths: Sequence[str]) -> list[Path]:
    """Mở rộng glob (hỗ trợ cả PowerShell lẫn bash) và giữ thứ tự duy nhất."""
    resolved: list[Path] = []
    seen: set[Path] = set()
    for raw in raw_paths:
        matches = sorted(glob.glob(raw)) if glob.has_magic(raw) else [raw]
        for match in matches:
            path = Path(match)
            if path.is_file() and path not in seen:
                seen.add(path)
                resolved.append(path)
    return resolved
