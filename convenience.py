"""
Convenience store state
(Similar structure to supermarket - simplified for demo)
"""
import pygame
from states.state import State
from settings import *

# Import SupermarketState since they share similar structure
from states.supermarket import SupermarketState

class ConvenienceState(SupermarketState):
    def __init__(self, game):
        super().__init__(game)
        
        # Override with convenience store foods
        self.food_buttons = {}
        foods = {k: v for k, v in FOOD_DATABASE.items() if v['location'] == 'convenience'}
        
        y = 200
        for food_id, food_data in foods.items():
            rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, y, 400, 80)
            self.food_buttons[food_id] = rect
            y += 100
    
    def draw(self, screen):
        screen.fill((180, 220, 180))
        
        # Title
        self.draw_text(screen, "Convenience Store", (SCREEN_WIDTH // 2, 60),
                      self.font_title, COLORS['green'], center=True)
        
        self.draw_text(screen, "Quick grab-and-go options", 
                      (SCREEN_WIDTH // 2, 120),
                      self.font_medium, COLORS['black'], center=True)
        
        # Food buttons
        for food_id, rect in self.food_buttons.items():
            food = FOOD_DATABASE[food_id]
            is_hovered = rect.collidepoint(self.mouse_pos)
            
            self.draw_button(screen, rect, "", COLORS['blue'], is_hovered)
            
            # Food info
            self.draw_text(screen, food['name'], 
                          (rect.centerx, rect.centery - 15),
                          self.font_medium, COLORS['white'], center=True)
            
            nutr_text = f"{food['calories']} cal | {food['sodium']}mg sodium"
            self.draw_text(screen, nutr_text, 
                          (rect.centerx, rect.centery + 15),
                          self.font_small, COLORS['white'], center=True)
        
        # Back button
        back_hover = self.back_button.collidepoint(self.mouse_pos)
        self.draw_button(screen, self.back_button, "Back", 
                        COLORS['red'], back_hover)
