"""
Game settings and constants
"""

# Screen settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
TILE_SIZE = 64

# Colors
COLORS = {
    'background': (34, 139, 34),  # Forest green
    'white': (255, 255, 255),
    'black': (0, 0, 0),
    'ui_bg': (74, 60, 49),
    'ui_border': (35, 28, 24),
    'health_bar': (76, 187, 23),
    'red': (220, 20, 60),
    'green': (50, 205, 50),
    'yellow': (255, 215, 0),
    'blue': (100, 149, 237),
}

# Player settings
PLAYER_SPEED = 200
PLAYER_SIZE = 48

# Avatar profiles with dietary needs
AVATAR_PROFILES = {
    'young_adult': {
        'name': 'Active Young Adult',
        'age': 25,
        'description': 'Office worker who exercises regularly',
        'max_calories': 2000,
        'max_sodium': 2000,  # mg
        'max_cholesterol': 300,  # mg
        'min_protein': 50,  # g
        'health_conditions': []
    },
    'elderly': {
        'name': 'Senior Citizen',
        'age': 70,
        'description': 'Retiree with mild hypertension',
        'max_calories': 1600,
        'max_sodium': 1500,
        'max_cholesterol': 200,
        'min_protein': 60,
        'health_conditions': ['hypertension']
    },
    'diabetic': {
        'name': 'Diabetic Adult',
        'age': 45,
        'description': 'Middle-aged adult managing diabetes',
        'max_calories': 1800,
        'max_sodium': 1500,
        'max_cholesterol': 200,
        'min_protein': 55,
        'health_conditions': ['diabetes']
    }
}

# Food database - nutritional values per serving
FOOD_DATABASE = {
    # Hawker centre foods
    'chicken_rice': {
        'name': 'Chicken Rice',
        'calories': 607,
        'sodium': 1100,
        'cholesterol': 85,
        'protein': 25,
        'location': 'hawker',
        'customizable': True,
        'options': {
            'portion': ['small', 'regular', 'large'],
            'skin': ['with_skin', 'no_skin'],
            'rice': ['white', 'brown']
        }
    },
    'char_kway_teow': {
        'name': 'Char Kway Teow',
        'calories': 744,
        'sodium': 1560,
        'cholesterol': 201,
        'protein': 23,
        'location': 'hawker',
        'customizable': True,
        'options': {
            'portion': ['small', 'regular', 'large'],
            'cockles': ['with', 'without']
        }
    },
    'mixed_veg_rice': {
        'name': 'Mixed Vegetable Rice',
        'calories': 550,
        'sodium': 900,
        'cholesterol': 45,
        'protein': 20,
        'location': 'hawker',
        'customizable': True,
        'options': {
            'portion': ['2_veg_1_meat', '3_veg', '1_veg_2_meat'],
            'gravy': ['less', 'normal', 'more']
        }
    },
    # Bubble tea
    'milk_tea': {
        'name': 'Milk Tea with Pearls',
        'calories': 335,
        'sodium': 180,
        'cholesterol': 15,
        'protein': 3,
        'location': 'bubble_tea',
        'customizable': True,
        'options': {
            'sugar': ['0%', '25%', '50%', '75%', '100%'],
            'ice': ['less', 'normal', 'more'],
            'size': ['regular', 'large']
        }
    },
    # Supermarket items
    'whole_wheat_bread': {
        'name': 'Whole Wheat Bread',
        'calories': 247,
        'sodium': 443,
        'cholesterol': 0,
        'protein': 13,
        'location': 'supermarket',
        'customizable': False
    },
    'greek_yogurt': {
        'name': 'Greek Yogurt',
        'calories': 100,
        'sodium': 36,
        'cholesterol': 10,
        'protein': 17,
        'location': 'supermarket',
        'customizable': False
    },
    # Convenience store
    'instant_noodles': {
        'name': 'Instant Noodles',
        'calories': 371,
        'sodium': 1820,
        'cholesterol': 0,
        'protein': 10,
        'location': 'convenience',
        'customizable': False
    },
    'sandwich': {
        'name': 'Pre-packed Sandwich',
        'calories': 280,
        'sodium': 720,
        'cholesterol': 35,
        'protein': 12,
        'location': 'convenience',
        'customizable': False
    }
}

# Customization effects (multipliers or additions)
CUSTOMIZATION_EFFECTS = {
    'portion': {
        'small': {'calories': 0.75, 'sodium': 0.75, 'cholesterol': 0.75, 'protein': 0.75},
        'regular': {'calories': 1.0, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        'large': {'calories': 1.3, 'sodium': 1.3, 'cholesterol': 1.3, 'protein': 1.3},
    },
    'sugar': {
        '0%': {'calories': 0.7, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        '25%': {'calories': 0.8, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        '50%': {'calories': 0.9, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        '75%': {'calories': 0.95, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        '100%': {'calories': 1.0, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
    },
    'skin': {
        'with_skin': {'calories': 1.0, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        'no_skin': {'calories': 0.85, 'sodium': 0.9, 'cholesterol': 0.7, 'protein': 0.95},
    },
    'rice': {
        'white': {'calories': 1.0, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.0},
        'brown': {'calories': 0.95, 'sodium': 1.0, 'cholesterol': 1.0, 'protein': 1.05},
    }
}

# Quiz questions
QUIZ_QUESTIONS = {
    'easy': [
        {
            'question': 'Which has more calories: Chicken Rice or Mixed Veg Rice?',
            'options': ['Chicken Rice', 'Mixed Veg Rice', 'Same amount'],
            'correct': 0,
            'explanation': 'Chicken Rice typically has 607 calories while Mixed Veg Rice has around 550 calories.'
        },
        {
            'question': 'What is the recommended daily sodium limit?',
            'options': ['1000mg', '2000mg', '3000mg', '4000mg'],
            'correct': 1,
            'explanation': 'The recommended daily sodium limit is 2000mg (2g) for healthy adults.'
        }
    ],
    'medium': [
        {
            'question': 'Which customization reduces cholesterol the most in Chicken Rice?',
            'options': ['Smaller portion', 'Remove skin', 'Brown rice', 'All equally'],
            'correct': 1,
            'explanation': 'Removing chicken skin reduces cholesterol by about 30%, more than other options.'
        }
    ],
    'hard': [
        {
            'question': 'A diabetic should prioritize which of these in meal planning?',
            'options': ['Low calories only', 'Low sodium only', 'Balanced nutrients with low sugar', 'High protein only'],
            'correct': 2,
            'explanation': 'Diabetics need balanced nutrition with controlled sugar and carbohydrates, not just one factor.'
        }
    ]
}

# Map layouts - using simple tile-based system
# 0 = walkable, 1 = obstacle, 2 = food stall, 3 = exit
HAWKER_MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 1],
    [1, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 1],
    [1, 0, 2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# Game states
GAME_STATES = {
    'MENU': 'menu',
    'AVATAR_SELECT': 'avatar_select',
    'LOCATION_SELECT': 'location_select',
    'HAWKER': 'hawker',
    'SUPERMARKET': 'supermarket',
    'CONVENIENCE': 'convenience',
    'CUSTOMIZE': 'customize',
    'QUIZ': 'quiz',
    'SUMMARY': 'summary'
}

# UI settings
FONT_SIZES = {
    'small': 16,
    'medium': 24,
    'large': 36,
    'title': 48
}
