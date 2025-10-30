# -*- coding: utf-8 -*-

import random
import time
from dataclasses import dataclass, field
from typing import Set, Optional

@dataclass
class Player:
    name: str
    current_streak: int = 0

@dataclass
class Round:
    secret: str
    lives: int
    guessed: Set[str] = field(default_factory=set)
    revealed: Set[str] = field(default_factory=set)
    hint_used: bool = False
    start_ts: float = field(default_factory=time.time)
    max_lives: int = field(init=False)  # 记录开局生命

    def __post_init__(self):
        self.max_lives = self.lives

    def mask(self) -> str:
        """返回形如 'p y _ h o n' 的显示字符串。"""
        return " ".join(c if c in self.revealed else "_" for c in self.secret)

    def wrongs(self) -> int:
        """已犯错（含 hint 扣命）次数 = 起始生命 - 当前生命"""
        return max(0, self.max_lives - self.lives)

    def _remaining(self) -> set[str]:
        return set(self.secret) - self.revealed

    def use_hint(self) -> Optional[str]:
        """使用一次性提示：随机揭示一个未揭示字母并扣 1 命。若不可用返回 None。"""
        if self.hint_used or self.lives <= 1:
            return None
        choices = list(self._remaining())
        if not choices:
            return None
        ch = random.choice(choices)
        self.revealed.add(ch)
        self.hint_used = True
        self.lives -= 1
        return ch

    def guess(self, ch: str) -> Optional[bool]:
        """
        处理一次猜测：
        - True：猜中；False：猜错（扣 1 命）；None：无效/重复（不扣命、不计次数）
        """
        ch = ch.lower()
        if not (len(ch) == 1 and ch.isalpha()):
            return None
        if ch in self.guessed:
            return None
        self.guessed.add(ch)
        if ch in self.secret:
            self.revealed.add(ch)
            return True
        self.lives -= 1
        return False

    def won(self) -> bool:
        return set(self.secret) == self.revealed

    def lost(self) -> bool:
        return self.lives <= 0

    def elapsed(self) -> float:
        return time.time() - self.start_ts
