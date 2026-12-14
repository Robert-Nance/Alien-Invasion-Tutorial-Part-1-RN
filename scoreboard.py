
import pygame.font
from pygame.sprite import Group

from ship import Ship

class Scoreboard:
    """A class to report scoring information."""

    def __init__(self, ai_game):
        """Initialize scorekeeping attributes."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        # Font settings for scoring information.
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont("Courier New", 48, bold=True)

        # Prepare the initial score images.
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def _draw_outlined_text(self, text_image, outline_image, text_rect):
        for x_offset in [-2, 0, 2]:
            for y_offset in [-2, 0, 2]:
                if x_offset != 0 or y_offset != 0:
                    outline_rect = text_rect.copy()
                    outline_rect.x += x_offset
                    outline_rect.y += y_offset

                    self.screen.blit(
                        outline_image,
                        outline_rect
                    )

        self.screen.blit(text_image, text_rect)

    def prep_ships(self):
        """Show how many ships are left."""
        self.ships = Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def prep_level(self):
        """Turn level into a rendered image."""
        level_str = str(self.stats.level)

        self.level_outline = self.font.render(
            level_str, True, (0, 0, 0)
            )
        self.level_image = self.font.render(
            level_str, True, (255, 255, 255)
            )

        # Position the level below the score.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    def prep_score(self):
        """Turn the score into a rendered image."""
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score:,}"

        self.score_outline = self.font.render(
            score_str, True, (0, 0, 0)
        )
        self.score_image = self.font.render(
            score_str, True, (255, 255, 255)
        )

        # Display the score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def show_score(self):
        """Draw the scores and level to the screen."""
        self._draw_outlined_text(self.score_image, self.score_outline, self.score_rect)
        self._draw_outlined_text(self.high_score_image, self.high_score_outline, self.high_score_rect)
        self._draw_outlined_text(self.level_image, self.level_outline, self.level_rect)
        self.ships.draw(self.screen)
    
    def check_high_score(self):
        """Check to see if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score() 

    def prep_high_score(self):
        """Turn the high score into a rendered image."""
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"{high_score:,}"

        self.high_score_outline = self.font.render(
            high_score_str, True, (0, 0, 0)
        )
        self.high_score_image = self.font.render(
            high_score_str, True, (255, 255, 255)
        )

        # Center the high score at the top of the screen.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    