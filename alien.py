import pygame
from pygame.sprite import Sprite
from pathlib import Path
import random

class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # List of aliens.
        if ai_game.stats.level >= 3:
            alien_images = [
                "Level3Box.png",
                "Level3Cyclops.png",
                "Level3Horn.png"
            ]
        else:
            alien_images = [
                "Box.png",
                "Cyclops.png",
                "Horn.png"
            ]

        # Randomly select an alien.
        selected_image = random.choice(alien_images)

        # Load the alien image.
        image_path = Path(__file__).resolve().parent / "images" / selected_image
        self.image = pygame.image.load(str(image_path))
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

        self.frames = [
            self.image,
            pygame.transform.flip(self.image, True, False)
        ]

        self.frame_index = 0
        self.animation_delay = 250
        self.last_animation_time = pygame.time.get_ticks()

    def _animate(self):
        current_time = pygame.time.get_ticks()

        if current_time - self.last_animation_time >= self.animation_delay:
            self.frame_index = (self.frame_index + 1) % 2
            self.image = self.frames[self.frame_index]
            self.last_animation_time = current_time

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        self._animate()
        """Move the alien to the right or left."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x