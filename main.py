import pygame
from constants import *  # noqa: F403

def main(): 
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 
    print("Starting Asteroids!")
    while (True):
        # Make the window button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen,(0,0,0))
        pygame.display.flip()
        

if __name__ == "__main__":
    main()
