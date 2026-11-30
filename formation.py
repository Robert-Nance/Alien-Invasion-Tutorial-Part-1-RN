import math

def create_wedge(screen_width, alien_width, alien_height):
    """Return positions for a wedge formation."""
    positions = []

    rows = 5
    spacing_x = alien_width + 15
    spacing_y = alien_height + 15

    center_x = screen_width // 2

    for row in range(rows):
        aliens_in_row = (row * 2) + 1
        start_x = center_x - ((aliens_in_row - 1) * spacing_x) // 2
        y = 50 + row * spacing_y

        for column in range(aliens_in_row):
            x = start_x + column * spacing_x
            positions.append((x, y))

    return positions