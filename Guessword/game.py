# -*- coding: utf-8 -*-

import random
import time
import sys
from typing import Dict

from config import DIFFICULTY, ASCII_STAGES
from wordbank import WordBank
from stats import Stats
from models import Player, Round

def supports_color() -> bool:
    try:
        return sys.stdout.isatty()
    except Exception:
        return False

def color(txt: str, code: str) -> str:
    return f"\033[{code}m{txt}\033[0m" if supports_color() else txt

def sep() -> None:
    print("\n" + "-" * 60 + "\n")

class Game:
    def __init__(self, player: Player, stats: Stats, bank: WordBank):
        self.player = player
        self.stats = stats
        self.bank = bank
        self.hard_mode = False  # 密词是否“无重复字母”

    # —— 菜单 ——
    def _choose_difficulty(self) -> Dict[str, int]:
        print("Choose difficulty:")
        for k, v in DIFFICULTY.items():
            print(f"  {k}. {v['name']} (Lives={v['lives']}, WordLen={v['min_len']}-{v['max_len']})")
        while True:
            ans = input("Enter 1/2/3/4: ").strip()
            if ans in DIFFICULTY:
                return DIFFICULTY[ans]
            print("Invalid. Try again.")

    def _choose_mode(self) -> str:
        print("\nModes: [N]ormal  [D]aily  [H]ard toggle (now: %s)" % ("ON" if self.hard_mode else "OFF"))
        while True:
            s = input("Enter N/D/H: ").strip().lower()
            if s in ("n", "d"):
                return s
            if s == "h":
                self.hard_mode = not self.hard_mode
                print(f"Hard Mode -> {'ON' if self.hard_mode else 'OFF'}")
            else:
                print("Invalid.")

    def _rng_for(self, mode: str, diff_name: str) -> random.Random:
        if mode == "d":
            seed = f"{time.strftime('%Y-%m-%d')}:{diff_name}:{self.hard_mode}"
            return random.Random(seed)
        return random.Random()

    # —— 渲染与循环 ——
    def _render(self, rnd: Round, diff_name: str) -> None:
        # 用“已犯错次数”映射 ASCII 阶段；不同难度的起始生命也能正确显示
        idx = min(rnd.wrongs(), len(ASCII_STAGES) - 1)
        print(ASCII_STAGES[idx])
        used = " ".join(sorted(rnd.guessed)) or "—"
        print(f"[{diff_name}] Lives:{rnd.lives} | Used:{used} | Hint:{rnd.hint_used}")
        print(f"Word: {color(rnd.mask(),'36')}")

    def play(self) -> None:
        print(color("=== Hangman Plus ===", "35"))
        print(self.stats.summary())
        while True:
            cfg = self._choose_difficulty()
            mode = self._choose_mode()
            rng  = self._rng_for(mode, cfg["name"])

            secret = self.bank.pick(cfg["min_len"], cfg["max_len"], self.hard_mode, rng)
            rnd = Round(secret=secret, lives=cfg["lives"])

            # 开局友好：若存在，则优先揭示一个常见元音
            for seed in ("e", "a", "o"):
                if seed in secret:
                    rnd.revealed.add(seed)
                    break

            self.stats.record_start()
            print("\n单字母猜测；命令：!hint（扣1命）  !quit（退出）")
            while True:
                sep()
                self._render(rnd, cfg["name"])

                if rnd.won():
                    t = rnd.elapsed()
                    print(color(f"\n🎉 WIN! {secret.upper()}  | Time {t:.2f}s", "32"))
                    self.player.current_streak += 1
                    self.stats.record_win(t)
                    break

                if rnd.lost():
                    print(color(f"\n💀 LOSE. Word was {secret.upper()}", "31"))
                    self.player.current_streak = 0
                    self.stats.record_loss()
                    break

                raw = input("Your guess: ").strip().lower()
                if raw == "!quit":
                    print("Bye!")
                    return
                if raw == "!hint":
                    r = rnd.use_hint()
                    print("Hint unavailable." if r is None else f"Hint -> {r.upper()} (-1 life)")
                    continue

                res = rnd.guess(raw)
                if res is True:
                    print(color("✓ Correct", "32"))
                    self.stats.record_guess(True)
                elif res is False:
                    print(color("✗ Wrong", "31"))
                    self.stats.record_guess(False)
                else:
                    print(color("无效或重复输入：请输入一个新的英文字母。", "33"))

            again = input("\nPlay again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing!")
                break
