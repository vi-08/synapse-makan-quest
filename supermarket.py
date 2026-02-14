"""
Supermarket state - similar to hawker but with different foods
(This is a simplified version - you can expand with full map like hawker)
"""
import pygame
from states.state import State
from settings import *

class SupermarketState(State):
    def __init__(self, game):
        super().__init__(game)
        self.mouse_pos = (0, 0)
        
        # Simple grid layout for foods
        self.food_buttons = {}
        foods = {k: v for k, v in FOOD_DATABASE.items() if v['location'] == 'supermarket'}
        
        y = 200
        for food_id, food_data in foods.items():
            rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, y, 400, 80)
            self.food_buttons[food_id] = rect
            y += 100
        
        self.back_button = pygame.Rect(50, SCREEN_HEIGHT - 70, 200, 50)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Check food selection
            for food_id, rect in self.food_buttons.items():
                if rect.collidepoint(event.pos):
                    # Add food directly (not customizable in supermarket)
                    self.game.add_food(food_id)
                    # Go to quiz
                    self.game.change_state(GAME_STATES['QUIZ'])
            
            # Back button
            if self.back_button.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['LOCATION_SELECT'])
    
    def draw(self, screen):
        screen.fill((200, 200, 220))
        
        # Title
        self.draw_text(screen, "Supermarket", (SCREEN_WIDTH // 2, 60),
                      self.font_title, COLORS['blue'], center=True)
        
        self.draw_text(screen, "Select healthy packaged foods", 
                      (SCREEN_WIDTH // 2, 120),
                      self.font_medium, COLORS['black'], center=True)
        
        # Food buttons
        for food_id, rect in self.food_buttons.items():
            food = FOOD_DATABASE[food_id]
            is_hovered = rect.collidepoint(self.mouse_pos)
            
            self.draw_button(screen, rect, "", COLORS['green'], is_hovered)
            
            # Food info
            self.draw_text(screen, food['name'], 
                          (rect.centerx, rect.centery - 15),
                          self.font_medium, COLORS['white'], center=True)
            
            nutr_text = f"{food['calories']} cal | {food['protein']}g protein"
            self.draw_text(screen, nutr_text, 
                          (rect.centerx, rect.centery + 15),
                          self.font_small, COLORS['white'], center=True)
        
        # Back button
        back_hover = self.back_button.collidepoint(self.mouse_pos)
        self.draw_button(screen, self.back_button, "Back", 
                        COLORS['red'], back_hover)
