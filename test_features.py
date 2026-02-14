"""
MakanQuest - Feature Demonstration Script
Run this to test that all components are working
"""
import pygame
import sys

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        import settings
        from game import Game
        from player import Player
        from states.menu import MenuState
        from states.avatar_select import AvatarSelectState
        from states.location_select import LocationSelectState
        from states.hawker import HawkerState
        from states.customize import CustomizeState
        from states.quiz import QuizState
        from states.summary import SummaryState
        from states.supermarket import SupermarketState
        from states.convenience import ConvenienceState
        print("✓ All imports successful!")
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False

def test_pygame():
    """Test pygame initialization"""
    print("\nTesting Pygame...")
    try:
        pygame.init()
        screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Test")
        pygame.quit()
        print("✓ Pygame working!")
        return True
    except Exception as e:
        print(f"✗ Pygame error: {e}")
        return False

def test_game_data():
    """Test that game data is properly configured"""
    print("\nTesting game data...")
    try:
        from settings import AVATAR_PROFILES, FOOD_DATABASE, QUIZ_QUESTIONS
        
        # Check avatars
        assert len(AVATAR_PROFILES) == 3, "Should have 3 avatars"
        print(f"✓ Found {len(AVATAR_PROFILES)} avatars")
        
        # Check foods
        assert len(FOOD_DATABASE) > 0, "Should have foods"
        print(f"✓ Found {len(FOOD_DATABASE)} food items")
        
        # Check quizzes
        total_questions = sum(len(q) for q in QUIZ_QUESTIONS.values())
        print(f"✓ Found {total_questions} quiz questions")
        
        return True
    except Exception as e:
        print(f"✗ Data error: {e}")
        return False

def test_player_movement():
    """Test player class"""
    print("\nTesting player movement...")
    try:
        from player import Player
        from settings import HAWKER_MAP
        
        player = Player(128, 128)
        
        # Test movement
        player.direction.x = 1
        player.move(0.016, HAWKER_MAP)
        
        print("✓ Player movement working!")
        return True
    except Exception as e:
        print(f"✗ Player error: {e}")
        return False

def test_game_flow():
    """Test basic game flow"""
    print("\nTesting game flow...")
    try:
        from game import Game
        from settings import GAME_STATES
        
        game = Game()
        
        # Test avatar selection
        game.selected_avatar = 'young_adult'
        assert game.selected_avatar == 'young_adult'
        
        # Test adding food
        game.add_food('chicken_rice')
        assert len(game.selected_foods) == 1
        assert game.nutrition_totals['calories'] > 0
        
        # Test nutrition status
        status = game.get_nutrition_status()
        assert 'calories' in status
        
        print("✓ Game flow working!")
        print(f"  - Added food: {game.selected_foods[0]['name']}")
        print(f"  - Calories: {game.nutrition_totals['calories']}")
        
        return True
    except Exception as e:
        print(f"✗ Game flow error: {e}")
        return False

def print_game_info():
    """Print useful game information"""
    print("\n" + "="*60)
    print("MAKANQUEST - GAME INFORMATION")
    print("="*60)
    
    from settings import AVATAR_PROFILES, FOOD_DATABASE, GAME_STATES
    
    print("\n📋 AVATARS:")
    for key, profile in AVATAR_PROFILES.items():
        print(f"  - {profile['name']} (Age {profile['age']})")
        print(f"    Max Calories: {profile['max_calories']}, Max Sodium: {profile['max_sodium']}mg")
    
    print("\n🍽️ FOOD LOCATIONS:")
    locations = {}
    for food_id, food in FOOD_DATABASE.items():
        loc = food['location']
        if loc not in locations:
            locations[loc] = []
        locations[loc].append(food['name'])
    
    for loc, foods in locations.items():
        print(f"  {loc.upper()}:")
        for food in foods:
            print(f"    - {food}")
    
    print("\n🎮 GAME CONTROLS:")
    print("  WASD/Arrows - Move player")
    print("  E/Space     - Interact with stalls")
    print("  Mouse       - Click buttons")
    print("  ESC         - Close menus")
    print("  Mouse Wheel - Scroll in summary")
    
    print("\n🎯 HOW TO PLAY:")
    print("  1. Select an avatar")
    print("  2. Visit different locations")
    print("  3. Choose and customize foods")
    print("  4. Answer nutrition quizzes")
    print("  5. Review your meal summary")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    print("MakanQuest - Feature Test")
    print("="*60)
    
    all_tests = [
        test_imports,
        test_pygame,
        test_game_data,
        test_player_movement,
        test_game_flow
    ]
    
    results = []
    for test in all_tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "="*60)
    passed = sum(results)
    total = len(results)
    
    if passed == total:
        print(f"✅ ALL TESTS PASSED ({passed}/{total})")
        print_game_info()
        print("\n🎮 Ready to play! Run: python main.py")
    else:
        print(f"⚠️  SOME TESTS FAILED ({passed}/{total})")
        print("Check the errors above and fix them before running the game.")
    
    print("="*60)
