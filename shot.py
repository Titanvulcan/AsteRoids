import pygame
from circleshape import CircleShape
from pygame.math import Vector2

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.velocity = Vector2(0, 0)

    def draw(self, surface):
        center = (int(self.position.x), int(self.position.y))
        pygame.draw.circle(surface, (255, 255, 255), center, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt