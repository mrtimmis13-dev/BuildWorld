import pygame

from config import *

def play_sound(sound_play):
    sound = pygame.mixer.Sound(f'recources/assets/sounds/{sound_play}')
    sound.set_volume(SOUND_VOLUME)
    sound.play()