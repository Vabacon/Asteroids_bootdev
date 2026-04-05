import pygame
import sys
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from constants import *
from logger import log_state, log_event

def main():
    print(f"Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroid_field = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroidfield = AsteroidField()


    clock = pygame.time.Clock()
    dt = 0

    while True:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        updatable.update(dt)
        for _ in drawable:
            _.draw(screen)
        
        for _ in asteroids:
            if _.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for _ in asteroids:
            for shot in shots:
                if _.collides_with(shot):
                    log_event("asteroid_shot")
                    _.split()
                    shot.kill()
        
        pygame.display.flip()

        dt = clock.tick(60)/1000
        log_state()

if __name__ == "__main__":
    main()

