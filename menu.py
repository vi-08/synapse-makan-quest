"""
Main menu state
"""
import pygame
from states.state import State
from settings import *

class MenuState(State):
    def __init__(self, game):
        super().__init__(game)
        self.title = "MakanQuest"
        self.subtitle = "Your Journey to Healthier Eating"
        self.start_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 400, 300, 60)
        self.quit_button = pygame.Rect(SCREEN_WIDTH // 2 - 150, 480, 300, 60)
        self.mouse_pos = (0, 0)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.start_button.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['AVATAR_SELECT'])
            elif self.quit_button.collidepoint(event.pos):
                pygame.quit()
                import sys
                sys.exit()
    
    def draw(self, screen):
        # Background
        screen.fill((20, 100, 50))
        
        # Title
        self.draw_text(screen, self.title, (SCREEN_WIDTH // 2, 150), 
                      self.font_title, COLORS['yellow'], center=True)
        self.draw_text(screen, self.subtitle, (SCREEN_WIDTH // 2, 210), 
                      self.font_medium, COLORS['white'], center=True)
        
        # Game description
        desc_lines = [
            "Welcome to MakanQuest!",
            "",
            "Help Singaporeans make healthier food choices by:",
            "• Planning balanced meals for different avatars",
            "• Learning about nutrition in everyday settings",
            "• Customizing meals to meet dietary needs",
            "• Testing your knowledge with fun quizzes"
        ]
        
        y = 270
        for line in desc_lines:
            if line:
                self.draw_text(screen, line, (SCREEN_WIDTH // 2, y), 
                              self.font_small, COLORS['white'], center=True)
            y += 25
        
        # Buttons
        start_hover = self.start_button.collidepoint(self.mouse_pos)
        quit_hover = self.quit_button.collidepoint(self.mouse_pos)
        
        self.draw_button(screen, self.start_button, "Start Game", 
                        COLORS['green'], start_hover)
        self.draw_button(screen, self.quit_button, "Quit", 
                        COLORS['red'], quit_hover)
