"""
Summary state showing final meal nutrition analysis
"""
import pygame
from states.state import State
from settings import *

class SummaryState(State):
    def __init__(self, game):
        super().__init__(game)
        self.mouse_pos = (0, 0)
        self.scroll_offset = 0
        self.max_scroll = 0
    
    def enter(self):
        """Calculate scroll limits"""
        self.scroll_offset = 0
        # Rough estimate of content height
        self.max_scroll = max(0, len(self.game.selected_foods) * 100 + 500 - SCREEN_HEIGHT)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEWHEEL:
            # Scroll
            self.scroll_offset -= event.y * 30
            self.scroll_offset = max(0, min(self.scroll_offset, self.max_scroll))
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            # New meal button
            new_meal_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 70, 300, 50)
            if new_meal_rect.collidepoint(event.pos):
                self.game.reset_game()
                self.game.change_state(GAME_STATES['MENU'])
            
            # Back to locations
            back_rect = pygame.Rect(50, SCREEN_HEIGHT - 70, 200, 50)
            if back_rect.collidepoint(event.pos):
                self.game.change_state(GAME_STATES['LOCATION_SELECT'])
    
    def draw(self, screen):
        screen.fill((40, 80, 120))
        
        # Create scrollable surface
        y = 20 - self.scroll_offset
        
        # Title
        self.draw_text(screen, "Meal Summary", (SCREEN_WIDTH // 2, y),
                      self.font_title, COLORS['yellow'], center=True)
        y += 70
        
        # Avatar info
        if self.game.selected_avatar:
            profile = AVATAR_PROFILES[self.game.selected_avatar]
            self.draw_text(screen, f"Avatar: {profile['name']}", 
                          (SCREEN_WIDTH // 2, y),
                          self.font_large, COLORS['white'], center=True)
            y += 50
        
        # Overall nutrition status
        status = self.game.get_nutrition_status()
        if status:
            # Status panel
            status_rect = pygame.Rect(100, y, SCREEN_WIDTH - 200, 250)
            if y + status_rect.height > 0 and y < SCREEN_HEIGHT:  # Only draw if visible
                self.draw_panel(screen, status_rect)
                
                panel_y = status_rect.y + 20
                self.draw_text(screen, "Nutritional Analysis", 
                              (status_rect.centerx, panel_y),
                              self.font_large, COLORS['yellow'], center=True)
                panel_y += 45
                
                # Draw each nutrient status
                nutrients = [
                    ('Calories', 'calories', 'kcal'),
                    ('Sodium', 'sodium', 'mg'),
                    ('Cholesterol', 'cholesterol', 'mg'),
                    ('Protein', 'protein', 'g')
                ]
                
                for name, key, unit in nutrients:
                    stat = status[key]
                    current = stat['current']
                    
                    # Determine status color
                    if stat['status'] == 'good':
                        color = COLORS['green']
                        status_icon = "✓"
                    elif stat['status'] == 'over':
                        color = COLORS['red']
                        status_icon = "⚠"
                    else:  # low
                        color = COLORS['yellow']
                        status_icon = "!"
                    
                    # Format text
                    if key == 'protein':
                        target = f"{stat['min']}+ {unit}"
                        status_text = "Below minimum" if stat['status'] == 'low' else "Good"
                    else:
                        target = f"≤{stat['max']} {unit}"
                        status_text = "Exceeded" if stat['status'] == 'over' else "Within limit"
                    
                    text = f"{status_icon} {name}: {current} {unit} / {target} - {status_text}"
                    self.draw_text(screen, text, (status_rect.x + 30, panel_y),
                                  self.font_small, color)
                    panel_y += 35
            
            y += status_rect.height + 30
        
        # Selected foods list
        if self.game.selected_foods:
            self.draw_text(screen, "Foods in Your Meal:", 
                          (SCREEN_WIDTH // 2, y),
                          self.font_large, COLORS['white'], center=True)
            y += 50
            
            for i, food_item in enumerate(self.game.selected_foods):
                food_rect = pygame.Rect(150, y, SCREEN_WIDTH - 300, 150)
                
                if y + food_rect.height > 0 and y < SCREEN_HEIGHT:  # Only draw if visible
                    self.draw_panel(screen, food_rect, COLORS['ui_bg'])
                    
                    # Food name
                    food_y = food_rect.y + 15
                    self.draw_text(screen, f"{i+1}. {food_item['name']}", 
                                  (food_rect.x + 20, food_y),
                                  self.font_medium, COLORS['yellow'])
                    food_y += 35
                    
                    # Customizations
                    if food_item['customizations']:
                        custom_text = "Customizations: " + ", ".join(
                            f"{k.replace('_', ' ').title()}: {v.replace('_', ' ').title()}"
                            for k, v in food_item['customizations'].items()
                        )
                        self.draw_text(screen, custom_text, 
                                      (food_rect.x + 20, food_y),
                                      self.font_small, COLORS['white'])
                        food_y += 25
                    
                    # Nutrition
                    nutrition = food_item['final_nutrition']
                    nutr_text = (f"Calories: {nutrition['calories']} | "
                                f"Sodium: {nutrition['sodium']}mg | "
                                f"Cholesterol: {nutrition['cholesterol']}mg | "
                                f"Protein: {nutrition['protein']}g")
                    self.draw_text(screen, nutr_text, 
                                  (food_rect.x + 20, food_y),
                                  self.font_small, COLORS['white'])
                
                y += food_rect.height + 20
        
        # Quiz score
        y += 20
        if y > 0 and y < SCREEN_HEIGHT:
            score_text = f"Quiz Score: {self.game.quiz_score}"
            self.draw_text(screen, score_text, (SCREEN_WIDTH // 2, y),
                          self.font_large, COLORS['yellow'], center=True)
        
        y += 60
        
        # Overall feedback
        if y > 0 and y < SCREEN_HEIGHT:
            feedback_rect = pygame.Rect(100, y, SCREEN_WIDTH - 200, 150)
            self.draw_panel(screen, feedback_rect, COLORS['blue'])
            
            # Generate feedback
            all_good = all(s['status'] == 'good' for s in status.values())
            if all_good:
                feedback = "Excellent! Your meal meets all nutritional requirements. Keep up the healthy eating!"
            else:
                issues = []
                if status['calories']['status'] == 'over':
                    issues.append("reduce portion sizes")
                if status['sodium']['status'] == 'over':
                    issues.append("choose lower-sodium options")
                if status['cholesterol']['status'] == 'over':
                    issues.append("select leaner proteins")
                if status['protein']['status'] == 'low':
                    issues.append("add more protein sources")
                
                feedback = f"Good effort! To improve, consider: {', '.join(issues)}."
            
            # Wrap feedback
            words = feedback.split()
            lines = []
            current_line = []
            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                if self.font_small.size(test_line)[0] > feedback_rect.width - 40:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            fb_y = feedback_rect.y + 30
            for line in lines:
                self.draw_text(screen, line, (feedback_rect.centerx, fb_y),
                              self.font_medium, COLORS['white'], center=True)
                fb_y += 35
        
        # Fixed bottom buttons (not scrollable)
        # Semi-transparent background for buttons
        button_bg = pygame.Rect(0, SCREEN_HEIGHT - 90, SCREEN_WIDTH, 90)
        pygame.draw.rect(screen, (20, 40, 60, 230), button_bg)
        
        # Buttons
        new_meal_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 70, 300, 50)
        back_rect = pygame.Rect(50, SCREEN_HEIGHT - 70, 200, 50)
        
        new_meal_hover = new_meal_rect.collidepoint(self.mouse_pos)
        back_hover = back_rect.collidepoint(self.mouse_pos)
        
        self.draw_button(screen, new_meal_rect, "Start New Meal", 
                        COLORS['green'], new_meal_hover)
        self.draw_button(screen, back_rect, "Add More Foods", 
                        COLORS['blue'], back_hover)
        
        # Scroll indicator
        if self.max_scroll > 0:
            scroll_text = "Scroll to see more ↕"
            self.draw_text(screen, scroll_text, (SCREEN_WIDTH - 150, SCREEN_HEIGHT - 100),
                          self.font_small, COLORS['white'])
