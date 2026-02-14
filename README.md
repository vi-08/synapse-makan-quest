# MakanQuest - Nutrition Education Game

A Pygame-based nutrition education game for Singaporeans, inspired by Stardew Valley's structure. Help players make healthier food choices through interactive meal planning!

## 🎮 Game Overview

MakanQuest is an educational game where players:
- Choose avatars with different dietary needs (young adult, elderly, diabetic)
- Explore different food locations (Hawker Centre, Supermarket, Convenience Store)
- Plan balanced meals while managing nutrition limits
- Customize food choices with AI-powered guidance
- Test their nutrition knowledge through quizzes
- Review their meal's nutritional impact

## 📋 Features Implemented

### Core Features
1. **Meal Planning Simulation**
   - 3 unique avatars with different dietary profiles
   - Navigate interactive maps (Hawker Centre with player movement)
   - Real nutritional data for Singapore foods
   - Track calories, sodium, cholesterol, and protein

2. **AI-Powered Guidance**
   - Smart recommendations based on avatar's health profile
   - Customization suggestions for healthier choices
   - Final nutritional analysis after customization
   - (Note: Currently rule-based; see "Next Steps" for Claude API integration)

3. **Food Customization**
   - Portion sizes (small/regular/large)
   - Sugar levels for bubble tea
   - Cooking methods and toppings
   - Real-time nutrition calculations

### Secondary Features
1. **Mini Quizzes**
   - Multiple difficulty levels (easy/medium/hard)
   - Score tracking
   - Educational explanations
   - Unlockable content (expandable)

2. **Interactive Exploration**
   - Top-down player movement (WASD/Arrow keys)
   - Collision detection
   - Camera following
   - Multiple locations

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager

### Install Pygame
```bash
pip install pygame
```

### Run the Game
```bash
cd makanquest
python main.py
```

## 🎯 How to Play

### Controls
- **WASD** or **Arrow Keys** - Move player
- **E** or **Space** - Interact with food stalls
- **Mouse** - Click buttons and select options
- **ESC** - Close menus
- **Mouse Wheel** - Scroll in summary screen

### Gameplay Flow
1. **Start Game** - Choose "Start Game" from main menu
2. **Select Avatar** - Pick your character profile
3. **Choose Location** - Visit Hawker Centre, Supermarket, or Convenience Store
4. **Explore & Select Food** - Walk around and interact with food stalls
5. **Customize** - Adjust portion, ingredients, cooking method
6. **Quiz** - Answer nutrition questions
7. **Summary** - Review your meal's nutritional balance

## 📁 Project Structure

```
makanquest/
├── main.py              # Game entry point
├── game.py              # Main game class managing state
├── settings.py          # Game constants and data
├── player.py            # Player character with movement
├── states/              # Game state modules
│   ├── __init__.py
│   ├── state.py         # Base state class
│   ├── menu.py          # Main menu
│   ├── avatar_select.py # Avatar selection
│   ├── location_select.py # Location chooser
│   ├── hawker.py        # Hawker centre exploration
│   ├── customize.py     # Food customization with AI
│   ├── quiz.py          # Nutrition quizzes
│   ├── summary.py       # Meal summary & analysis
│   ├── supermarket.py   # Supermarket location
│   └── convenience.py   # Convenience store
└── README.md            # This file
```

## 🔧 Code Architecture

### State Pattern
The game uses a **State Pattern** similar to Stardew Valley:
- Each screen (menu, gameplay, etc.) is a separate state
- States handle their own events, updates, and rendering
- Clean transitions between states
- Easy to add new game modes

### Key Classes

**Game Class** (`game.py`)
- Manages all game states
- Stores player data (avatar, nutrition totals, selected foods)
- Handles state transitions
- Provides methods for adding foods and calculating nutrition status

**State Base Class** (`states/state.py`)
- All game states inherit from this
- Provides helper methods for drawing (buttons, text, panels)
- Standardized interface (enter, exit, handle_event, update, draw)

**Player Class** (`player.py`)
- Handles player movement with WASD/arrows
- Collision detection with tile maps
- Camera offset support

### Data-Driven Design
All game data is centralized in `settings.py`:
- Avatar profiles with dietary limits
- Food database with nutritional info
- Customization effects (multipliers)
- Quiz questions by difficulty
- Map layouts
- Colors and UI constants

## 📊 Nutritional Data

Food data includes:
- **Calories** (kcal)
- **Sodium** (mg)
- **Cholesterol** (mg)
- **Protein** (g)

Currently hardcoded based on common Singapore foods. See "Next Steps" for web scraping integration.

## 🤖 AI Implementation

### Current Implementation
The AI guidance uses **rule-based logic**:
- Analyzes avatar's health conditions
- Compares current nutrition to limits
- Suggests portion sizes
- Recommends healthier options
- Provides final analysis

### How It Works
```python
# In states/customize.py
def generate_ai_recommendation(self):
    if current_sodium > max_sodium * 0.7:
        recommendations.append("Request less gravy to reduce sodium")
    
    if 'diabetes' in health_conditions:
        recommendations.append("Choose brown rice for better blood sugar control")
```

## 🔮 Next Steps & Improvements

### 1. Remove BeautifulSoup & Add Real AI
**Your proposal mentioned using Claude API instead of BeautifulSoup:**

```python
# Add to states/customize.py
import anthropic

async def generate_ai_recommendation_real(self):
    """Use Claude API for nutrition guidance"""
    client = anthropic.Anthropic(api_key="your-api-key")
    
    food = FOOD_DATABASE[self.game.current_food]
    profile = AVATAR_PROFILES[self.game.selected_avatar]
    
    prompt = f"""You are a nutrition expert. Analyze this food choice:

Food: {food['name']}
Nutrition: {food['calories']} cal, {food['sodium']}mg sodium, {food['cholesterol']}mg cholesterol
  
User Profile: {profile['name']}, Age {profile['age']}
Health Conditions: {profile['health_conditions']}
Limits: {profile['max_calories']} cal, {profile['max_sodium']}mg sodium

Current intake: {self.game.nutrition_totals}

Provide 2-3 concise recommendations for customizing this food."""

    message = await client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}]
    )
    
    self.ai_recommendation = message.content[0].text
```

### 2. Nutritional Data from Singapore Sources
Instead of BeautifulSoup for SG FoodID, use their API if available:

```python
import requests

def fetch_food_nutrition(food_name):
    """Fetch from Singapore Health Promotion Board API"""
    # Example - check if they have a public API
    response = requests.get(f"https://api.example.sg/food/{food_name}")
    return response.json()
```

### 3. Expand Locations
- Add more detailed maps for Supermarket and Convenience Store
- Create unique NPCs (nutritionists, other shoppers)
- Add time-of-day variations

### 4. Enhanced Customization
- Visual food builder (drag-and-drop ingredients)
- More granular customization options
- Recipe combinations

### 5. Progression System
- Unlock new avatars with quiz points
- Achievement system
- Daily challenges
- Leaderboards

### 6. Educational Content
- Tutorial mode for first-time players
- Nutrition facts database
- Healthy recipe suggestions
- Export meal plans

### 7. Visual Enhancements
- Add sprites/graphics (currently using simple shapes)
- Animations for player movement
- Food illustrations
- UI improvements

### 8. Multiplayer Features
- Compare meals with friends
- Collaborative meal planning
- Nutrition challenges

## 🎨 Adding Graphics

Currently the game uses simple colored shapes. To add sprites:

```python
# In player.py
class Player:
    def __init__(self, x, y):
        self.image = pygame.image.load('assets/player.png')
        self.rect = self.image.get_rect(topleft=(x, y))
    
    def draw(self, screen, camera_offset=(0, 0)):
        draw_rect = self.rect.copy()
        draw_rect.x -= camera_offset[0]
        draw_rect.y -= camera_offset[1]
        screen.blit(self.image, draw_rect)
```

Create an `assets/` folder and add:
- Player sprites (walking animations)
- Food images
- Background tiles
- UI elements

## 💡 Tips for Development

### Testing Different Avatars
Modify `settings.py` to test extreme cases:
```python
'test_avatar': {
    'max_calories': 1000,  # Very restrictive
    'max_sodium': 500,
}
```

### Adding New Foods
```python
FOOD_DATABASE['laksa'] = {
    'name': 'Laksa',
    'calories': 500,
    'sodium': 1200,
    'cholesterol': 60,
    'protein': 18,
    'location': 'hawker',
    'customizable': True,
    'options': {
        'portion': ['small', 'regular', 'large'],
        'spicy': ['mild', 'medium', 'spicy']
    }
}
```

### Creating New Quiz Questions
```python
QUIZ_QUESTIONS['medium'].append({
    'question': 'Which has more protein: chicken or tofu?',
    'options': ['Chicken', 'Tofu', 'Same amount'],
    'correct': 0,
    'explanation': 'Chicken has about 31g protein per 100g vs tofu at 8g per 100g.'
})
```

### Adding New Locations
1. Create new state in `states/new_location.py`
2. Add to `GAME_STATES` in `settings.py`
3. Register in `Game.__init__()` in `game.py`
4. Add button in `location_select.py`

## 🐛 Known Issues

1. **Camera** - May jitter at map edges (clamp logic can be improved)
2. **Collision** - Player can get stuck in corners (needs better corner handling)
3. **Performance** - No sprite batching (fine for small maps, may need optimization for larger ones)

## 📝 License

This is an educational project. Feel free to use and modify for learning purposes!

## 🙏 Acknowledgments

- Inspired by PyDew Valley (Clear Code)
- Nutritional data based on Singapore HPB guidelines
- Built with Pygame

## 📧 Contact

For questions about the code or suggestions for improvements, feel free to reach out!

---

**Happy Coding! 🎮🥗**
