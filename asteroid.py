from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH, ASTEROID_TURN_SPEED
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        color = "white"
        center = self.position
        radius = self.radius
        line_width = LINE_WIDTH
        pygame.draw.circle(screen, color, center, radius, line_width)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angle = random.uniform(20, 50)
            child_1_rotation = self.velocity.rotate(new_angle)
            child_2_rotation = self.velocity.rotate(-new_angle)
            child_radius = self.radius - ASTEROID_MIN_RADIUS
            child_1 = Asteroid(self.position[0], self.position[1], child_radius)
            child_2 = Asteroid(self.position[0], self.position[1], child_radius)
            child_1.velocity = child_1_rotation
            child_2.velocity = child_2_rotation
