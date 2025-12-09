import os
import sys
import json
import pygame

# ensure src is on path for imports
sys.path.append(os.path.dirname(__file__))

from engine.game_engine import GameEngine


def load_config():
    cfg_path = os.path.join(os.path.dirname(__file__), "config", "game_config.json")
    with open(cfg_path, "r", encoding="utf-8") as f:
        return json.load(f)["game"]


def main():
    config = load_config()
    pygame.init()
    engine = GameEngine(config)
    engine.run()
    pygame.quit()


if __name__ == '__main__':
    main()
