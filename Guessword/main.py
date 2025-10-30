# -*- coding: utf-8 -*-

from game import Game
from stats import Stats
from wordbank import WordBank
from models import Player

def main():
    name = input("Enter your name (or press Enter): ").strip() or "Player"
    Game(Player(name), Stats(), WordBank()).play()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Bye!")
