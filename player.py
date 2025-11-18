import pygame
from settings import TILE_SIZE

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, obstacle_sprites, gender: str = "male"):
        super().__init__(groups)
        
        # warna beda dikit biar kerasa gender (sementara, nanti ganti sprite beneran)
        if gender == "female":
            base_color = (80, 20, 140) # ungu tua
        else:
            base_color = (20, 20, 80) # biru tua
        
        # please update to sprite
        self.image = pygame.Surface(( TILE_SIZE * 0.8, TILE_SIZE * 0.8 ))
        self.image.fill(base_color)
        self.rect = self.image.get_rect(center=pos)
        
        # Posisi float biar gerakan halus
        self.pos = pygame.math.Vector2(self.rect.center)
        
        # movement
        self.direction = pygame.math.Vector2()
        self.speed = 200  # pixel per detik
        
        # arah hadap (buat nanti kalau pakai sprite)
        self.facing = "down"
        
        # collision
        self.obstacle_sprites = obstacle_sprites
        
    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.direction.x = 0
        self.direction.y = 0
        
        if keys[pygame.K_w]:
            self.direction.y = -1
        if keys[pygame.K_s]:
            self.direction.y = 1
        if keys[pygame.K_a]:
            self.direction.x = -1
        if keys[pygame.K_d]:
            self.direction.x = 1
            
        if self.direction.length_squared() > 0:
            self.direction = self.direction.normalize()
        
    def move(self, dt):
        # gerak di x axis dulu
        self.pos.x += self.direction.x * self.speed * dt
        self.rect.centerx = round(self.pos.x)
        self.collision("horizontal")
        
        # lalu y axis
        self.pos.y += self.direction.y * self.speed * dt
        self.rect.centery = round(self.pos.y)
        self.collision("vertical")
        
    def collision(self, direction):
        for sprite in self.obstacle_sprites:
            if sprite.rect.colliderect(self.rect):
                if direction == 'horizontal':
                    if self.direction.x > 0:  # gerak ke kanan
                        self.rect.right = sprite.rect.left
                    if self.direction.x < 0: # gerak ke kiri
                        self.rect.left = sprite.rect.right
                    self.pos.x = self.rect.centerx
                if direction == 'vertical':
                    if self.direction.y > 0:   # ke bawah
                        self.rect.bottom = sprite.rect.top
                    if self.direction.y < 0:   # ke atas
                        self.rect.top = sprite.rect.bottom
                    self.pos.y = self.rect.centery
    
    def update(self, dt):
        self.handle_input()
        self.move(dt)
        