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

Blocks = {

    get_id("air.json"): Block("air.json"),
    get_id("grass.json"): Block("grass.json"),
    get_id("dirt.json"): Block("dirt.json"),
    get_id("stone.json"): Block("stone.json"),
    get_id("cobblestone.json"): Block("cobblestone.json"),
    get_id("planks.json"): Block("planks.json")

}
