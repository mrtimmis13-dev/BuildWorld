import pygame

from json_handler import *
from config import *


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

register_block("air.json")
register_block("grass.json")
register_block("dirt.json")
register_block("stone.json")
register_block("cobblestone.json")
register_block("planks.json")



