
import pygame.font

class Button:
    """A class to build buttons for the game."""

    def __init__(self, ai_game, msg):
        """Initialize button attributes."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Set the dimensions and properties of the button.
        self.width, self.height = 200, 50

        # button colors
        self.button_color = (240, 230, 200)
        self.hover_color = (250, 240, 210)
        self.text_color = (55, 50, 40)
        self.border_color = (100, 80, 60)
        self.font = pygame.font.SysFont(None, 42)

        # Build the button's rect object and center it.
        self.rect = pygame.Rect(
            0, 0, self.width, self.height
        )
        self.rect.center = self.screen_rect.center

        # The button message needs to be prepped only once.
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Turn msg into a rendered image and center text on the button."""
        self.msg_image = self.font.render(
            msg, True, self.text_color
        )
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw the button and then draw the message."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def set_position(self, center):
        self.rect.center = center
        self.msg_image_rect.center = self.rect.center