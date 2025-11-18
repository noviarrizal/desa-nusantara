import pygame
from settings import TILE_SIZE

class NPC(pygame.sprite.Sprite):
    def __init__(self, name, pos, groups, dialogue_lines, color=(160, 90, 40)):
        super().__init__(groups)
        self.name = name
        self.dialogue_lines = dialogue_lines

        # sementara pakai kotak berwarna
        self.image = pygame.Surface((TILE_SIZE * 0.8, TILE_SIZE * 0.8))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)

    def update(self, dt):
        # nanti bisa tambahin animasi idle, gerak dikit, dsb
        pass