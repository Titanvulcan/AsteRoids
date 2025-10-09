import sys
import time
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
            
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, shots)
   
    asteroid_field = AsteroidField()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                 return 
        dt = clock.tick(60) / 1000 
        updatable.update(dt)
        shots.update(dt)

        screen.fill("black")           
        for s in drawable:             
            s.draw(screen)
        for shot in shots:                
            shot.draw(screen)
        pygame.display.flip() 

        for asteroid in asteroids:
            if asteroid.collides_with(player):            
                font = pygame.font.Font(None, 64)
                text = font.render("Game over!", True, (255, 255, 255))
                text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))             
        
                for _ in range(3):
                    screen.fill((255, 0, 0))
                    screen.blit(text, text_rect)
                    pygame.display.flip()
                    pygame.time.wait(120)
                    screen.fill((0, 0, 0))
                    screen.blit(text, text_rect)
                    pygame.display.flip()
                    pygame.time.wait(120) 

                print("Game over!", flush=True)
                time.sleep(0.5)
                pygame.quit()
                sys.exit()     
                                                                       
            for shot in shots: 
                if asteroid.collides_with(shot):
                    shot.kill() 
                    asteroid.split()
                      
                
if __name__ == "__main__":
    main()
