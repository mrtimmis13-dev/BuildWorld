import pygame

from scripts.config import *

pygame.mixer.pre_init(44100, -16, 2, 512)  # меньше задержка звука [0.6.2]

def play_sound(sound_play):
    sound = pygame.mixer.Sound(f'recources/assets/sounds/{sound_play}')
    sound.set_volume(SOUND_VOLUME)
    sound.play()