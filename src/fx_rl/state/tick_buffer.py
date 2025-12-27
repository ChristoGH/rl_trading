from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field


@dataclass
class Tick:
    ts_ns: int
    bid: float
    ask: float


@dataclass
class TickBuffer:
    maxlen: int
    _buf: deque[Tick] = field(default_factory=deque)

    def append(self, tick: Tick) -> None:
        if self.maxlen <= 0:
            return
        if len(self._buf) >= self.maxlen:
            self._buf.popleft()
        self._buf.append(tick)

    def to_list(self) -> list[Tick]:
        return list(self._buf)
