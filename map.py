import pygame
from settings import TILE_SIZE

# Layout map sederhana: X = obstacle, . = kosong
MAP_LAYOUT = [
    "XXXXXXXXXXXXXXXXXXXXXXXX",
    "X......................X",
    "X......................X",
    "X......XXXX............X",
    "X......................X",
    "X..........XXXXX.......X",
    "X......................X",
    "X......................X",
    "X......................X",
    "XXXXXXXXXXXXXXXXXXXXXXXX",
]

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, groups):
        super().__init__(groups)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill((120, 72, 48)) # coklat: misal pagar/pohon
        self.rect = self.image.get_rect(topleft=pos)
        
def create_map(all_sprites_group, obstacle_sprites_group):
    for row_index, row in enumerate(MAP_LAYOUT):
        for col_index, cell in enumerate(row):
            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE
            
            if cell == "X":
                Tile(
                    pos=(x, y),
                    groups=[all_sprites_group, obstacle_sprites_group]
                )