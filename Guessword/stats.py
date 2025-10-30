# -*- coding: utf-8 -*-

import json
import os
from typing import Optional, Dict
from config import STATS_FILE

class Stats:
    def __init__(self, path: str = STATS_FILE):
        self.path = path
        self.data: Dict[str, Optional[float]] = {
            "games": 0, "wins": 0, "current_streak": 0, "best_streak": 0,
            "best_time": None, "guesses": 0, "hits": 0
        }
        self._load()

    def _load(self) -> None:
        if os.path.exists(self.path):
            try:
                with open(self.path, "r", encoding="utf-8") as f:
                    obj = json.load(f)
                if isinstance(obj, dict):
                    self.data.update(obj)
                else:
                    raise ValueError("stats not dict")
            except Exception:
                print("[Stats] stats.json 损坏，已重置为默认。")
                self._save()
        else:
            self._save()

    def _save(self) -> None:
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
        except Exception:
            print("[Stats] 无法写入 stats.json（非致命）。")

    # —— 记录接口 ——
    def record_start(self) -> None:
        self.data["games"] += 1
        self._save()

    def record_guess(self, hit: bool) -> None:
        self.data["guesses"] += 1
        if hit:
            self.data["hits"] += 1

    def record_win(self, elapsed: float) -> None:
        self.data["wins"] += 1
        self.data["current_streak"] += 1
        self.data["best_streak"] = max(self.data["best_streak"], self.data["current_streak"])
        bt = self.data["best_time"]
        if bt is None or elapsed < float(bt):
            self.data["best_time"] = round(float(elapsed), 2)
        self._save()

    def record_loss(self) -> None:
        self.data["current_streak"] = 0
        self._save()

    # —— 派生指标 ——
    def accuracy(self) -> float:
        g = max(1, int(self.data["guesses"]))
        return float(self.data["hits"]) / g * 100.0

    def summary(self) -> str:
        g = max(1, int(self.data["games"]))
        wr = float(self.data["wins"]) / g * 100.0
        acc = self.accuracy()
        bt = self.data["best_time"]
        bt_str = f"{bt:.2f}s" if isinstance(bt, (int, float)) else "—"
        return (f"Games:{int(self.data['games'])} Wins:{int(self.data['wins'])} "
                f"WinRate:{wr:.1f}% BestStreak:{int(self.data['best_streak'])} "
                f"Acc:{acc:.1f}% Fastest:{bt_str}")
