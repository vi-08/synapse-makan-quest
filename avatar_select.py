"""
Avatar selection state
"""
import pygame
from states.state import State
from settings import *

class AvatarSelectState(State):
    def __init__(self, game):
        super().__init__(game)
        self.selected_avatar = None
        self.mouse_pos = (0, 0)
        
        # Create avatar cards
        self.avatar_cards = {}
        card_width = 350
        card_height = 400
        spacing = 30
        start_x = (SCREEN_WIDTH - (card_width * 3 + spacing * 2)) // 2
        
        for i, (key, profile) in enumerate(AVATAR_PROFILES.items()):
            x = start_x + i * (card_width + spacing)
            y = 180
            self.avatar_cards[key] = pygame.Rect(x, y, card_width, card_height)
        
        self.continue_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 620, 300, 50)
        self.back_button = pygame.Rect(50, 620, 150, 50)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Check avatar selection
            for key, rect in self.avatar_cards.items():
                if rect.collidepoint(event.pos):
                    self.selected_avatar = key
            
            # Check continue button
            if self.continue_button.collidepoint(event.pos) and self.selected_avatar:
                self.game.selected_avatar = self.selected_avatar
                self.game.change_state(GAME_STATES['LOCATION_SELECT'])
            
            # Check back button
            if self.back_button.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['MENU'])
    
    def draw(self, screen):
        screen.fill((30, 120, 60))
        
        # Title
        self.draw_text(screen, "Choose Your Avatar", (SCREEN_WIDTH // 2, 80),
                      self.font_title, COLORS['yellow'], center=True)
        self.draw_text(screen, "Select a profile to start your nutrition journey",
                      (SCREEN_WIDTH // 2, 130), self.font_medium, 
                      COLORS['white'], center=True)
        
        # Draw avatar cards
        for key, rect in self.avatar_cards.items():
            profile = AVATAR_PROFILES[key]
            is_selected = key == self.selected_avatar
            is_hovered = rect.collidepoint(self.mouse_pos)
            
            # Card background
            card_color = COLORS['yellow'] if is_selected else COLORS['ui_bg']
            if is_hovered and not is_selected:
                card_color = tuple(min(c + 20, 255) for c in COLORS['ui_bg'])
            
            self.draw_panel(screen, rect, card_color)
            
            # Avatar icon (simple colored circle)
            avatar_colors = {
                'young_adult': (100, 200, 255),
                'elderly': (255, 180, 100),
                'diabetic': (200, 100, 200)
            }
            pygame.draw.circle(screen, avatar_colors[key], 
                             (rect.centerx, rect.y + 80), 50)
            
            # Profile info
            y = rect.y + 160
            self.draw_text(screen, profile['name'], (rect.centerx, y),
                          self.font_large, COLORS['black'] if is_selected else COLORS['white'],
                          center=True)
            
            y += 40
            self.draw_text(screen, f"Age: {profile['age']}", (rect.centerx, y),
                          self.font_small, COLORS['black'] if is_selected else COLORS['white'],
                          center=True)
            
            y += 25
            # Wrap description
            desc = profile['description']
            words = desc.split()
            lines = []
            current_line = []
            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                if self.font_small.size(test_line)[0] > rect.width - 40:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            for line in lines:
                self.draw_text(screen, line, (rect.centerx, y),
                              self.font_small, COLORS['black'] if is_selected else COLORS['white'],
                              center=True)
                y += 20
            
            # Dietary limits
            y += 20
            limits = [
                f"Max Calories: {profile['max_calories']}",
                f"Max Sodium: {profile['max_sodium']}mg",
                f"Max Cholesterol: {profile['max_cholesterol']}mg",
                f"Min Protein: {profile['min_protein']}g"
            ]
            for limit in limits:
                self.draw_text(screen, limit, (rect.centerx, y),
                              self.font_small, COLORS['black'] if is_selected else COLORS['white'],
                              center=True)
                y += 18
        
        # Buttons
        if self.selected_avatar:
            continue_hover = self.continue_button.collidepoint(self.mouse_pos)
            self.draw_button(screen, self.continue_button, "Continue", 
                            COLORS['green'], continue_hover)
        
        back_hover = self.back_button.collidepoint(self.mouse_pos)
        self.draw_button(screen, self.back_button, "Back", 
                        COLORS['red'], back_hover)
