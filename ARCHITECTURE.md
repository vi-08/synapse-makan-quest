# MakanQuest - Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        main.py                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Game Loop (60 FPS)                                  │   │
│  │  • Handle Events (keyboard, mouse, quit)            │   │
│  │  • Update (delta time)                              │   │
│  │  • Draw (render to screen)                          │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                       game.py                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Game (State Manager)                                │   │
│  │  • Current state management                          │   │
│  │  • State transitions                                 │   │
│  │  • Game data storage:                                │   │
│  │    - selected_avatar                                 │   │
│  │    - nutrition_totals                                │   │
│  │    - selected_foods                                  │   │
│  │    - quiz_score                                      │   │
│  └─────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
         ┌───────────────┴───────────────┐
         │     State Pattern             │
         │  (Inspired by Stardew Valley) │
         └───────────────┬───────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ MenuState    │  │ AvatarSelect │  │ LocationSelect│
│              │  │              │  │              │
│ • Title      │  │ • 3 Avatars  │  │ • Hawker     │
│ • Start      │  │ • Profiles   │  │ • Supermarket│
│ • Quit       │  │ • Selection  │  │ • Convenience│
└──────────────┘  └──────────────┘  └──────────────┘
                                            │
                    ┌───────────────────────┼───────────────────┐
                    │                       │                   │
                    ▼                       ▼                   ▼
            ┌──────────────┐        ┌──────────────┐   ┌──────────────┐
            │ HawkerState  │        │ Supermarket  │   │ Convenience  │
            │              │        │              │   │              │
            │ • Tile map   │        │ • Simple     │   │ • Simple     │
            │ • Player     │        │   menu       │   │   menu       │
            │ • Movement   │        │ • Direct     │   │ • Direct     │
            │ • Collision  │        │   selection  │   │   selection  │
            │ • Food stalls│        └──────────────┘   └──────────────┘
            └──────┬───────┘
                   │
                   ▼
            ┌──────────────┐
            │ CustomizeState│
            │              │
            │ • Options    │
            │ • AI guidance│
            │ • Preview    │
            │ • Confirm    │
            └──────┬───────┘
                   │
                   ▼
            ┌──────────────┐
            │  QuizState   │
            │              │
            │ • Question   │
            │ • Options    │
            │ • Feedback   │
            │ • Score      │
            └──────┬───────┘
                   │
                   ▼
            ┌──────────────┐
            │ SummaryState │
            │              │
            │ • Foods list │
            │ • Nutrition  │
            │ • Analysis   │
            │ • Feedback   │
            └──────────────┘
```

## Data Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     settings.py                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Game Configuration & Data                          │   │
│  │                                                      │   │
│  │  AVATAR_PROFILES = {                                │   │
│  │    'young_adult': {...},                            │   │
│  │    'elderly': {...},                                │   │
│  │    'diabetic': {...}                                │   │
│  │  }                                                   │   │
│  │                                                      │   │
│  │  FOOD_DATABASE = {                                  │   │
│  │    'chicken_rice': {                                │   │
│  │      calories: 607, sodium: 1100, ...              │   │
│  │      customizable: True,                            │   │
│  │      options: {portion, skin, rice}                 │   │
│  │    },                                                │   │
│  │    ...                                               │   │
│  │  }                                                   │   │
│  │                                                      │   │
│  │  CUSTOMIZATION_EFFECTS = {...}                      │   │
│  │  QUIZ_QUESTIONS = {...}                             │   │
│  │  HAWKER_MAP = [...]                                 │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                         │
                         │ Imported by
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
    ┌────────┐     ┌────────┐     ┌────────┐
    │ States │     │  Game  │     │ Player │
    │        │     │        │     │        │
    │ Read   │     │ Update │     │ Use    │
    │ data   │     │ totals │     │ for    │
    │ for UI │     │ track  │     │ move   │
    └────────┘     └────────┘     └────────┘
```

## Player Movement System

```
┌─────────────────────────────────────────────────────────────┐
│                     player.py                               │
│                                                              │
│  Player Class                                                │
│  │                                                           │
│  ├─ input()                                                  │
│  │   └─ Read WASD/Arrow keys                               │
│  │       Set direction vector                               │
│  │                                                           │
│  ├─ move(dt, tilemap)                                       │
│  │   ├─ Move X: rect.x += direction.x * speed * dt         │
│  │   │   └─ if collision: undo X movement                   │
│  │   │                                                       │
│  │   └─ Move Y: rect.y += direction.y * speed * dt         │
│  │       └─ if collision: undo Y movement                   │
│  │                                                           │
│  ├─ check_collision(tilemap)                                │
│  │   ├─ Convert pixel position → tile coordinates          │
│  │   ├─ Check all tiles player overlaps                    │
│  │   └─ Return True if any tile is obstacle (1)            │
│  │                                                           │
│  └─ draw(screen, camera_offset)                             │
│      └─ Draw at rect position - camera offset               │
│                                                              │
└─────────────────────────────────────────────────────────────┘

Tile Map Structure:
0 = Walkable floor
1 = Wall/Obstacle (blocks movement)
2 = Food stall (walkable, interactable)
3 = Exit

Player Rect: 48x48 pixels
Tile Size: 64x64 pixels
Speed: 200 pixels/second
```

## State Pattern Implementation

```
┌─────────────────────────────────────────────────────────────┐
│                  State Base Class                           │
│                  (states/state.py)                          │
│                                                              │
│  class State:                                                │
│      def __init__(self, game):                              │
│          self.game = game  # Reference to game manager      │
│                                                              │
│      def enter(self):      # Called when state starts       │
│      def exit(self):       # Called when state ends         │
│      def handle_event(e):  # Process pygame events          │
│      def update(dt):       # Update logic                   │
│      def draw(screen):     # Render graphics                │
│                                                              │
│      # Helper methods:                                       │
│      def draw_button(...)                                   │
│      def draw_text(...)                                     │
│      def draw_panel(...)                                    │
└─────────────────────────────────────────────────────────────┘
                         │
                         │ Inherited by all states
                         │
    ┌────────────────────┼────────────────────┐
    │                    │                    │
    ▼                    ▼                    ▼
┌──────────┐      ┌──────────┐        ┌──────────┐
│ Menu     │      │ Hawker   │        │ Quiz     │
│ State    │      │ State    │        │ State    │
│          │      │          │        │          │
│ Custom:  │      │ Custom:  │        │ Custom:  │
│ - Buttons│      │ - Player │        │ - Q&A    │
│ - Title  │      │ - Map    │        │ - Score  │
└──────────┘      └──────────┘        └──────────┘
```

## Nutrition Calculation System

```
┌─────────────────────────────────────────────────────────────┐
│              Food Selection & Customization                 │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
            ┌────────────────────────┐
            │  1. Base Food          │
            │     chicken_rice       │
            │     calories: 607      │
            │     sodium: 1100       │
            │     cholesterol: 85    │
            │     protein: 25        │
            └────────┬───────────────┘
                     │
                     ▼
            ┌────────────────────────┐
            │  2. Customizations     │
            │     portion: small     │
            │     skin: no_skin      │
            │     rice: brown        │
            └────────┬───────────────┘
                     │
                     ▼
            ┌────────────────────────┐
            │  3. Apply Effects      │
            │                        │
            │  For each custom:      │
            │    nutrient *= effect  │
            │                        │
            │  small: 0.75x          │
            │  no_skin: 0.7x chol    │
            │  brown: 1.05x protein  │
            └────────┬───────────────┘
                     │
                     ▼
            ┌────────────────────────┐
            │  4. Final Nutrition    │
            │     calories: 455      │
            │     sodium: 825        │
            │     cholesterol: 45    │
            │     protein: 20        │
            └────────┬───────────────┘
                     │
                     ▼
            ┌────────────────────────┐
            │  5. Add to Totals      │
            │                        │
            │  game.nutrition_totals │
            │    ['calories'] += 455 │
            │    ['sodium'] += 825   │
            │    etc.                │
            └────────┬───────────────┘
                     │
                     ▼
            ┌────────────────────────┐
            │  6. Check Limits       │
            │                        │
            │  Compare to avatar's   │
            │  max_calories,         │
            │  max_sodium, etc.      │
            │                        │
            │  Generate status:      │
            │  'good', 'over', 'low' │
            └────────────────────────┘
```

## AI Guidance System

```
┌─────────────────────────────────────────────────────────────┐
│               Current (Rule-Based) System                   │
└─────────────────────────────────────────────────────────────┘

Input:
├─ Food being customized
├─ Avatar profile (age, conditions, limits)
├─ Current nutrition totals
└─ Available customization options

    ↓
    
┌─────────────────────────────────────────┐
│  Rule Engine                            │
│                                          │
│  IF sodium > 70% of limit THEN           │
│    recommend "less gravy"                │
│                                          │
│  IF 'diabetes' in conditions THEN        │
│    recommend "brown rice"                │
│    recommend "0-25% sugar"               │
│                                          │
│  IF 'hypertension' THEN                  │
│    recommend "remove skin"               │
│                                          │
│  IF calories low THEN                    │
│    recommend "larger portion OK"         │
└─────────────────────────────────────────┘

    ↓

Output:
"As someone with diabetes, choose brown rice for better 
blood sugar control. Request less gravy to reduce sodium.
Removing chicken skin reduces cholesterol by 30%."

┌─────────────────────────────────────────────────────────────┐
│            Future (Claude API) System                       │
└─────────────────────────────────────────────────────────────┘

Input (same as above)
    ↓
┌─────────────────────────────────────────┐
│  Anthropic Claude API                   │
│                                          │
│  POST /v1/messages                       │
│  {                                       │
│    "model": "claude-sonnet-4-...",      │
│    "messages": [{                        │
│      "role": "user",                     │
│      "content": "You are a nutrition..." │
│    }]                                    │
│  }                                       │
└─────────────────────────────────────────┘
    ↓
More nuanced, personalized recommendations
Better handling of edge cases
Natural language explanations
