"""
Hawker centre exploration state with player movement
"""
import pygame
from states.state import State
from settings import *
from player import Player

class HawkerState(State):
    def __init__(self, game):
        super().__init__(game)
        self.tilemap = HAWKER_MAP
        self.player = Player(128, 128)
        self.camera_offset = [0, 0]
        
        # Food stalls - positions of food items
        self.food_stalls = {
            'chicken_rice': {'pos': (2, 2), 'name': 'Chicken Rice Stall'},
            'char_kway_teow': {'pos': (6, 2), 'name': 'Char Kway Teow Stall'},
            'mixed_veg_rice': {'pos': (10, 2), 'name': 'Mixed Veg Stall'},
        }
        
        self.selected_stall = None
        self.show_menu = False
        self.back_button = pygame.Rect(SCREEN_WIDTH - 160, 10, 150, 40)
        self.mouse_pos = (0, 0)
        
    def enter(self):
        """Reset player position when entering"""
        self.player.rect.x = 128
        self.player.rect.y = 128
        self.show_menu = False
        self.selected_stall = None
    
    def get_nearby_stall(self):
        """Check if player is near a food stall"""
        player_tile_x = self.player.rect.centerx // TILE_SIZE
        player_tile_y = self.player.rect.centery // TILE_SIZE
        
        for food_id, stall in self.food_stalls.items():
            stall_x, stall_y = stall['pos']
            # Check if player is adjacent
            if abs(player_tile_x - stall_x) <= 1 and abs(player_tile_y - stall_y) <= 1:
                return food_id
        
        return None
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e or event.key == pygame.K_SPACE:
                # Interact with nearby stall
                nearby = self.get_nearby_stall()
                if nearby:
                    self.selected_stall = nearby
                    self.show_menu = True
            
            if event.key == pygame.K_ESCAPE:
                self.show_menu = False
                self.selected_stall = None
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.back_button.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['LOCATION_SELECT'])
            
            # Handle food selection from menu
            if self.show_menu and self.selected_stall:
                # Select food button
                select_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 450, 200, 50)
                if select_rect.collidepoint(event.pos):
                    food = FOOD_DATABASE[self.selected_stall]
                    if food['customizable']:
                        # Go to customization
                        self.game.current_food = self.selected_stall
                        self.game.change_state(GAME_STATES['CUSTOMIZE'])
                    else:
                        # Add directly
                        self.game.add_food(self.selected_stall)
                        self.show_menu = False
                        self.selected_stall = None
                
                # Close button
                close_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 510, 200, 40)
                if close_rect.collidepoint(event.pos):
                    self.show_menu = False
                    self.selected_stall = None
    
    def update(self, dt):
        """Update hawker state"""
        if not self.show_menu:
            self.player.update(dt, self.tilemap)
            
            # Update camera to follow player
            self.camera_offset[0] = self.player.rect.centerx - SCREEN_WIDTH // 2
            self.camera_offset[1] = self.player.rect.centery - SCREEN_HEIGHT // 2
            
            # Clamp camera
            map_width = len(self.tilemap[0]) * TILE_SIZE
            map_height = len(self.tilemap) * TILE_SIZE
            self.camera_offset[0] = max(0, min(self.camera_offset[0], map_width - SCREEN_WIDTH))
            self.camera_offset[1] = max(0, min(self.camera_offset[1], map_height - SCREEN_HEIGHT))
    
    def draw(self, screen):
        """Draw hawker centre"""
        screen.fill((180, 160, 120))  # Floor color
        
        # Draw tilemap
        for y, row in enumerate(self.tilemap):
            for x, tile in enumerate(row):
                rect = pygame.Rect(x * TILE_SIZE - self.camera_offset[0],
                                  y * TILE_SIZE - self.camera_offset[1],
                                  TILE_SIZE, TILE_SIZE)
                
                # Draw tile
                if tile == 1:  # Wall
                    pygame.draw.rect(screen, (100, 80, 60), rect)
                    pygame.draw.rect(screen, (60, 50, 40), rect, 2)
                elif tile == 2:  # Food stall
                    pygame.draw.rect(screen, (220, 180, 140), rect)
                    pygame.draw.rect(screen, (180, 140, 100), rect, 2)
                elif tile == 3:  # Exit
                    pygame.draw.rect(screen, (100, 200, 100), rect)
                else:  # Floor
                    pygame.draw.rect(screen, (200, 180, 150), rect)
                    pygame.draw.rect(screen, (180, 160, 130), rect, 1)
        
        # Draw food stall labels
        for food_id, stall in self.food_stalls.items():
            x, y = stall['pos']
            label_x = x * TILE_SIZE - self.camera_offset[0] + TILE_SIZE // 2
            label_y = y * TILE_SIZE - self.camera_offset[1] - 10
            self.draw_text(screen, stall['name'], (label_x, label_y),
                          self.font_small, COLORS['black'], center=True)
        
        # Draw player
        self.player.draw(screen, self.camera_offset)
        
        # Draw interaction prompt
        nearby = self.get_nearby_stall()
        if nearby and not self.show_menu:
            prompt_text = "Press E to interact"
            text_surf = self.font_small.render(prompt_text, True, COLORS['white'])
            text_rect = text_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
            
            # Background for prompt
            bg_rect = text_rect.inflate(20, 10)
            pygame.draw.rect(screen, COLORS['ui_bg'], bg_rect, border_radius=5)
            screen.blit(text_surf, text_rect)
        
        # Draw food menu overlay
        if self.show_menu and self.selected_stall:
            self.draw_food_menu(screen)
        
        # Draw UI overlay
        ui_rect = pygame.Rect(0, 0, SCREEN_WIDTH, 60)
        pygame.draw.rect(screen, (0, 0, 0, 128), ui_rect)
        
        # Title
        self.draw_text(screen, "Hawker Centre", (20, 15),
                      self.font_large, COLORS['yellow'])
        
        # Instructions
        instructions = "WASD/Arrows: Move | E: Interact"
        self.draw_text(screen, instructions, (20, 45),
                      self.font_small, COLORS['white'])
        
        # Back button
        back_hover = self.back_button.collidepoint(self.mouse_pos)
        self.draw_button(screen, self.back_button, "Back", 
                        COLORS['red'], back_hover)
    
    def draw_food_menu(self, screen):
        """Draw food selection menu"""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Menu panel
        menu_rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, 100, 600, 500)
        self.draw_panel(screen, menu_rect)
        
        # Food info
        food = FOOD_DATABASE[self.selected_stall]
        y = menu_rect.y + 30
        
        self.draw_text(screen, food['name'], (menu_rect.centerx, y),
                      self.font_large, COLORS['yellow'], center=True)
        
        y += 60
        nutrition_info = [
            f"Calories: {food['calories']} kcal",
            f"Sodium: {food['sodium']} mg",
            f"Cholesterol: {food['cholesterol']} mg",
            f"Protein: {food['protein']} g"
        ]
        
        for info in nutrition_info:
            self.draw_text(screen, info, (menu_rect.centerx, y),
                          self.font_medium, COLORS['white'], center=True)
            y += 35
        
        # Customization note
        if food['customizable']:
            y += 20
            self.draw_text(screen, "This item can be customized!", 
                          (menu_rect.centerx, y),
                          self.font_small, COLORS['green'], center=True)
            self.draw_text(screen, "(AI will provide nutrition tips)", 
                          (menu_rect.centerx, y + 20),
                          self.font_small, COLORS['white'], center=True)
        
        # Buttons
        select_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 450, 200, 50)
        close_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 510, 200, 40)
        
        select_hover = select_rect.collidepoint(self.mouse_pos)
        close_hover = close_rect.collidepoint(self.mouse_pos)
        
        select_text = "Customize" if food['customizable'] else "Select"
        self.draw_button(screen, select_rect, select_text, 
                        COLORS['green'], select_hover)
        self.draw_button(screen, close_rect, "Close", 
                        COLORS['red'], close_hover)
