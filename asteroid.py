import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        center = (int(self.position.x), int(self.position.y))
        pygame.draw.circle(surface, (255, 255, 255), center, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pos = self.position
        vel = self.velocity
        r = self.radius
        
               
        self.kill()

        if r <= ASTEROID_MIN_RADIUS:
            return

        # randomize the angle of the split
        random_angle = random.uniform(20, 50)

        a = vel.rotate(random_angle)
        b = vel.rotate(-random_angle)

        new_radius = r - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(pos.x, pos.y, new_radius)
        asteroid1.velocity = a * 1.2
        asteroid2 = Asteroid(pos.x, pos.y, new_radius)
        asteroid2.velocity = b * 1.2
