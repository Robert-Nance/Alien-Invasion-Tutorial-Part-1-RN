
from pathlib import Path

import pygame
from pygame.sprite import Sprite


class Ship(Sprite):
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        # Start with the original ship image.
        self.image = pygame.image.load(
            str(Path(__file__).resolve().parent / "images" / "PaperShip.png")
        )
        self.rect = self.image.get_rect()

        # Start at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom

        # Store the exact horizontal position.
        self.x = float(self.rect.x)

        # Movement flags.
        self.moving_right = False
        self.moving_left = False

        # Change the image if starting at a later level.
        self.change_image(ai_game.stats.level)

    
    def change_image(self, level):
        """Change the ship image based on the current level."""

        if level >= 2:
            image_name = "Level2Ship.png"
        else:
            image_name = "PaperShip.png"

        image_path = (
            Path(__file__).resolve().parent
            / "images"
            / image_name
        )

        # Preserve the ship's position if it already has a rectangle.
        if self.rect is not None:
            old_midbottom = self.rect.midbottom
        else:
            old_midbottom = self.screen_rect.midbottom

        self.image = pygame.image.load(str(image_path))
        self.rect = self.image.get_rect()
        self.rect.midbottom = old_midbottom

        self.x = float(self.rect.x)


    def update(self):
        """Update the ship's position based on movement flags."""

        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x

    def blitme(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
