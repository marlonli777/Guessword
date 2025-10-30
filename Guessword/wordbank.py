# -*- coding: utf-8 -*-

import os
import random
from typing import List
from config import WORDS_FILE, FALLBACK_WORDS

class WordBank:
    def __init__(self, path: str = WORDS_FILE):
        self.path = path
        self.words: List[str] = self._load()

    def _load(self) -> List[str]:
        words: List[str] = []
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    for line in f:
                        w = line.strip().lower()
                        if w.isalpha() and len(w) >= 3:
                            words.append(w)
            except Exception:
                words = []
        if not words:
            print("[WordBank] words.txt 缺失/无效，使用内置词库。")
            words = FALLBACK_WORDS[:]
        return words

    @staticmethod
    def _unique_letters(word: str) -> bool:
        return len(set(word)) == len(word)

    def pick(self, min_len: int, max_len: int, hard_mode: bool, rng: random.Random) -> str:
        candidates = [w for w in self.words if min_len <= len(w) <= max_len]
        if hard_mode:
            candidates = [w for w in candidates if self._unique_letters(w)]
        if not candidates:  # 兜底
            candidates = self.words if not hard_mode else [w for w in self.words if self._unique_letters(w)] or self.words
        return rng.choice(candidates)
