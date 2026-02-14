"""
Quiz state for testing nutrition knowledge
"""
import pygame
import random
from states.state import State
from settings import *

class QuizState(State):
    def __init__(self, game):
        super().__init__(game)
        self.current_question = None
        self.selected_answer = None
        self.show_result = False
        self.is_correct = False
        self.mouse_pos = (0, 0)
        self.option_rects = []
        
    def enter(self):
        """Select a random question based on difficulty"""
        self.show_result = False
        self.selected_answer = None
        
        # Select question based on quiz level
        questions = QUIZ_QUESTIONS[self.game.quiz_level]
        self.current_question = random.choice(questions)
        
        # Create option rectangles
        self.option_rects = []
        for i in range(len(self.current_question['options'])):
            rect = pygame.Rect(SCREEN_WIDTH // 2 - 300, 280 + i * 80, 600, 60)
            self.option_rects.append(rect)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not self.show_result:
                # Check answer selection
                for i, rect in enumerate(self.option_rects):
                    if rect.collidepoint(event.pos):
                        self.selected_answer = i
                        self.is_correct = (i == self.current_question['correct'])
                        if self.is_correct:
                            self.game.quiz_score += 1
                        self.show_result = True
            else:
                # Continue button
                continue_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 600, 200, 50)
                if continue_rect.collidepoint(event.pos):
                    # Return to location select
                    self.game.change_state(GAME_STATES['LOCATION_SELECT'])
                
                # Skip quiz button
                skip_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 660, 200, 40)
                if skip_rect.collidepoint(event.pos):
                    self.game.change_state(GAME_STATES['LOCATION_SELECT'])
    
    def draw(self, screen):
        screen.fill((60, 100, 140))
        
        # Title
        self.draw_text(screen, "Nutrition Quiz", (SCREEN_WIDTH // 2, 60),
                      self.font_title, COLORS['yellow'], center=True)
        
        # Score
        score_text = f"Score: {self.game.quiz_score}"
        self.draw_text(screen, score_text, (SCREEN_WIDTH - 150, 20),
                      self.font_medium, COLORS['white'])
        
        # Question
        question_rect = pygame.Rect(100, 130, SCREEN_WIDTH - 200, 120)
        self.draw_panel(screen, question_rect)
        
        # Wrap question text
        question_text = self.current_question['question']
        words = question_text.split()
        lines = []
        current_line = []
        for word in words:
            current_line.append(word)
            test_line = ' '.join(current_line)
            if self.font_medium.size(test_line)[0] > question_rect.width - 40:
                current_line.pop()
                lines.append(' '.join(current_line))
                current_line = [word]
        if current_line:
            lines.append(' '.join(current_line))
        
        y = question_rect.y + 30
        for line in lines:
            self.draw_text(screen, line, (question_rect.centerx, y),
                          self.font_medium, COLORS['white'], center=True)
            y += 35
        
        # Options
        for i, (rect, option) in enumerate(zip(self.option_rects, self.current_question['options'])):
            is_hovered = rect.collidepoint(self.mouse_pos)
            is_selected = i == self.selected_answer
            
            # Determine color
            if self.show_result:
                if i == self.current_question['correct']:
                    color = COLORS['green']
                elif is_selected and not self.is_correct:
                    color = COLORS['red']
                else:
                    color = COLORS['ui_bg']
            else:
                color = COLORS['blue'] if is_hovered else COLORS['ui_bg']
            
            self.draw_button(screen, rect, option, color, False)
        
        # Show explanation if answered
        if self.show_result:
            # Result message
            result_text = "Correct! 🎉" if self.is_correct else "Incorrect"
            result_color = COLORS['green'] if self.is_correct else COLORS['red']
            self.draw_text(screen, result_text, (SCREEN_WIDTH // 2, 540),
                          self.font_large, result_color, center=True)
            
            # Explanation
            exp_rect = pygame.Rect(100, 570, SCREEN_WIDTH - 200, 100)
            
            # Wrap explanation
            explanation = self.current_question['explanation']
            words = explanation.split()
            lines = []
            current_line = []
            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                if self.font_small.size(test_line)[0] > exp_rect.width - 40:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            y = exp_rect.y + 10
            for line in lines:
                self.draw_text(screen, line, (exp_rect.centerx, y),
                              self.font_small, COLORS['white'], center=True)
                y += 22
            
            # Buttons
            continue_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 680, 200, 50)
            continue_hover = continue_rect.collidepoint(self.mouse_pos)
            self.draw_button(screen, continue_rect, "Continue", 
                            COLORS['green'], continue_hover)
        
        # Instructions
        if not self.show_result:
            instructions = "Click on an answer to select"
            self.draw_text(screen, instructions, (SCREEN_WIDTH // 2, 680),
                          self.font_small, COLORS['white'], center=True)
