"""
Player character with movement
"""
import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = PLAYER_SPEED
        
        # Simple visual
        self.color = (255, 200, 100)
        
    def input(self):
        """Handle player input"""
        keys = pygame.key.get_pressed()
        
        # Movement
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.direction.y = -1
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.direction.y = 1
        else:
            self.direction.y = 0
        
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.direction.x = -1
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.direction.x = 1
        else:
            self.direction.x = 0
        
        # Normalize diagonal movement
        if self.direction.magnitude() > 0:
            self.direction = self.direction.normalize()
    
    def move(self, dt, tilemap):
        """Move player with collision detection"""
        # Move horizontally
        if self.direction.x != 0:
            self.rect.x += self.direction.x * self.speed * dt
            if self.check_collision(tilemap):
                if self.direction.x > 0:  # Moving right
                    self.rect.right = ((self.rect.right // TILE_SIZE) * TILE_SIZE)
                else:  # Moving left
                    self.rect.left = ((self.rect.left // TILE_SIZE) + 1) * TILE_SIZE
        
        # Move vertically
        if self.direction.y != 0:
            self.rect.y += self.direction.y * self.speed * dt
            if self.check_collision(tilemap):
                if self.direction.y > 0:  # Moving down
                    self.rect.bottom = ((self.rect.bottom // TILE_SIZE) * TILE_SIZE)
                else:  # Moving up
                    self.rect.top = ((self.rect.top // TILE_SIZE) + 1) * TILE_SIZE
    
    def check_collision(self, tilemap):
        """Check if player collides with obstacles"""
        # Get tiles player overlaps with
        left_tile = self.rect.left // TILE_SIZE
        right_tile = self.rect.right // TILE_SIZE
        top_tile = self.rect.top // TILE_SIZE
        bottom_tile = self.rect.bottom // TILE_SIZE
        
        # Bounds check
        if (top_tile < 0 or bottom_tile >= len(tilemap) or
            left_tile < 0 or right_tile >= len(tilemap[0])):
            return True
        
        # Check tiles
        for y in range(top_tile, bottom_tile + 1):
            for x in range(left_tile, right_tile + 1):
                if y < len(tilemap) and x < len(tilemap[0]):
                    if tilemap[y][x] == 1:  # Obstacle
                        return True
        
        return False
    
    def update(self, dt, tilemap):
        """Update player"""
        self.input()
        self.move(dt, tilemap)
    
    def draw(self, screen, camera_offset=(0, 0)):
        """Draw player"""
        draw_rect = self.rect.copy()
        draw_rect.x -= camera_offset[0]
        draw_rect.y -= camera_offset[1]
        
        # Draw simple character (circle)
        pygame.draw.circle(screen, self.color, draw_rect.center, PLAYER_SIZE // 2)
        # Direction indicator
        if self.direction.magnitude() > 0:
            end_pos = (draw_rect.centerx + self.direction.x * 15,
                      draw_rect.centery + self.direction.y * 15)
            pygame.draw.line(screen, COLORS['black'], draw_rect.center, end_pos, 3)
