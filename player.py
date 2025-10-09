from circleshape import CircleShape
import constants
import pygame
from pygame.math import Vector2
from shot import Shot
from constants import SHOT_RADIUS, PLAYER_SHOOT_SPEED
class Player(CircleShape):
    def __init__(self, x, y, shots_group):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shots = shots_group
        self.cooldown = 0.0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)
    def rotate(self, dt):
       self.rotation += constants.PLAYER_TURN_SPEED * dt
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * constants.PLAYER_SPEED * dt
    
    def update(self, dt):
        if self.cooldown > 0:
            self.cooldown -= dt
            if self.cooldown < 0:
                self.cooldown = 0
               
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
           self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE] and self.cooldown == 0:
            self.shoot()

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        direction = Vector2(0, 1).rotate(self.rotation)
        shot.velocity = direction * PLAYER_SHOOT_SPEED
        self.shots.add(shot)
        self.cooldown = constants.PLAYER_SHOOT_COOLDOWN