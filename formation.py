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

def create_circle(screen_width, alien_width, alien_height):
    """Return a circular formation."""
    positions = []

    number_of_aliens = 12
    center_x = screen_width // 2
    center_y = 180

    radius = 120

    for i in range(number_of_aliens):
        angle = (2 * math.pi * i) / number_of_aliens

        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)

        positions.append((int(x), int(y)))

    return positions

def create_diamond(screen_width, alien_width, alien_height):
    """Return a diamond formation."""
    positions = []

    rows = 5
    spacing_x = alien_width + 15
    spacing_y = alien_height + 15

    center_x = screen_width // 2

    for row in range(rows):
        aliens_in_row = rows - abs(rows // 2 - row) * 2
        start_x = center_x - ((aliens_in_row - 1) * spacing_x) // 2
        y = 50 + row * spacing_y

        for column in range(aliens_in_row):
            x = start_x + column * spacing_x
            positions.append((x, y))

    return positions

def create_rectangle(screen_width, alien_width, alien_height):
    """Return a rectangular formation."""
    positions = []

    rows = 4
    columns = 8
    spacing_x = alien_width + 15
    spacing_y = alien_height + 15

    total_width = columns * spacing_x
    start_x = (screen_width - total_width) // 2

    for row in range(rows):
        y = 50 + row * spacing_y

        for column in range(columns):
            x = start_x + column * spacing_x
            positions.append((x, y))

    return positions