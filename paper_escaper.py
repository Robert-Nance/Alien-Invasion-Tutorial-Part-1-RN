import sys

from time import sleep

import pygame

from settings import Settings

from game_stats import GameStats

from scoreboard import Scoreboard

from button import Button

from ship import Ship

from bullet import Bullet

from alien import Alien

from pathlib import Path

from formation import (
    create_wedge,
    create_circle,
    create_diamond,
    create_rectangle
)


class PaperEscaper:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game and create game resources."""
        pygame.init()

        # Bullet sound effects
        sound_path = (
            Path(__file__).resolve().parent 
            / "sounds"
            / "BulletSound.wav"
        )
        self.bullet_sound_level1 = pygame.mixer.Sound(str(sound_path))

        level2_sound_path = (
            Path(__file__).resolve().parent 
            / "sounds"
            / "Level2BulletSound.wav"
        )
        self.bullet_sound_level2 = pygame.mixer.Sound(
            str(level2_sound_path)
            )

        self.bullet_sound_level1.set_volume(0.5)
        self.bullet_sound_level2.set_volume(0.5)

        self.bullet_sound = self.bullet_sound_level1

        # explosion sound effects
        explosion_path = (
            Path(__file__).resolve().parent
            / "sounds"
            / "CrumpleExplosion.wav"
        )

        self.explosion_sound_level1 = pygame.mixer.Sound(
            str(explosion_path)
        )

        level3_explosion_path = (
            Path(__file__).resolve().parent
            / "sounds"
            / "Level3Explosion.wav"
        )
        self.explosion_sound_level3 = pygame.mixer.Sound(
            str(level3_explosion_path)
        )
        self.explosion_sound_level1.set_volume(0.8)
        self.explosion_sound_level3.set_volume(0.8)

        self.explosion_sound = self.explosion_sound_level1

        # Button Sound
        button_sound_path = (
            Path(__file__).resolve().parent
            / "sounds"
            / "ButtonSound.wav"
        )
        
        self.button_sound = pygame.mixer.Sound(str(button_sound_path))
        
        self.button_sound.set_volume(0.8)

        # Background Music
        self.main_music = (
            Path(__file__).resolve().parent
            / "sounds"
            / "Level123_MainMenu.wav"
        )

        self.level4_music = (
            Path(__file__).resolve().parent
            / "sounds"
            / "Level4Music.wav"
        )

        self.game_over_music = (
            Path(__file__).resolve().parent
            / "sounds"
            / "GameOver.wav"
        )

        self.current_music = None

        self._play_music(self.main_music)

        # Settings
        self.settings = Settings()

        # Create the game window.
        self.screen = pygame.display.set_mode(
            (
                self.settings.screen_width,
                self.settings.screen_height,
            )
        )

            # background image
        self._change_background(1)

        pygame.display.set_caption("Paper Escaper - Track 2")

        # Create an instance to store game statistics.
        # and create a scoreboard.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        # Create the frame-rate clock.
        self.clock = pygame.time.Clock()

        # Create the ship.
        self.ship = Ship(self)

        # Create a group to store active bullets.
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        # Start Alien Invasion in an inactive state.
        self.game_active = False

        # Make the Play button.
        self.play_button = Button(self, "Play")
        self.play_button.set_position(
            (self.screen.get_rect().centerx, 350)
        )

        self.story_button = Button(self, "Story")
        self.story_button.set_position(
            (self.screen.get_rect().centerx, 420)
        )

        self.back_button = Button(self, "Back")
        self.back_button.set_position(
            (self.screen.get_rect().centerx, 650)
        )

        # Title Card
        self.title_font = pygame.font.SysFont("Courier New", 72, bold=True)
        self.title_image = self.title_font.render(
            "Paper Escaper", True, (55, 50, 40)
        )
        self.title_rect = self.title_image.get_rect()
        self.title_rect.centerx = self.screen.get_rect().centerx
        self.title_rect.y = 220

        self.story_active = False

    def _play_music(self, music_path):

        if self.current_music == music_path:
            return

        if self.current_music is not None:
            pygame.mixer.music.fadeout(1000)

        pygame.mixer.music.load(str(music_path))
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play(-1)

        self.current_music = music_path

    def _create_fleet(self):
        """Create an alien fleet using the current level's formation."""

        # Create a temporary alien to determine its dimensions.
        sample_alien = Alien(self)

        alien_width = sample_alien.rect.width
        alien_height = sample_alien.rect.height
        screen_width = self.screen.get_rect().width

        if self.stats.level == 1:
            positions = create_wedge(
                screen_width, alien_width, alien_height
            )
        elif self.stats.level == 2:
            positions = create_circle(
                screen_width, alien_width, alien_height
            )
        elif self.stats.level == 3:
            positions = create_diamond(
                screen_width, alien_width, alien_height
            )
        elif self.stats.level == 4:
            positions = create_rectangle(
                screen_width, alien_width, alien_height
            )

        # Create an alien at every generated position.
        for x, y in positions:
            self._create_alien(x, y)

    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keyboard and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Respond to clicks on the menu buttons."""

        # If the story is open, check for the Back button.
        if self.story_active:
            if self.back_button.rect.collidepoint(mouse_pos):
                self.button_sound.play()
                self.story_active = False
            return

        # Don't allow menu buttons to be clicked during gameplay.
        if self.game_active:
            return

        # Check whether the Story button was clicked.
        if self.story_button.rect.collidepoint(mouse_pos):
            self.button_sound.play()
            self.story_active = True
            return

        # Check whether the Play button was clicked.
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked:
            self.button_sound.play()
            self._play_music(self.main_music)
            # Reset the game settings.
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.ship.change_image(self.stats.level)
            self._change_background(self.stats.level)
            self.bullet_sound = self.bullet_sound_level1
            self.explosion_sound = self.explosion_sound_level1
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()

            self.game_active = True

            # Get rid of any remaining aliens and bullets.
            self.aliens.empty()
            self.bullets.empty()

            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()

            # Hide the mouse cursor.
            pygame.mouse.set_visible(False)

    def _check_keydown_events(self, event):
        """Respond to key presses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True

        elif event.key == pygame.K_q:
            pygame.quit()
            sys.exit()

        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a bullet if the limit has not been reached."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

            self.bullet_sound.play()

    def _update_bullets(self):
        """Update bullets and remove bullets off the screen."""
        self.bullets.update()

        # Remove bullets that have disappeared above the screen.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """Respond to bullet-alien collisions."""
        # Remove any bullets and aliens that have collided.
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)

        if collisions:
            self.explosion_sound.play()
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            # Destroy existing bullets and create a new fleet.
            self.bullets.empty()

            if self.stats.level < 4:
                self.settings.increase_speed()
                self.stats.level += 1
                self.ship.change_image(self.stats.level)
                self.sb.prep_ships()
                self._change_background(self.stats.level)

                if self.stats.level >= 2:
                    self.bullet_sound = self.bullet_sound_level2

                if self.stats.level >= 3:
                    self.explosion_sound = self.explosion_sound_level3

                if self.stats.level == 4:
                    self._play_music(self.level4_music)

                self.sb.prep_level()
                self._create_fleet()

            else:
                self.game_active = False
                pygame.mouse.set_visible(True)

    def _change_background(self, level):
        """Change the background image based on the current level."""
        if level >= 4:
            background_name = "Level4Background.png"
        else:
            background_name = "PaperBackground.jpg"

        background_path = (
            Path(__file__).resolve().parent
            / "images"
            / background_name
        )

        self.background = pygame.image.load(str(background_path))

        self.background = pygame.transform.scale(
            self.background,
            (self.settings.screen_width, self.settings.screen_height)
        )

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        # Decrement ships_left.
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            # Empty the list of aliens and bullets.
            self.aliens.empty()
            self.bullets.empty()

            # Create a new fleet and center the ship.
            self._create_fleet()
            self.ship.center_ship()

            # Pause.
            sleep(0.5)
        else:
            self.game_active = False
            self._play_music(self.game_over_music)
            pygame.mouse.set_visible(True)

    def _update_aliens(self):
        """Update the positions of all aliens in the fleet."""
        self._check_fleet_edges()
        self.aliens.update()

        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        # Look for aliens hitting the bottom of the screen.
        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the entire fleet and change the fleet's direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                # Treat this the same as if the ship got hit.
                self._ship_hit()
                break
    
    def _update_screen(self):
        """Redraw the screen and all game elements."""
        self.screen.blit(self.background, (0,0))

        if self.story_active:
            self._draw_story_screen()

        else:
            # Draw bullets.
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()

            # Draw the ship on top of the background.
            self.ship.blitme()
            self.aliens.draw(self.screen)

            # Draw the score information.
            self.sb.show_score()

            # Draw the Play button if the game is inactive.
            if not self.game_active:
                self.screen.blit(self.title_image, self.title_rect)
                self.play_button.draw_button()
                self.story_button.draw_button()

        # Display the completed frame.
        pygame.display.flip()

    def _draw_story_screen(self):
        """Display the story of Paper Escaper."""

        # Create the story text box.
        story_box = pygame.Rect(130, 100, 940, 620)

        pygame.draw.rect(
            self.screen,
            (245, 235, 205),
            story_box
        )

        pygame.draw.rect(
            self.screen,
            (60, 60, 60),
            story_box,
            4
        )

        # Create the title.
        title_font = pygame.font.SysFont(None, 60)
        title_image = title_font.render(
            "The Story of Paper Escaper",
            True,
            (30, 30, 30)
        )

        title_rect = title_image.get_rect(
            center=(self.screen.get_rect().centerx, 160)
        )

        self.screen.blit(title_image, title_rect)

        # Create the story text.
        story_font = pygame.font.SysFont("Courier New", 22)

        story_paragraphs = [
            "Robert was tasked with making a game for his Python class.",
            "Unsure of what he wanted the theme to be, he decided to",
            "use his background in art to come up with alien designs",
            "and level layouts.",
            "",
            "He gets closer and closer to having all the assets", 
            "with each completed level.",
            "",
            "Can you help him fully realize his vision and escape the page?"
        ]

        y_position = 230
        text_x = 190
        max_width = 820
        line_spacing = 8
        paragraph_spacing = 20

        for paragraph in story_paragraphs:
            words = paragraph.split()
            line = ""

            for word in words:
                test_line = line + word + " "

                if story_font.size(test_line)[0] <= max_width:
                    line = test_line
                else:
                    line_image = story_font.render(
                        line, True, (30, 30, 30)
                    )
                    self.screen.blit(
                        line_image, (text_x, y_position)
                    )

                    y_position += story_font.get_height() + line_spacing
                    line = word + " "

            if line:
                line_image = story_font.render(
                    line, True, (30, 30, 30)
                )
                self.screen.blit(
                    line_image, (text_x, y_position)
                )

                y_position += story_font.get_height() + line_spacing

            y_position += paragraph_spacing

        # Draw the Back button.
        self.back_button.draw_button()


if __name__ == "__main__":
    ai = PaperEscaper()
    ai.run_game()