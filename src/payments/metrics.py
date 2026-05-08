import time
from collections import Counter


def _now_ms() -> int:
    """Current unix time in milliseconds."""
    return int(time.time() * 1000)


def _percentile_from_counter(counter: Counter, pct: float) -> float:
    """Estimate a percentile from a Counter of latencies."""
    total = sum(counter.values())
    if total == 0:
        return 0.0
    target = total * pct
    running = 0
    for value, count in sorted(counter.items()):
        running += count
        if running >= target:
            return float(value)
    return 0.0


class LatencyTracker:
    def __init__(self):
        self.samples: list[int] = []

    def record(self, latency_ms: int) -> None:
        self.samples.append(latency_ms)

    def snapshot(self) -> dict:
        snap: dict[str, float] = {}
        if not self.samples:
            return snap
        snap.put("count", len(self.samples))
        snap.put("mean", sum(self.samples) / len(self.samples))
        return snap

    def reset(self) -> None:
        self.samples = []
