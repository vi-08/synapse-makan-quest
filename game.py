"""
Main game class managing game states and flow
"""
import pygame
from settings import *
from states.menu import MenuState
from states.avatar_select import AvatarSelectState
from states.location_select import LocationSelectState
from states.hawker import HawkerState
from states.customize import CustomizeState
from states.quiz import QuizState
from states.summary import SummaryState

class Game:
    def __init__(self):
        self.states = {
            GAME_STATES['MENU']: MenuState(self),
            GAME_STATES['AVATAR_SELECT']: AvatarSelectState(self),
            GAME_STATES['LOCATION_SELECT']: LocationSelectState(self),
            GAME_STATES['HAWKER']: HawkerState(self),
            GAME_STATES['CUSTOMIZE']: CustomizeState(self),
            GAME_STATES['QUIZ']: QuizState(self),
            GAME_STATES['SUMMARY']: SummaryState(self),
        }
        
        self.current_state_name = GAME_STATES['MENU']
        
        # Game data
        self.selected_avatar = None
        self.nutrition_totals = {
            'calories': 0,
            'sodium': 0,
            'cholesterol': 0,
            'protein': 0
        }
        self.selected_foods = []
        self.current_food = None
        self.customizations = {}
        self.quiz_score = 0
        self.quiz_level = 'easy'
        
    @property
    def current_state(self):
        return self.states[self.current_state_name]
    
    def change_state(self, new_state):
        """Change to a new game state"""
        self.current_state.exit()
        self.current_state_name = new_state
        self.current_state.enter()
    
    def handle_event(self, event):
        """Pass events to current state"""
        self.current_state.handle_event(event)
    
    def update(self, dt):
        """Update current state"""
        self.current_state.update(dt)
    
    def draw(self, screen):
        """Draw current state"""
        self.current_state.draw(screen)
    
    def add_food(self, food_id, customizations=None):
        """Add a food item to the player's meal"""
        food = FOOD_DATABASE[food_id].copy()
        
        # Apply customizations
        if customizations:
            for custom_type, custom_value in customizations.items():
                if custom_type in CUSTOMIZATION_EFFECTS and custom_value in CUSTOMIZATION_EFFECTS[custom_type]:
                    effects = CUSTOMIZATION_EFFECTS[custom_type][custom_value]
                    food['calories'] = int(food['calories'] * effects['calories'])
                    food['sodium'] = int(food['sodium'] * effects['sodium'])
                    food['cholesterol'] = int(food['cholesterol'] * effects['cholesterol'])
                    food['protein'] = int(food['protein'] * effects['protein'])
        
        # Add to totals
        self.nutrition_totals['calories'] += food['calories']
        self.nutrition_totals['sodium'] += food['sodium']
        self.nutrition_totals['cholesterol'] += food['cholesterol']
        self.nutrition_totals['protein'] += food['protein']
        
        # Store food with customizations
        self.selected_foods.append({
            'id': food_id,
            'name': food['name'],
            'customizations': customizations,
            'final_nutrition': {
                'calories': food['calories'],
                'sodium': food['sodium'],
                'cholesterol': food['cholesterol'],
                'protein': food['protein']
            }
        })
    
    def get_nutrition_status(self):
        """Check if nutrition goals are met"""
        if not self.selected_avatar:
            return {}
        
        profile = AVATAR_PROFILES[self.selected_avatar]
        status = {}
        
        # Check each nutrient
        status['calories'] = {
            'current': self.nutrition_totals['calories'],
            'max': profile['max_calories'],
            'status': 'good' if self.nutrition_totals['calories'] <= profile['max_calories'] else 'over'
        }
        
        status['sodium'] = {
            'current': self.nutrition_totals['sodium'],
            'max': profile['max_sodium'],
            'status': 'good' if self.nutrition_totals['sodium'] <= profile['max_sodium'] else 'over'
        }
        
        status['cholesterol'] = {
            'current': self.nutrition_totals['cholesterol'],
            'max': profile['max_cholesterol'],
            'status': 'good' if self.nutrition_totals['cholesterol'] <= profile['max_cholesterol'] else 'over'
        }
        
        status['protein'] = {
            'current': self.nutrition_totals['protein'],
            'min': profile['min_protein'],
            'status': 'good' if self.nutrition_totals['protein'] >= profile['min_protein'] else 'low'
        }
        
        return status
    
    def reset_game(self):
        """Reset game data for new playthrough"""
        self.selected_avatar = None
        self.nutrition_totals = {
            'calories': 0,
            'sodium': 0,
            'cholesterol': 0,
            'protein': 0
        }
        self.selected_foods = []
        self.current_food = None
        self.customizations = {}
        self.quiz_score = 0
        self.quiz_level = 'easy'
