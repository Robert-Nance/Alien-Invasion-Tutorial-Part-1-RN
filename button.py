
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
        self.paper_color = (240, 230, 200)
        self.hover_color = (250, 240, 210)
        self.text_color = (55, 50, 40)
        self.border_color = (100, 80, 60)
        self.shadow_color = (40, 40, 30)
        self.font = pygame.font.SysFont("Courier New", 42)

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
        """Draw a paper-style button."""

        # Create a slightly angled paper shape.
        x = self.rect.x
        y = self.rect.y
        w = self.rect.width
        h = self.rect.height

        points = [
            (x + 5, y),
            (x + w - 15, y),
            (x + w, y + 12),
            (x + w - 3, y + h - 5),
            (x + w - 15, y + h),
            (x + 5, y + h - 2),
            (x, y + h - 12)
        ]

        # Draw a shadow behind the paper.
        shadow_points = [
            (px + 5, py + 5) for px, py in points
        ]

        pygame.draw.polygon(
            self.screen,
            self.shadow_color,
            shadow_points
        )

        # Change paper color when hovered over.
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            color = self.hover_color
        else:
            color = self.paper_color

        # Draw the paper.
        pygame.draw.polygon(
            self.screen,
            color,
            points
        )

        # Draw the paper outline.
        pygame.draw.polygon(
            self.screen,
            self.border_color,
            points,
            2
        )

        # Draw a folded corner.
        pygame.draw.polygon(
            self.screen,
            (210, 195, 160),
            [
                (x + w - 15, y),
                (x + w - 15, y + 12),
                (x + w, y + 12)
            ]
        )

        # Draw the button text.
        self.screen.blit(
            self.msg_image,
            self.msg_image_rect
        )

    def set_position(self, center):
        self.rect.center = center
        self.msg_image_rect.center = self.rect.center