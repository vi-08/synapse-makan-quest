"""
Food customization state with AI nutrition guidance
"""
import pygame
import json
from states.state import State
from settings import *

class CustomizeState(State):
    def __init__(self, game):
        super().__init__(game)
        self.customizations = {}
        self.current_option_index = {}
        self.ai_recommendation = ""
        self.ai_analysis = ""
        self.show_analysis = False
        self.mouse_pos = (0, 0)
        
    def enter(self):
        """Initialize customization options"""
        self.customizations = {}
        self.current_option_index = {}
        self.show_analysis = False
        
        food = FOOD_DATABASE[self.game.current_food]
        if food['customizable']:
            for option_type in food['options']:
                options_list = food['options'][option_type]
                # Default to middle option
                self.current_option_index[option_type] = len(options_list) // 2
                self.customizations[option_type] = options_list[self.current_option_index[option_type]]
        
        # Generate AI recommendation
        self.generate_ai_recommendation()
    
    def generate_ai_recommendation(self):
        """Generate AI-powered nutrition guidance"""
        food = FOOD_DATABASE[self.game.current_food]
        profile = AVATAR_PROFILES[self.game.selected_avatar]
        
        # Simple rule-based AI (in real version, this would call Claude API)
        recommendations = []
        
        # Check current nutritional status
        current_cals = self.game.nutrition_totals['calories']
        current_sodium = self.game.nutrition_totals['sodium']
        
        # Portion recommendation
        if 'portion' in food['options']:
            if current_cals > profile['max_calories'] * 0.7:
                recommendations.append("Consider choosing a smaller portion to stay within calorie limits")
            elif current_cals < profile['max_calories'] * 0.3:
                recommendations.append("You have room for a regular or larger portion")
        
        # Sodium recommendation
        if current_sodium > profile['max_sodium'] * 0.7:
            if 'gravy' in food['options']:
                recommendations.append("Request less gravy to reduce sodium intake")
        
        # Health condition specific
        if 'hypertension' in profile['health_conditions']:
            recommendations.append("As someone with hypertension, reducing sodium is crucial")
            if 'skin' in food['options']:
                recommendations.append("Remove chicken skin to lower cholesterol and fat")
        
        if 'diabetes' in profile['health_conditions']:
            if 'rice' in food['options']:
                recommendations.append("Choose brown rice for better blood sugar control")
            if 'sugar' in food['options']:
                recommendations.append("Select 25% or 0% sugar level to manage blood glucose")
        
        # General healthy choices
        if 'skin' in food['options']:
            recommendations.append("Removing skin reduces calories by 15% and cholesterol by 30%")
        
        if not recommendations:
            recommendations.append("All options are suitable for your dietary needs")
        
        self.ai_recommendation = " • ".join(recommendations)
    
    def generate_ai_analysis(self):
        """Generate final nutrition analysis after customization"""
        food = FOOD_DATABASE[self.game.current_food].copy()
        
        # Apply customizations
        final_nutrition = {
            'calories': food['calories'],
            'sodium': food['sodium'],
            'cholesterol': food['cholesterol'],
            'protein': food['protein']
        }
        
        for custom_type, custom_value in self.customizations.items():
            if custom_type in CUSTOMIZATION_EFFECTS and custom_value in CUSTOMIZATION_EFFECTS[custom_type]:
                effects = CUSTOMIZATION_EFFECTS[custom_type][custom_value]
                final_nutrition['calories'] = int(final_nutrition['calories'] * effects['calories'])
                final_nutrition['sodium'] = int(final_nutrition['sodium'] * effects['sodium'])
                final_nutrition['cholesterol'] = int(final_nutrition['cholesterol'] * effects['cholesterol'])
                final_nutrition['protein'] = int(final_nutrition['protein'] * effects['protein'])
        
        profile = AVATAR_PROFILES[self.game.selected_avatar]
        
        # Analyze health impact
        analysis_parts = [f"Final nutrition for your customized {food['name']}:"]
        analysis_parts.append(f"\nCalories: {final_nutrition['calories']} kcal")
        analysis_parts.append(f"Sodium: {final_nutrition['sodium']} mg")
        analysis_parts.append(f"Cholesterol: {final_nutrition['cholesterol']} mg")
        analysis_parts.append(f"Protein: {final_nutrition['protein']} g")
        
        # Health impact
        analysis_parts.append("\nHealth Impact:")
        
        total_cal = self.game.nutrition_totals['calories'] + final_nutrition['calories']
        if total_cal > profile['max_calories']:
            analysis_parts.append(f"⚠ This will exceed your daily calorie limit ({total_cal}/{profile['max_calories']})")
        else:
            remaining = profile['max_calories'] - total_cal
            analysis_parts.append(f"✓ Within calorie budget ({remaining} kcal remaining)")
        
        total_sodium = self.game.nutrition_totals['sodium'] + final_nutrition['sodium']
        if total_sodium > profile['max_sodium']:
            analysis_parts.append(f"⚠ This will exceed your sodium limit ({total_sodium}/{profile['max_sodium']} mg)")
        else:
            analysis_parts.append(f"✓ Sodium within limits")
        
        self.ai_analysis = "\n".join(analysis_parts)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            food = FOOD_DATABASE[self.game.current_food]
            
            if not self.show_analysis:
                # Handle option changes
                y = 280
                for option_type, options_list in food['options'].items():
                    # Left arrow
                    left_rect = pygame.Rect(SCREEN_WIDTH // 2 - 250, y, 40, 40)
                    if left_rect.collidepoint(event.pos):
                        self.current_option_index[option_type] = max(0, self.current_option_index[option_type] - 1)
                        self.customizations[option_type] = options_list[self.current_option_index[option_type]]
                        self.generate_ai_recommendation()
                    
                    # Right arrow
                    right_rect = pygame.Rect(SCREEN_WIDTH // 2 + 210, y, 40, 40)
                    if right_rect.collidepoint(event.pos):
                        self.current_option_index[option_type] = min(len(options_list) - 1, 
                                                                       self.current_option_index[option_type] + 1)
                        self.customizations[option_type] = options_list[self.current_option_index[option_type]]
                        self.generate_ai_recommendation()
                    
                    y += 80
                
                # Confirm button
                confirm_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 580, 200, 50)
                if confirm_rect.collidepoint(event.pos):
                    self.generate_ai_analysis()
                    self.show_analysis = True
                
                # Back button
                back_rect = pygame.Rect(50, 650, 150, 40)
                if back_rect.collidepoint(event.pos):
                    self.game.change_state(GAME_STATES['HAWKER'])
            
            else:
                # Add food button
                add_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 580, 200, 50)
                if add_rect.collidepoint(event.pos):
                    self.game.add_food(self.game.current_food, self.customizations)
                    # Go to quiz
                    self.game.change_state(GAME_STATES['QUIZ'])
                
                # Back to customization
                back_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 640, 200, 40)
                if back_rect.collidepoint(event.pos):
                    self.show_analysis = False
    
    def draw(self, screen):
        screen.fill((40, 120, 80))
        
        food = FOOD_DATABASE[self.game.current_food]
        
        if not self.show_analysis:
            # Title
            self.draw_text(screen, f"Customize: {food['name']}", 
                          (SCREEN_WIDTH // 2, 60),
                          self.font_title, COLORS['yellow'], center=True)
            
            # AI Recommendation panel
            rec_rect = pygame.Rect(100, 130, SCREEN_WIDTH - 200, 120)
            self.draw_panel(screen, rec_rect, COLORS['blue'])
            self.draw_text(screen, "AI Nutrition Guidance:", 
                          (rec_rect.x + 20, rec_rect.y + 15),
                          self.font_medium, COLORS['white'])
            
            # Wrap recommendation text
            words = self.ai_recommendation.split()
            lines = []
            current_line = []
            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                if self.font_small.size(test_line)[0] > rec_rect.width - 40:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            y = rec_rect.y + 50
            for line in lines:
                self.draw_text(screen, line, (rec_rect.x + 20, y),
                              self.font_small, COLORS['white'])
                y += 22
            
            # Customization options
            y = 280
            for option_type, options_list in food['options'].items():
                # Label
                label = option_type.replace('_', ' ').title()
                self.draw_text(screen, label, (SCREEN_WIDTH // 2 - 200, y),
                              self.font_medium, COLORS['white'])
                
                # Current option
                current_option = self.customizations[option_type].replace('_', ' ').title()
                option_text = current_option
                
                # Display panel
                option_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, y + 5, 400, 40)
                self.draw_panel(screen, option_rect)
                self.draw_text(screen, option_text, (option_rect.centerx, option_rect.centery),
                              self.font_medium, COLORS['white'], center=True)
                
                # Arrows
                left_rect = pygame.Rect(SCREEN_WIDTH // 2 - 250, y, 40, 40)
                right_rect = pygame.Rect(SCREEN_WIDTH // 2 + 210, y, 40, 40)
                
                left_hover = left_rect.collidepoint(self.mouse_pos)
                right_hover = right_rect.collidepoint(self.mouse_pos)
                
                left_color = COLORS['green'] if self.current_option_index[option_type] > 0 else COLORS['ui_bg']
                right_color = COLORS['green'] if self.current_option_index[option_type] < len(options_list) - 1 else COLORS['ui_bg']
                
                self.draw_button(screen, left_rect, "<", left_color, left_hover)
                self.draw_button(screen, right_rect, ">", right_color, right_hover)
                
                y += 80
            
            # Confirm button
            confirm_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 580, 200, 50)
            confirm_hover = confirm_rect.collidepoint(self.mouse_pos)
            self.draw_button(screen, confirm_rect, "Confirm", 
                            COLORS['green'], confirm_hover)
            
            # Back button
            back_rect = pygame.Rect(50, 650, 150, 40)
            back_hover = back_rect.collidepoint(self.mouse_pos)
            self.draw_button(screen, back_rect, "Cancel", 
                            COLORS['red'], back_hover)
        
        else:
            # Show AI analysis
            self.draw_text(screen, "AI Nutrition Analysis", 
                          (SCREEN_WIDTH // 2, 60),
                          self.font_title, COLORS['yellow'], center=True)
            
            # Analysis panel
            analysis_rect = pygame.Rect(150, 130, SCREEN_WIDTH - 300, 420)
            self.draw_panel(screen, analysis_rect)
            
            # Display analysis
            lines = self.ai_analysis.split('\n')
            y = analysis_rect.y + 30
            for line in lines:
                color = COLORS['white']
                if '⚠' in line:
                    color = COLORS['red']
                elif '✓' in line:
                    color = COLORS['green']
                
                self.draw_text(screen, line, (analysis_rect.x + 30, y),
                              self.font_small, color)
                y += 30
            
            # Add food button
            add_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 580, 200, 50)
            add_hover = add_rect.collidepoint(self.mouse_pos)
            self.draw_button(screen, add_rect, "Add to Meal", 
                            COLORS['green'], add_hover)
            
            # Back button
            back_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 640, 200, 40)
            back_hover = back_rect.collidepoint(self.mouse_pos)
            self.draw_button(screen, back_rect, "Modify", 
                            COLORS['yellow'], back_hover)
