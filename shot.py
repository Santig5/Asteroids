from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH
import pygame

class Shot(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        color = "white"
        center = self.position
        radius = self.radius
        line_width = LINE_WIDTH
        pygame.draw.circle(screen, color, center, radius, line_width)

    def update(self, dt):
        self.position += self.velocity * dt
