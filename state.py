"""
Base state class for all game states
"""
import pygame
from settings import *

class State:
    def __init__(self, game):
        self.game = game
        self.font_small = pygame.font.Font(None, FONT_SIZES['small'])
        self.font_medium = pygame.font.Font(None, FONT_SIZES['medium'])
        self.font_large = pygame.font.Font(None, FONT_SIZES['large'])
        self.font_title = pygame.font.Font(None, FONT_SIZES['title'])
    
    def enter(self):
        """Called when entering this state"""
        pass
    
    def exit(self):
        """Called when exiting this state"""
        pass
    
    def handle_event(self, event):
        """Handle pygame events"""
        pass
    
    def update(self, dt):
        """Update state logic"""
        pass
    
    def draw(self, screen):
        """Draw state to screen"""
        pass
    
    def draw_button(self, screen, rect, text, color, hover=False):
        """Helper to draw a button"""
        button_color = tuple(min(c + 30, 255) for c in color) if hover else color
        pygame.draw.rect(screen, button_color, rect, border_radius=10)
        pygame.draw.rect(screen, COLORS['ui_border'], rect, 3, border_radius=10)
        
        text_surf = self.font_medium.render(text, True, COLORS['white'])
        text_rect = text_surf.get_rect(center=rect.center)
        screen.blit(text_surf, text_rect)
        
        return rect
    
    def draw_text(self, screen, text, pos, font, color=None, center=False):
        """Helper to draw text"""
        if color is None:
            color = COLORS['white']
        
        text_surf = font.render(text, True, color)
        if center:
            text_rect = text_surf.get_rect(center=pos)
            screen.blit(text_surf, text_rect)
        else:
            screen.blit(text_surf, pos)
    
    def draw_panel(self, screen, rect, color=None):
        """Helper to draw a panel background"""
        if color is None:
            color = COLORS['ui_bg']
        
        pygame.draw.rect(screen, color, rect, border_radius=15)
        pygame.draw.rect(screen, COLORS['ui_border'], rect, 4, border_radius=15)
