"""
MakanQuest - A nutrition education game
Main game entry point
"""
import pygame
import sys
from settings import *
from game import Game

class MakanQuest:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("MakanQuest - Your Nutrition Journey")
        self.clock = pygame.time.Clock()
        self.game = Game()
        
    def run(self):
        while True:
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                self.game.handle_event(event)
            
            # Delta time for smooth movement
            dt = self.clock.tick(FPS) / 1000
            
            # Update
            self.game.update(dt)
            
            # Draw
            self.screen.fill(COLORS['background'])
            self.game.draw(self.screen)
            
            pygame.display.update()

if __name__ == '__main__':
    game = MakanQuest()
    game.run()
