"""
Location selection state - choose where to shop/eat
"""
import pygame
from states.state import State
from settings import *

class LocationSelectState(State):
    def __init__(self, game):
        super().__init__(game)
        self.mouse_pos = (0, 0)
        
        # Location buttons
        button_width = 300
        button_height = 120
        spacing = 40
        start_y = 200
        
        self.locations = {
            'hawker': {
                'name': 'Hawker Centre',
                'description': 'Local food stalls with customizable meals',
                'rect': pygame.Rect(SCREEN_WIDTH // 2 - button_width - spacing // 2, 
                                   start_y, button_width, button_height),
                'state': GAME_STATES['HAWKER']
            },
            'supermarket': {
                'name': 'Supermarket',
                'description': 'Healthy packaged food options',
                'rect': pygame.Rect(SCREEN_WIDTH // 2 + spacing // 2, 
                                   start_y, button_width, button_height),
                'state': GAME_STATES['SUPERMARKET']
            },
            'convenience': {
                'name': 'Convenience Store',
                'description': 'Quick grab-and-go items',
                'rect': pygame.Rect(SCREEN_WIDTH // 2 - button_width // 2, 
                                   start_y + button_height + spacing, 
                                   button_width, button_height),
                'state': GAME_STATES['CONVENIENCE']
            }
        }
        
        self.summary_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 520, 300, 50)
        self.back_button = pygame.Rect(50, 620, 150, 50)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Check location buttons
            for loc_data in self.locations.values():
                if loc_data['rect'].collidepoint(event.pos):
                    self.game.change_state(loc_data['state'])
            
            # Check summary button (if at least one food selected)
            if self.summary_button.collidepoint(event.pos) and len(self.game.selected_foods) > 0:
                self.game.change_state(GAME_STATES['SUMMARY'])
            
            # Check back button
            if self.back_button.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['AVATAR_SELECT'])
    
    def draw(self, screen):
        screen.fill((30, 110, 70))
        
        # Title
        self.draw_text(screen, "Select Location", (SCREEN_WIDTH // 2, 60),
                      self.font_title, COLORS['yellow'], center=True)
        
        # Avatar info panel
        if self.game.selected_avatar:
            profile = AVATAR_PROFILES[self.game.selected_avatar]
            info_rect = pygame.Rect(50, 120, 400, 60)
            self.draw_panel(screen, info_rect)
            self.draw_text(screen, f"Playing as: {profile['name']}", 
                          (info_rect.centerx, info_rect.centery - 10),
                          self.font_small, COLORS['white'], center=True)
            
            # Current nutrition
            status = self.game.get_nutrition_status()
            if status:
                cal_text = f"Calories: {self.game.nutrition_totals['calories']}/{profile['max_calories']}"
                self.draw_text(screen, cal_text,
                              (info_rect.centerx, info_rect.centery + 10),
                              self.font_small, COLORS['white'], center=True)
        
        # Selected foods count
        foods_text = f"Foods selected: {len(self.game.selected_foods)}"
        self.draw_text(screen, foods_text, (SCREEN_WIDTH - 250, 140),
                      self.font_small, COLORS['white'], center=True)
        
        # Location buttons
        for loc_key, loc_data in self.locations.items():
            is_hovered = loc_data['rect'].collidepoint(self.mouse_pos)
            
            # Draw button
            color = COLORS['blue']
            if is_hovered:
                color = tuple(min(c + 30, 255) for c in color)
            
            self.draw_button(screen, loc_data['rect'], "", color, False)
            
            # Draw location info
            self.draw_text(screen, loc_data['name'],
                          (loc_data['rect'].centerx, loc_data['rect'].centery - 20),
                          self.font_medium, COLORS['white'], center=True)
            self.draw_text(screen, loc_data['description'],
                          (loc_data['rect'].centerx, loc_data['rect'].centery + 10),
                          self.font_small, COLORS['white'], center=True)
        
        # View summary button (only if foods selected)
        if len(self.game.selected_foods) > 0:
            summary_hover = self.summary_button.collidepoint(self.mouse_pos)
            self.draw_button(screen, self.summary_button, 
                            "View Meal Summary", COLORS['green'], summary_hover)
        
        # Back button
        back_hover = self.back_button.collidepoint(self.mouse_pos)
        self.draw_button(screen, self.back_button, "Back", 
                        COLORS['red'], back_hover)
