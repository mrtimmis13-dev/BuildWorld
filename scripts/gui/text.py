import pygame

from scripts.window import *

def text_draw(title, x, y):
    text = pygame.font.SysFont("arial", 30)
    text_set = text.render(title, True, (0, 0, 0))
    screen.blit(text_set, (x, y))