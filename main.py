import pygame
import sys
from constants import *  # noqa: F403
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main(): 
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers =(updatable,drawable)
    Asteroid.containers =(asteroids, updatable, drawable)
    AsteroidField.containers =(updatable)
    asteroid_field = AsteroidField()
    Shot.containers = (shots,updatable,drawable)


    half_width = SCREEN_WIDTH/2
    half_height = SCREEN_HEIGHT/2
    player = Player(half_width,half_height)
    dt = 0
    clock = pygame.time.Clock()

    while (True):
        # Make the window button work
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.check_collisions(player):
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.check_collisions(shot):
                    shot.kill()
                    asteroid.split()

        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

        # Limit the Frame per second to 60s
        dt = clock.tick(60)/1000
        
        

if __name__ == "__main__":
    main()
