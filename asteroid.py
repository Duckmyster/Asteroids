import pygame
import random

from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS >= self.radius:
            return
        else:
            self.__split_angle = random.uniform(20, 50)
            self.__split_velocity1 = self.velocity.rotate(self.__split_angle)
            self.__split_velocity2 = self.velocity.rotate(-self.__split_angle)
            self.__split_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid = Asteroid(self.position.x, self.position.y, self.__split_radius)
            asteroid.velocity = self.__split_velocity1 * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, self.__split_radius)
            asteroid2.velocity = self.__split_velocity2 * 1.2