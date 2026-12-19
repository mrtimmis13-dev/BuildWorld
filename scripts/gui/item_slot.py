import pygame

from scripts.window import *
from scripts.level.blocks.block import *
from scripts.config import *

def slot(block_id, x, y):
    screen.blit(Blocks[block_id].texture, ((WIDTH_SCREEN - 770) + (x * 80), (HEIGHT_SCREEN - 85) - y))