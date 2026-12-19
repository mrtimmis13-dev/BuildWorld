
import pygame

from scripts.json.json_handler import *
from scripts.config import *
from pathlib import Path

class Block:
    def __init__(self, file):
        square = pygame.Surface((32, 32))
        square.fill((0, 255, 0))
        self.name = get_name(file)
        full_texture = os.path.join("recources/assets/textures/blocks/", get_texture(file))
        self.texture = pygame.transform.scale(pygame.image.load(full_texture), (BLOCK_SIZE, BLOCK_SIZE))
        self.id = get_id(file)

Blocks = { }

def register_block(file):
    Blocks[get_id(file)] = Block(file)

def register_blocks():
    folder = Path("recources/data/blocks")
    files_data = {}
    for path in folder.iterdir():
        if path.is_file():
            files_data[path.name] = path.read_text(encoding="utf-8")

    # Пример использования:
    for name, content in files_data.items():
        register_block(name)
        print(f"Файл: {name}")

def get_block_name(block_id):
    return Blocks[block_id].name

def get_block_id(block_name):
    return Blocks[block_name].name

def get_blocks():
    return len(Blocks)
