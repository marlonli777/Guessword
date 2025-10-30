# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import random, time
from typing import Optional

from config import DIFFICULTY, ASCII_STAGES
from wordbank import WordBank
from stats import Stats
from models import Player, Round

def rng_for(daily: bool, diff_name: str, hard: bool) -> random.Random:
    """Daily 模式用“日期+难度+硬核”作为随机种子，保证当天一致。"""
    if daily:
        seed = f"{time.strftime('%Y-%m-%d')}:{diff_name}:{hard}"
        return random.Random(seed)
    return random.Random()

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Guessword")
        self.geometry("600x520")
        self.resizable(False, False)

        # 核心组件
        self.bank = WordBank()
        self.stats = Stats()
        self.player = Player("Player")
        self.rnd: Optional[Round] = None

        # 控件状态
        self.diff_var  = tk.StringVar(value="2")   # 默认 Medium
        self.hard_var  = tk.BooleanVar(value=False)
        self.daily_var = tk.BooleanVar(value=False)

        self._build_ui()
        self._new_round()

    # ---------- UI ----------
    def _build_ui(self):
        top = ttk.Frame(self); top.pack(fill="x", padx=12, pady=8)

        ttk.Label(top, text="Difficulty:").pack(side="left")
        diff_values = [("1","Easy"),("2","Medium"),("3","Hard"),("4","Insane")]
        self.diff_menu = ttk.Combobox(
            top, width=10, state="readonly",
            values=[f"{k}-{name}" for k,name in diff_values]
        )
        self.diff_menu.current(1)  # Medium
        self.diff_menu.pack(side="left", padx=6)
        self.diff_menu.bind("<<ComboboxSelected>>", lambda e: self._parse_diff_combo())

        ttk.Checkbutton(top, text="Hard Mode (no repeated letters)",
                        variable=self.hard_var).pack(side="left", padx=8)
        ttk.Checkbutton(top, text="Daily", variable=self.daily_var).pack(side="left", padx=8)
        ttk.Button(top, text="Start/New", command=self._new_round).pack(side="right")

        self.stats_label = ttk.Label(self, text=self.stats.summary())
        self.stats_label.pack(fill="x", padx=12)

        mid = ttk.Frame(self); mid.pack(fill="both", expand=True, padx=12, pady=10)
        self.word_lbl  = ttk.Label(mid, text="_ _ _ _", font=("Consolas", 26))
        self.word_lbl.pack(pady=8)

        self.lives_lbl = ttk.Label(mid, text="Lives: -")
        self.lives_lbl.pack()

        self.used_lbl  = ttk.Label(mid, text="Used: —")
        self.used_lbl.pack()

        # ASCII 小人（等宽字体）
        self.ascii_lbl = tk.Label(
            mid,
            text=ASCII_STAGES[0],
            font=("Courier New", 10),
            justify="left",
            anchor="w"
        )
        self.ascii_lbl.pack(pady=8, fill="both", expand=True)

        entry_row = ttk.Frame(self); entry_row.pack(fill="x", padx=12, pady=8)
        ttk.Label(entry_row, text="Your guess:").pack(side="left")
        self.entry = ttk.Entry(entry_row, width=8)
        self.entry.pack(side="left", padx=6)
        self.entry.bind("<Return>", lambda e: self._on_guess())
        ttk.Button(entry_row, text="Guess", command=self._on_guess).pack(side="left")
        ttk.Button(entry_row, text="Hint (-1 life)", command=self._on_hint).pack(side="left", padx=6)

        self.msg = ttk.Label(self, text="", foreground="#888")
        self.msg.pack(fill="x", padx=12)

        self.footer = ttk.Label(self, text="Commands: type a single letter; use Hint once per round.")
        self.footer.pack(fill="x", padx=12, pady=(4,10))

    def _parse_diff_combo(self):
        # "2-Medium" -> "2"
        k = (self.diff_menu.get().split("-",1)[0] or "2").strip()
        self.diff_var.set(k)

    # ---------- Round control ----------
    def _new_round(self):
        k = self.diff_var.get()
        if k not in DIFFICULTY: k = "2"
        cfg = DIFFICULTY[k]
        rng = rng_for(self.daily_var.get(), cfg["name"], self.hard_var.get())
        secret = self.bank.pick(cfg["min_len"], cfg["max_len"], self.hard_var.get(), rng)
        self.rnd = Round(secret=secret, lives=cfg["lives"])

        # 开局友好：如果有，就先揭示一个常见元音
        for seed in ("e","a","o"):
            if seed in secret:
                self.rnd.revealed.add(seed)
                break

        self.stats.record_start()
        self._msg(f"New round started on {cfg['name']}.")
        self._refresh()

    def _refresh(self):
        self.stats_label.config(text=self.stats.summary())
        self.word_lbl.config(text=self.rnd.mask())
        self.lives_lbl.config(text=f"Lives: {self.rnd.lives}  " + "❤"*self.rnd.lives)
        used = " ".join(sorted(self.rnd.guessed)) if self.rnd.guessed else "—"
        self.used_lbl.config(text=f"Used: {used}")

        # 根据已犯错次数更新 ASCII 小人
        idx = min(self.rnd.wrongs(), len(ASCII_STAGES) - 1)
        self.ascii_lbl.config(text=ASCII_STAGES[idx])

        self.entry.focus_set()

    def _on_guess(self):
        s = self.entry.get().strip().lower()
        self.entry.delete(0, "end")
        if not s:
            return
        res = self.rnd.guess(s)
        if res is True:
            self.stats.record_guess(True)
            self._msg("✓ Correct")
        elif res is False:
            self.stats.record_guess(False)
            self._msg("✗ Wrong")
        else:
            self._msg("Invalid or repeated input. Enter ONE new letter [a-z].")
        self._check_end()
        self._refresh()

    def _on_hint(self):
        ch = self.rnd.use_hint()
        if ch is None:
            self._msg("Hint not available (maybe used already, no lives, or nothing left).")
        else:
            self._msg(f"Hint reveals: {ch.upper()} (-1 life)")
        self._check_end()
        self._refresh()

    def _check_end(self):
        if self.rnd.won():
            t = self.rnd.elapsed()
            self.stats.record_win(t)
            messagebox.showinfo("You win!", f"The word was: {self.rnd.secret.upper()}\nTime: {t:.2f}s")
        elif self.rnd.lost():
            self.stats.record_loss()
            messagebox.showinfo("You lose", f"The word was: {self.rnd.secret.upper()}")

    def _msg(self, s: str):
        self.msg.config(text=s)

def main():
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()
