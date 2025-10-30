# -*- coding: utf-8 -*-


# 外部文件名（放在项目根目录）
WORDS_FILE = "words.txt"
STATS_FILE = "stats.json"

# 内置后备词库（当 words.txt 缺失/无效时使用）
FALLBACK_WORDS = [
    "python","variable","function","integer","boolean","string","loop",
    "iterator","package","module","testing","exception","recursion",
    "optimize","algorithm","inheritance","polymorphism","encapsulation",
    "abstraction","random","computation","university","assignment",
    "container","visualisation","persist","feature","robust","stability"
]

# 难度设置（生命值 & 密词长度范围）
DIFFICULTY = {
    "1": {"name": "Easy",   "lives": 7, "min_len": 3, "max_len": 6},
    "2": {"name": "Medium", "lives": 6, "min_len": 5, "max_len": 8},
    "3": {"name": "Hard",   "lives": 5, "min_len": 7, "max_len": 12},
    "4": {"name": "Insane", "lives": 4, "min_len": 8, "max_len": 20},
}

# ASCII 阶段：从“空架子”到“满人”（错一次前进一步）
ASCII_STAGES = [
    r"""
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
    """,
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========
    """,
]
