import pygame
import sys
import random
import math
import os
import statistics

# Initialize Pygame
pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("My Pygame Game")

# Window settings
WIDTH = screen.get_width()
HEIGHT = screen.get_height()

# Frame rate
clock = pygame.time.Clock()
FPS = 60

# EXPERIMENTAL VARIABLES
Vision_On = True
Hunger_On = True
# Stack the controls vertically down the top-right corner.
SPEED_BUTTON_RECT = pygame.Rect(WIDTH - 205, 30, 175, 60)
VISION_CIRCLE_CLOSE_RECT = pygame.Rect(WIDTH - 205, 100, 175, 60)
HUNGER_DISPLAY_RECT = pygame.Rect(WIDTH - 205, 170, 175, 60)

# Object sizes
SIZE_SCALE = 1.5
GOOBLET_RADIUS = int(25 * SIZE_SCALE)
# Small invisible triangular no-go zones in the four arena corners.
CORNER_BARRIER_SIZE = 100
PREDATOR_RADIUS = int(75 * SIZE_SCALE)
PREDATOR_HITBOX_RADIUS = 50
PREDATOR_HITBOX_SIZE = PREDATOR_HITBOX_RADIUS * 2
BUSH_SIZE = int(40 * SIZE_SCALE)
FRUIT_RADIUS = int(5 * SIZE_SCALE)

GOOBLET_SIZE = GOOBLET_RADIUS * 2
PREDATOR_SIZE = PREDATOR_RADIUS * 2

# Find the folder containing this Python file.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Find the assets folder inside the project.
ASSET_DIR = os.path.join(BASE_DIR, "assets")

# Load the sprites from the assets folder.
male_image_path = os.path.join(ASSET_DIR, "New Piskel-1.png-3.png")
GOOBLET_MALE_IMAGE = pygame.image.load(male_image_path).convert_alpha()

female_image_path = os.path.join(ASSET_DIR, "New Piskel-2.png.png")
GOOBLET_FEMALE_IMAGE = pygame.image.load(female_image_path).convert_alpha()

predator_image_path = os.path.join(ASSET_DIR, "Gooblet_Predator.png")
PREDATOR_IMAGE = pygame.image.load(predator_image_path).convert_alpha()

# Resize all sprites
GOOBLET_MALE_IMAGE = pygame.transform.scale(
    GOOBLET_MALE_IMAGE,
    (GOOBLET_SIZE, GOOBLET_SIZE)
)

GOOBLET_FEMALE_IMAGE = pygame.transform.scale(
    GOOBLET_FEMALE_IMAGE,
    (GOOBLET_SIZE, GOOBLET_SIZE)
)

PREDATOR_IMAGE = pygame.transform.scale(
    PREDATOR_IMAGE,
    (PREDATOR_SIZE, PREDATOR_SIZE)
)

# Colors (RGB)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 100, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (40, 40, 40)
LIGHT_BLUE = (100, 180, 255)
PURPLE = (160, 80, 255)
ORANGE = (255, 150, 0)
PINK = (255, 20, 147)
BLACK = (0, 0, 0)

# Variables used to pass inherited traits to newborn Gooblets
ID_var = None
health_var = None
vision_dist_var = None
max_hunger_var = None
speed_var = None
gender_var = None
colour_var = None

# Stores which pairs of Gooblets were touching during the previous frame.
pairs_touching_last_frame = set()
wolf_pairs_touching_last_frame = set()

# SPEED SETTINGS
SPEED_LEVELS = [1, 2, 4, 8, 16]
Speed_Up = 1

# GOOBLETS
GOOBLETS = [
    {
        "ID": 1,
        "pos 1": WIDTH / 2,
        "pos 2": HEIGHT / 2,
        "health": 100,
        "vision_dist": 150,
        "hunger": 22,
        "max_hunger": 75,
        "colour": BLUE,
        "speed": 2,
        "chase_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Male",
        "Flight": False,
        "Flight_Timer": 0,
        "Fleeing_From": None
    },

    {
        "ID": 2,
        "pos 1": WIDTH / 6,
        "pos 2": HEIGHT / 4,
        "health": 100,
        "vision_dist": 150,
        "hunger": 22,
        "max_hunger": 75,
        "colour": BLUE,
        "speed": 2,
        "chase_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Male",
        "Flight": False,
        "Flight_Timer": 0,
        "Fleeing_From": None
    },

    {
        "ID": 3,
        "pos 1": WIDTH / 4,
        "pos 2": HEIGHT / 4,
        "health": 100,
        "vision_dist": 150,
        "hunger": 22,
        "max_hunger": 75,
        "colour": PINK,
        "speed": 2,
        "chase_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Female",
        "Flight": False,
        "Flight_Timer": 0,
        "Fleeing_From": None
    },

    {
        "ID": 4,
        "pos 1": WIDTH / 8,
        "pos 2": HEIGHT / 2,
        "health": 100,
        "vision_dist": 150,
        "hunger": 22,
        "max_hunger": 75,
        "colour": PINK,
        "speed": 2,
        "chase_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Female",
        "Flight": False,
        "Flight_Timer": 0,
        "Fleeing_From": None
    }
]

# PREDATORS
WOLFS = [
    {
        "ID": 1,
        "pos 1": WIDTH / 8 + 100,
        "pos 2": HEIGHT / 8 + 100,
        "health": 20,
        "vision_dist": 200,
        "hunger": 40,
        "max_hunger": 110,
        "colour": RED,
        "speed": 1.9,
        "attack_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Male",
        "Attack": False
    },
    {
        "ID": 2,
        "pos 1": WIDTH / 8 + 200,
        "pos 2": HEIGHT / 8 + 200,
        "health": 20,
        "vision_dist": 200,
        "hunger": 40,
        "max_hunger": 110,
        "colour": RED,
        "speed": 1.9,
        "attack_gooblets": True,
        "Wander": True,
        "wander_x": 0,
        "wander_y": 0,
        "wander_timer": 0,
        "pause_timer": 0,
        "touching border": False,
        "was_touching_border": False,
        "reproduction_timer": 0,
        "Gender": "Female",
        "Attack": False
    }
]

# ENVIRONMENTAL OBJECTS
Bushes = [
    {
        "fruits": 5,
        "pos": (int(WIDTH * 0.10), int(HEIGHT * 0.20))
    },
    {
        "fruits": 5,
        "pos": (int(WIDTH * 0.35), int(HEIGHT * 0.65))
    },
    {
        "fruits": 5,
        "pos": (int(WIDTH * 0.50), int(HEIGHT * 0.15))
    },
    {
        "fruits": 5,
        "pos": (int(WIDTH * 0.65), int(HEIGHT * 0.70))
    },
    {
        "fruits": 5,
        "pos": (int(WIDTH * 0.85), int(HEIGHT * 0.30))
    }
]

# FOOD REPLENISHING
last_food_replenish = 0
FOOD_REPLENISH_INTERVAL = 30000

BACKGROUND = (25, 25, 35)

# Fonts
pygame.font.init()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)
large_font = pygame.font.Font(None, 64)


# Draws text on the screen.
def draw_text(text, font, color, x, y, center=False):
    text_surface = font.render(str(text), True, color)
    text_rect = text_surface.get_rect()

    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)

    screen.blit(text_surface, text_rect)


def keep_gooblet_out_of_corner_barriers(gooblet):
    """Keep the Gooblet's full square hitbox outside four invisible triangles."""
    x = gooblet["pos 1"]
    y = gooblet["pos 2"]
    radius = GOOBLET_RADIUS
    required_distance = CORNER_BARRIER_SIZE + (2 * radius)

    # Top-left triangle.
    overlap = required_distance - (x + y)
    if overlap > 0:
        x += overlap / 2
        y += overlap / 2

    # Top-right triangle.
    overlap = required_distance - (WIDTH - x + y)
    if overlap > 0:
        x -= overlap / 2
        y += overlap / 2

    # Bottom-left triangle.
    overlap = required_distance - (x + HEIGHT - y)
    if overlap > 0:
        x += overlap / 2
        y -= overlap / 2

    # Bottom-right triangle.
    overlap = required_distance - (WIDTH - x + HEIGHT - y)
    if overlap > 0:
        x -= overlap / 2
        y -= overlap / 2

    gooblet["pos 1"] = max(radius, min(WIDTH - radius, x))
    gooblet["pos 2"] = max(radius, min(HEIGHT - radius, y))


# Timers for hunger, health, and reproduction cooldowns
last_hunger_update = 0
last_health_update = 0
last_reproduction_timer_update = 0

# Count predator births. Once the first two babies are born,
# every predator's speed increases from 1.6 to 1.8.
predator_birth_count = 0
PREDATOR_SPEED_AFTER_TWO_BIRTHS = 1.8

# Simulation time advances faster when Speed_Up is increased.
game_time = 0.0
last_real_time = pygame.time.get_ticks()

# Move toward a target without stepping past it. This prevents high-speed
# simulation settings from making predators overshoot and jitter around targets.
def move_predator_towards(wolf, target_x, target_y, stop_distance=0):
    dx = target_x - wolf["pos 1"]
    dy = target_y - wolf["pos 2"]
    distance = math.hypot(dx, dy)

    if distance <= stop_distance or distance == 0:
        return

    remaining_distance = distance - stop_distance
    step = min(wolf["speed"] * Speed_Up, remaining_distance)
    wolf["pos 1"] += (dx / distance) * step
    wolf["pos 2"] += (dy / distance) * step


# Keep wandering predators inside the screen and turn them inward at walls.
def move_predator_wandering(wolf):
    step = wolf["speed"] * Speed_Up
    next_x = wolf["pos 1"] + wolf["wander_x"] * step
    next_y = wolf["pos 2"] + wolf["wander_y"] * step
    margin = PREDATOR_HITBOX_RADIUS

    if next_x < margin or next_x > WIDTH - margin:
        wolf["wander_x"] *= -1
        next_x = wolf["pos 1"] + wolf["wander_x"] * step

    if next_y < margin or next_y > HEIGHT - margin:
        wolf["wander_y"] *= -1
        next_y = wolf["pos 2"] + wolf["wander_y"] * step

    wolf["pos 1"] = max(margin, min(WIDTH - margin, next_x))
    wolf["pos 2"] = max(margin, min(HEIGHT - margin, next_y))

    # Re-normalize the direction so movement remains consistent.
    direction_length = math.hypot(wolf["wander_x"], wolf["wander_y"])
    if direction_length > 0:
        wolf["wander_x"] /= direction_length
        wolf["wander_y"] /= direction_length


# Main game loop
running = True

while running:

    # Handle keyboard and window events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                if SPEED_BUTTON_RECT.collidepoint(event.pos):
                    current_speed_index = SPEED_LEVELS.index(Speed_Up)
                    Speed_Up = SPEED_LEVELS[
                        (current_speed_index + 1) % len(SPEED_LEVELS)
                    ]
                elif VISION_CIRCLE_CLOSE_RECT.collidepoint(event.pos):
                    Vision_On = not Vision_On
                elif HUNGER_DISPLAY_RECT.collidepoint(event.pos):
                    Hunger_On = not Hunger_On

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # Advance simulation time without changing the display frame rate.
    real_time = pygame.time.get_ticks()
    real_elapsed = real_time - last_real_time
    game_time += real_elapsed * Speed_Up
    last_real_time = real_time

    # Replenish one fruit per bush every 30 seconds of simulation time.
    if game_time - last_food_replenish >= FOOD_REPLENISH_INTERVAL:
        replenishments = int(
            (game_time - last_food_replenish) // FOOD_REPLENISH_INTERVAL
        )

        for Bush in Bushes:
            Bush["fruits"] = min(5, Bush["fruits"] + replenishments)

        last_food_replenish += replenishments * FOOD_REPLENISH_INTERVAL

    # Reduce reproduction cooldowns once per second.
    if game_time - last_reproduction_timer_update >= 1000:

        elapsed_seconds = (
            game_time - last_reproduction_timer_update
        ) // 1000

        for Gooblet in GOOBLETS:
            Gooblet["reproduction_timer"] = max(
                0,
                Gooblet["reproduction_timer"] - elapsed_seconds
            )

        for wolf in WOLFS:
            wolf["reproduction_timer"] = max(
                0,
                wolf["reproduction_timer"] - elapsed_seconds
            )

        last_reproduction_timer_update += elapsed_seconds * 1000

    # Hunger decreases once per second.
    if game_time - last_hunger_update >= 1000:

        elapsed_seconds = (
            game_time - last_hunger_update
        ) // 1000

        for Gooblet in GOOBLETS:
            Gooblet["hunger"] -= elapsed_seconds

        for wolf in WOLFS:
            wolf["hunger"] -= elapsed_seconds

        last_hunger_update += elapsed_seconds * 1000

    # Gooblets and Wolves lose 25 health per second while starving.
    if game_time - last_health_update >= 1000:

        elapsed_seconds = (
            game_time - last_health_update
        ) // 1000

        for Gooblet in GOOBLETS:
            if Gooblet["hunger"] <= 0:
                Gooblet["health"] -= 25 * elapsed_seconds

        for wolf in WOLFS:
            if wolf["hunger"] <= 0:
                wolf["health"] -= 25 * elapsed_seconds

        last_health_update += elapsed_seconds * 1000

    # Draw the background first so it does not cover anything drawn afterward.
    screen.fill(GRAY)

    # Draw vision circles only when the toggle is enabled.
    if Vision_On:
        for Gooblet in GOOBLETS:
            pygame.draw.circle(
                screen,
                RED,
                (
                    int(Gooblet["pos 1"]),
                    int(Gooblet["pos 2"])
                ),
                int(Gooblet["vision_dist"]),
                2
            )

        for wolf in WOLFS:
            pygame.draw.circle(
                screen,
                RED,
                (
                    int(wolf["pos 1"]),
                    int(wolf["pos 2"])
                ),
                int(wolf["vision_dist"]),
                2
            )

    # Draw bushes.
    for Bush in Bushes:
        pygame.draw.rect(
            screen,
            DARK_GREEN,
            (*Bush["pos"], BUSH_SIZE, BUSH_SIZE)
        )

    # Fruit positions relative to the top-left corner of a bush.
    fruit_positions = [
        (15, 15),
        (45, 15),
        (15, 37),
        (45, 37),
        (30, 30)
    ]

    # Draw the available fruit in each bush.
    for bush in Bushes:
        bx, by = bush["pos"]

        for i in range(bush["fruits"]):
            fruit_x = int(bx + fruit_positions[i][0])
            fruit_y = int(by + fruit_positions[i][1])

            pygame.draw.circle(
                screen,
                RED,
                (fruit_x, fruit_y),
                FRUIT_RADIUS
            )

    # ==================== MAIN PREDATOR LOOP ====================

    for wolf in WOLFS[:]:

        # Remove Wolves whose health has reached zero.
        if wolf["health"] <= 0:
            WOLFS.remove(wolf)
            continue

        # Draw the Predator sprite centered on its position.
        screen.blit(
            PREDATOR_IMAGE,
            (
                int(wolf["pos 1"] - PREDATOR_RADIUS),
                int(wolf["pos 2"] - PREDATOR_RADIUS)
            )
        )

        # Display hunger above the Wolf only when the hunger display is enabled.
        if Hunger_On:
            draw_text(
                f"Hunger: {wolf['hunger']}",
                small_font,
                BLACK,
                int(wolf["pos 1"]),
                int(wolf["pos 2"]) - 40,
                center=True
            )

        # Create the Wolf's hitbox, independent of its visual size.
        wolf_rect = pygame.Rect(
            wolf["pos 1"] - PREDATOR_HITBOX_RADIUS,
            wolf["pos 2"] - PREDATOR_HITBOX_RADIUS,
            PREDATOR_HITBOX_SIZE,
            PREDATOR_HITBOX_SIZE
        )

        # Create a rectangular search area around the Wolf.
        vision_rect = pygame.Rect(
            wolf["pos 1"] - wolf["vision_dist"],
            wolf["pos 2"] - wolf["vision_dist"],
            wolf["vision_dist"] * 2,
            wolf["vision_dist"] * 2
        )

        # Target Gooblet the Wolf might choose to approach.
        target_gooblet = None
        closest_distance = float("inf")

        found_gooblet = False
        target_mate = None
        closest_mate_distance = float("inf")

        # Predators only look for mates when well-fed, healthy, and off cooldown.
        if (
            wolf["hunger"] > wolf["max_hunger"] * 0.65
            and wolf["health"] >= 15
            and wolf["reproduction_timer"] == 0
        ):
            for other_wolf in WOLFS:
                if (
                    other_wolf["ID"] == wolf["ID"]
                    or other_wolf["Gender"] == wolf["Gender"]
                    or other_wolf["reproduction_timer"] > 0
                    or other_wolf["health"] < 15
                    or other_wolf["hunger"] <= other_wolf["max_hunger"] * 0.65
                ):
                    continue

                dx = other_wolf["pos 1"] - wolf["pos 1"]
                dy = other_wolf["pos 2"] - wolf["pos 2"]
                distance = math.hypot(dx, dy)

                if distance <= wolf["vision_dist"] and distance < closest_mate_distance:
                    closest_mate_distance = distance
                    target_mate = other_wolf

        # 1. FIND A GOOBLET WHEN HUNGRY
        if (
            target_mate is None
            and wolf["attack_gooblets"]
            and wolf["hunger"] <= 35
        ):

            for Gooblet in GOOBLETS:

                Other_rect = pygame.Rect(
                    Gooblet["pos 1"] - GOOBLET_RADIUS,
                    Gooblet["pos 2"] - GOOBLET_RADIUS,
                    GOOBLET_SIZE,
                    GOOBLET_SIZE
                )

                # Check rectangular overlap, then circular distance.
                if vision_rect.colliderect(Other_rect):

                    dx = Gooblet["pos 1"] - wolf["pos 1"]
                    dy = Gooblet["pos 2"] - wolf["pos 2"]
                    distance = math.hypot(dx, dy)

                    # Choose the closest Gooblet inside vision.
                    if distance <= wolf["vision_dist"]:

                        if distance < closest_distance:
                            closest_distance = distance
                            target_gooblet = Gooblet

        # 2. CHASE A MATE OR A GOOBLET
        if target_mate is not None:
            wolf["Wander"] = False
            wolf["Attack"] = False

            move_predator_towards(
                wolf,
                target_mate["pos 1"],
                target_mate["pos 2"],
                PREDATOR_HITBOX_RADIUS * 1.5
            )

        elif target_gooblet is not None:
            found_gooblet = True
            wolf["Wander"] = False

            # Move toward the target without overshooting its hitbox.
            move_predator_towards(
                wolf,
                target_gooblet["pos 1"],
                target_gooblet["pos 2"],
                PREDATOR_HITBOX_RADIUS + GOOBLET_RADIUS
            )

            wolf_rect.center = (wolf["pos 1"], wolf["pos 2"])

            target_gooblet_rect = pygame.Rect(
                target_gooblet["pos 1"] - GOOBLET_RADIUS,
                target_gooblet["pos 2"] - GOOBLET_RADIUS,
                GOOBLET_SIZE,
                GOOBLET_SIZE
            )

            if wolf_rect.colliderect(target_gooblet_rect):
                wolf["Attack"] = True
                target_gooblet["health"] -= 15 * (real_elapsed / 1000) * Speed_Up

                if target_gooblet["health"] <= 0:
                    wolf["hunger"] = wolf["max_hunger"]
                    wolf["Attack"] = False
            else:
                wolf["Attack"] = False

        # 3. WANDER IF NO TARGET WAS FOUND
        if target_mate is None and not found_gooblet:
            wolf["Wander"] = True

        # 4. WANDERING MOVEMENT
        if wolf["Wander"]:
            if wolf["pause_timer"] > 0:
                wolf["pause_timer"] = max(
                    0,
                    wolf["pause_timer"] - Speed_Up
                )

                if wolf["pause_timer"] == 0:
                    # Pick a fresh random direction after the short pause.
                    angle = random.uniform(0, math.tau)
                    wolf["wander_x"] = math.cos(angle)
                    wolf["wander_y"] = math.sin(angle)
                    wolf["wander_timer"] = random.randint(200, 360)

            elif wolf["wander_timer"] <= 0:
                # Pause briefly before choosing another direction.
                wolf["pause_timer"] = FPS

            else:
                move_predator_wandering(wolf)
                wolf["wander_timer"] = max(
                    0,
                    wolf["wander_timer"] - Speed_Up
                )

        # 6. KEEP WOLVES INSIDE THE SCREEN
        wolf["pos 1"] = max(
            PREDATOR_HITBOX_RADIUS,
            min(
                WIDTH - PREDATOR_HITBOX_RADIUS,
                wolf["pos 1"]
            )
        )

        wolf["pos 2"] = max(
            PREDATOR_HITBOX_RADIUS,
            min(
                HEIGHT - PREDATOR_HITBOX_RADIUS,
                wolf["pos 2"]
            )
        )

    # ==================== PREDATOR REPRODUCTION ====================

    original_wolves = WOLFS[:]
    wolf_pairs_touching_this_frame = set()

    for i, wolf in enumerate(original_wolves):
        wolf_rect = pygame.Rect(
            wolf["pos 1"] - PREDATOR_HITBOX_RADIUS,
            wolf["pos 2"] - PREDATOR_HITBOX_RADIUS,
            PREDATOR_HITBOX_SIZE,
            PREDATOR_HITBOX_SIZE
        )

        for other in original_wolves[i + 1:]:
            other_rect = pygame.Rect(
                other["pos 1"] - PREDATOR_HITBOX_RADIUS,
                other["pos 2"] - PREDATOR_HITBOX_RADIUS,
                PREDATOR_HITBOX_SIZE,
                PREDATOR_HITBOX_SIZE
            )

            if not wolf_rect.colliderect(other_rect):
                continue

            if wolf["Gender"] == other["Gender"]:
                continue

            pair_key = tuple(sorted((wolf["ID"], other["ID"])))
            wolf_pairs_touching_this_frame.add(pair_key)

            if (
                pair_key in wolf_pairs_touching_last_frame
                or wolf["reproduction_timer"] > 0
                or other["reproduction_timer"] > 0
                or wolf["hunger"] <= wolf["max_hunger"] * 0.65
                or other["hunger"] <= other["max_hunger"] * 0.65
                or wolf["health"] < 15
                or other["health"] < 15
            ):
                continue

            # Predator offspring inherit traits with smaller mutations.
            baby_gender = random.choice(["Male", "Female"])
            baby_speed = max(
                0.5,
                (wolf["speed"] + other["speed"]) / 2
                + random.uniform(-0.15, 0.15)
            )
            baby_vision = max(
                50,
                int((wolf["vision_dist"] + other["vision_dist"]) / 2
                    + random.randint(-10, 10))
            )
            baby_max_hunger = max(
                30,
                int((wolf["max_hunger"] + other["max_hunger"]) / 2
                    + random.randint(-5, 5))
            )
            baby_health = max(
                5,
                int((wolf["health"] + other["health"]) / 2
                    + random.randint(-2, 2))
            )

            baby = {
                "ID": max((w["ID"] for w in WOLFS), default=0) + 1,
                "pos 1": (wolf["pos 1"] + other["pos 1"]) / 2,
                "pos 2": (wolf["pos 2"] + other["pos 2"]) / 2,
                "health": baby_health,
                "vision_dist": baby_vision,
                "hunger": baby_max_hunger,
                "max_hunger": baby_max_hunger,
                "colour": RED,
                "speed": baby_speed,
                "attack_gooblets": True,
                "Wander": True,
                "wander_x": 0,
                "wander_y": 0,
                "wander_timer": 0,
                "pause_timer": 0,
                "touching border": False,
                "was_touching_border": False,
                "reproduction_timer": 0,
                "Gender": baby_gender,
                "Attack": False
            }

            WOLFS.append(baby)
            predator_birth_count += 1

            # After the first two predator babies are born, increase
            # the speed of every predator to 1.8.
            if predator_birth_count == 2:
                for predator in WOLFS:
                    predator["speed"] = PREDATOR_SPEED_AFTER_TWO_BIRTHS

                print("The first two predator babies have been born! Predator speed is now 1.8.")

            # Five minutes of simulation time between predator births.
            wolf["reproduction_timer"] = 300
            other["reproduction_timer"] = 300

            print(
                f"New predator: ID {baby['ID']} | "
                f"Gender: {baby_gender} | "
                f"Health: {baby_health} | "
                f"Vision: {baby_vision} | "
                f"Speed: {baby_speed:.2f}"
            )

    wolf_pairs_touching_last_frame = wolf_pairs_touching_this_frame

    # ==================== MAIN GOOBLET LOOP ====================

    for Gooblet in GOOBLETS[:]:

        # Remove Gooblets whose health has reached zero.
        if Gooblet["health"] <= 0:
            GOOBLETS.remove(Gooblet)
            continue

        # Choose the correct sprite based on gender.
        if Gooblet["Gender"] == "Male":
            Gooblet_image = GOOBLET_MALE_IMAGE
        else:
            Gooblet_image = GOOBLET_FEMALE_IMAGE

        # Draw the Gooblet sprite centered on its position.
        screen.blit(
            Gooblet_image,
            (
                int(
                    Gooblet["pos 1"]
                    - GOOBLET_RADIUS
                ),
                int(
                    Gooblet["pos 2"]
                    - GOOBLET_RADIUS
                )
            )
        )

        # Display hunger above the Gooblet only when the hunger display is enabled.
        if Hunger_On:
            draw_text(
                f"Hunger: {Gooblet['hunger']}",
                small_font,
                BLACK,
                int(Gooblet["pos 1"]),
                int(Gooblet["pos 2"]) - 40,
                center=True
            )

        # Create a rectangle matching the Gooblet's size.
        Gooblet_rect = pygame.Rect(
            Gooblet["pos 1"] - GOOBLET_RADIUS,
            Gooblet["pos 2"] - GOOBLET_RADIUS,
            GOOBLET_SIZE,
            GOOBLET_SIZE
        )

        # Create a rectangular search area around the Gooblet.
        vision_rect = pygame.Rect(
            Gooblet["pos 1"] - Gooblet["vision_dist"],
            Gooblet["pos 2"] - Gooblet["vision_dist"],
            Gooblet["vision_dist"] * 2,
            Gooblet["vision_dist"] * 2
        )

        # Check whether the Gooblet can see a Wolf.
        # This checks the Wolves in list order, not nearest distance.
        visible_wolf = None

        for wolf in WOLFS:

            dx = wolf["pos 1"] - Gooblet["pos 1"]
            dy = wolf["pos 2"] - Gooblet["pos 2"]

            distance = math.hypot(dx, dy)

            if distance <= Gooblet["vision_dist"]:
                visible_wolf = wolf
                break

        # FLIGHT DECISION

        # A Wolf is visible: start fleeing.
        if visible_wolf is not None:

            Gooblet["Flight"] = True

            # Refresh the fleeing timer while the Wolf is visible.
            Gooblet["Flight_Timer"] = game_time + 3000

            # Remember the Wolf's last known position.
            Gooblet["Fleeing_From"] = (
                visible_wolf["pos 1"],
                visible_wolf["pos 2"]
            )

            # Move away from the visible Wolf.
            dx = Gooblet["pos 1"] - visible_wolf["pos 1"]
            dy = Gooblet["pos 2"] - visible_wolf["pos 2"]

            distance = math.hypot(dx, dy)

            if distance > 0:

                Gooblet["pos 1"] += (
                    dx / distance * Gooblet["speed"] * Speed_Up
                )

                Gooblet["pos 2"] += (
                    dy / distance * Gooblet["speed"] * Speed_Up
                )

        # Continue fleeing if the Wolf is no longer visible.
        elif Gooblet["Flight"]:

            if game_time <= Gooblet["Flight_Timer"]:

                wolf_x, wolf_y = Gooblet["Fleeing_From"]

                dx = Gooblet["pos 1"] - wolf_x
                dy = Gooblet["pos 2"] - wolf_y

                distance = math.hypot(dx, dy)

                # Run away from the Wolf's last known position.
                if distance > 0:

                    Gooblet["pos 1"] += (
                        dx / distance * Gooblet["speed"] * Speed_Up
                    )

                    Gooblet["pos 2"] += (
                        dy / distance * Gooblet["speed"] * Speed_Up
                    )

            else:
                Gooblet["Flight"] = False
                Gooblet["Fleeing_From"] = None

        # Remember whether the Gooblet is currently fleeing.
        in_emergency_mode = Gooblet["Flight"]

        # Targets the Gooblet might choose to approach.
        target_gooblet = None
        target_bush = None
        closest_distance = float("inf")

        found_gooblet = False
        found_bush = False

        # 1. FIND ANOTHER GOOBLET
        # Gooblets do not search for mates while fleeing.
        if (
            not in_emergency_mode
            and Gooblet["chase_gooblets"]
            and Gooblet["hunger"] > 35
            and Gooblet["reproduction_timer"] == 0
        ):

            for Other_Gooblet in GOOBLETS:

                # Ignore itself and Gooblets currently on cooldown.
                if (
                    Other_Gooblet["ID"] == Gooblet["ID"]
                    or Other_Gooblet["reproduction_timer"] > 0
                ):
                    continue

                Other_rect = pygame.Rect(
                    Other_Gooblet["pos 1"] - GOOBLET_RADIUS,
                    Other_Gooblet["pos 2"] - GOOBLET_RADIUS,
                    GOOBLET_SIZE,
                    GOOBLET_SIZE
                )

                # Check rectangular overlap, then circular distance.
                if (
                    vision_rect.colliderect(Other_rect)
                    and Other_Gooblet["Gender"]
                    != Gooblet["Gender"]
                ):

                    dx = (
                        Other_Gooblet["pos 1"]
                        - Gooblet["pos 1"]
                    )

                    dy = (
                        Other_Gooblet["pos 2"]
                        - Gooblet["pos 2"]
                    )

                    distance = math.hypot(dx, dy)

                    if distance <= Gooblet["vision_dist"]:

                        if distance < closest_distance:
                            closest_distance = distance
                            target_gooblet = Other_Gooblet

        # 2. CHASE THE OTHER GOOBLET
        if target_gooblet is not None:

            found_gooblet = True
            Gooblet["Wander"] = False

            dx = (
                target_gooblet["pos 1"]
                - Gooblet["pos 1"]
            )

            dy = (
                target_gooblet["pos 2"]
                - Gooblet["pos 2"]
            )

            distance = math.hypot(dx, dy)

            # Move toward the target without moving directly on top of it.
            if distance > GOOBLET_SIZE:
                Gooblet["pos 1"] += (
                    dx / distance * Gooblet["speed"] * Speed_Up
                )

                Gooblet["pos 2"] += (
                    dy / distance * Gooblet["speed"] * Speed_Up
                )

        # 3. FIND FOOD WHEN HUNGRY
        # Gooblets do not search for food while fleeing.
        if (
            not in_emergency_mode
            and Gooblet["hunger"] <= 20
            and not found_gooblet
        ):

            closest_distance = float("inf")

            for Bush in Bushes:

                # Empty bushes cannot be selected as food targets.
                if Bush["fruits"] <= 0:
                    continue

                bx, by = Bush["pos"]

                dx = (
                    bx + BUSH_SIZE / 2
                    - Gooblet["pos 1"]
                )

                dy = (
                    by + BUSH_SIZE / 2
                    - Gooblet["pos 2"]
                )

                distance = math.hypot(dx, dy)

                # Only choose bushes within vision.
                if distance <= Gooblet["vision_dist"]:

                    if distance < closest_distance:
                        closest_distance = distance
                        target_bush = Bush

            if target_bush is not None:

                found_bush = True
                Gooblet["Wander"] = False

                bx, by = target_bush["pos"]

                dx = (
                    bx + BUSH_SIZE / 2
                    - Gooblet["pos 1"]
                )

                dy = (
                    by + BUSH_SIZE / 2
                    - Gooblet["pos 2"]
                )

                distance = math.hypot(dx, dy)

                # Move toward the center of the selected bush.
                if distance > 0:
                    Gooblet["pos 1"] += (
                        dx / distance
                        * Gooblet["speed"] * Speed_Up
                    )

                    Gooblet["pos 2"] += (
                        dy / distance
                        * Gooblet["speed"] * Speed_Up
                    )

                # Update the Gooblet's rectangle after moving.
                Gooblet_rect = pygame.Rect(
                    Gooblet["pos 1"] - GOOBLET_RADIUS,
                    Gooblet["pos 2"] - GOOBLET_RADIUS,
                    GOOBLET_SIZE,
                    GOOBLET_SIZE
                )

                # Check whether the Gooblet has reached the bush.
                Bush_rect = pygame.Rect(
                    *target_bush["pos"],
                    BUSH_SIZE,
                    BUSH_SIZE
                )

                if Gooblet_rect.colliderect(Bush_rect):

                    if (
                        Gooblet["hunger"]
                        < Gooblet["max_hunger"]
                    ):
                        Gooblet["hunger"] = (
                            Gooblet["max_hunger"]
                        )

                        target_bush["fruits"] -= 1

        # 4. WANDER IF NO TARGET WAS FOUND
        if not in_emergency_mode:

            if not found_gooblet and not found_bush:
                Gooblet["Wander"] = True

        else:
            Gooblet["Wander"] = False

        # 5. BORDER DETECTION
        Gooblet["touching border"] = (
            Gooblet["pos 1"] <= GOOBLET_RADIUS
            or Gooblet["pos 1"] >= WIDTH - GOOBLET_RADIUS
            or Gooblet["pos 2"] <= GOOBLET_RADIUS
            or Gooblet["pos 2"] >= HEIGHT - GOOBLET_RADIUS
        )

        moving_into_wall = (
            (
                Gooblet["pos 1"] <= GOOBLET_RADIUS
                and Gooblet["wander_x"] < 0
            )
            or (
                Gooblet["pos 1"]
                >= WIDTH - GOOBLET_RADIUS
                and Gooblet["wander_x"] > 0
            )
            or (
                Gooblet["pos 2"] <= GOOBLET_RADIUS
                and Gooblet["wander_y"] < 0
            )
            or (
                Gooblet["pos 2"]
                >= HEIGHT - GOOBLET_RADIUS
                and Gooblet["wander_y"] > 0
            )
        )

        # Pause briefly when the Gooblet first tries to wander into a wall.
        if (
            Gooblet["Wander"]
            and Gooblet["touching border"]
            and moving_into_wall
            and Gooblet["pause_timer"] == 0
            and not Gooblet["was_touching_border"]
        ):
            Gooblet["pause_timer"] = FPS

        Gooblet["was_touching_border"] = (
            Gooblet["touching border"]
        )

        # 6. WANDERING MOVEMENT
        # Emergency mode prevents normal wandering movement.
        if Gooblet["Wander"] and not in_emergency_mode:

            if Gooblet["pause_timer"] > 0:

                Gooblet["pause_timer"] = max(
                    0,
                    Gooblet["pause_timer"] - Speed_Up
                )

                if Gooblet["pause_timer"] == 0:

                    # Choose a random direction using an angle.
                    angle = random.uniform(0, math.tau)

                    Gooblet["wander_x"] = math.cos(angle)
                    Gooblet["wander_y"] = math.sin(angle)

                    # Reverse the horizontal direction if at a side wall.
                    if Gooblet["pos 1"] <= GOOBLET_RADIUS:
                        Gooblet["wander_x"] = abs(
                            Gooblet["wander_x"]
                        )

                    elif (
                        Gooblet["pos 1"]
                        >= WIDTH - GOOBLET_RADIUS
                    ):
                        Gooblet["wander_x"] = -abs(
                            Gooblet["wander_x"]
                        )

                    # Reverse the vertical direction if at a top/bottom wall.
                    if Gooblet["pos 2"] <= GOOBLET_RADIUS:
                        Gooblet["wander_y"] = abs(
                            Gooblet["wander_y"]
                        )

                    elif (
                        Gooblet["pos 2"]
                        >= HEIGHT - GOOBLET_RADIUS
                    ):
                        Gooblet["wander_y"] = -abs(
                            Gooblet["wander_y"]
                        )

                    Gooblet["wander_timer"] = random.randint(
                        200,
                        360
                    )

            elif Gooblet["wander_timer"] <= 0:
                Gooblet["pause_timer"] = FPS

            else:

                # Move in the chosen direction.
                Gooblet["pos 1"] += (
                    Gooblet["wander_x"]
                    * Gooblet["speed"] * Speed_Up
                )

                Gooblet["pos 2"] += (
                    Gooblet["wander_y"]
                    * Gooblet["speed"] * Speed_Up
                )

                Gooblet["wander_timer"] = max(
                    0,
                    Gooblet["wander_timer"] - Speed_Up
                )

        # 7. KEEP GOOBLETS OUT OF THE INVISIBLE CORNER TRIANGLES.
        # The full square Gooblet hitbox is kept outside each triangle.
        keep_gooblet_out_of_corner_barriers(Gooblet)

        # 8. KEEP GOOBLETS INSIDE THE SCREEN
        Gooblet["pos 1"] = max(
            GOOBLET_RADIUS,
            min(
                WIDTH - GOOBLET_RADIUS,
                Gooblet["pos 1"]
            )
        )

        Gooblet["pos 2"] = max(
            GOOBLET_RADIUS,
            min(
                HEIGHT - GOOBLET_RADIUS,
                Gooblet["pos 2"]
            )
        )

    # 9. REPRODUCTION
    original_gooblets = GOOBLETS[:]
    pairs_touching_this_frame = set()

    for i, Gooblet in enumerate(original_gooblets):

        Gooblet_rect = pygame.Rect(
            Gooblet["pos 1"] - GOOBLET_RADIUS,
            Gooblet["pos 2"] - GOOBLET_RADIUS,
            GOOBLET_SIZE,
            GOOBLET_SIZE
        )

        for Other in original_gooblets[i + 1:]:

            Other_rect = pygame.Rect(
                Other["pos 1"] - GOOBLET_RADIUS,
                Other["pos 2"] - GOOBLET_RADIUS,
                GOOBLET_SIZE,
                GOOBLET_SIZE
            )

            # Reproduction can happen only when opposite genders collide.
            if Gooblet_rect.colliderect(Other_rect):

                if (
                    Gooblet["Gender"] == "Male"
                    and Other["Gender"] == "Female"
                ) or (
                    Gooblet["Gender"] == "Female"
                    and Other["Gender"] == "Male"
                ):

                    pair_key = tuple(sorted((
                        Gooblet["ID"],
                        Other["ID"]
                    )))

                    pairs_touching_this_frame.add(pair_key)

                    # Skip pairs already touching last frame or on cooldown.
                    if (
                        pair_key in pairs_touching_last_frame
                        or Gooblet["reproduction_timer"] > 0
                        or Other["reproduction_timer"] > 0
                    ):
                        continue

                    # Randomly choose the newborn's gender.
                    gender_var = random.choice(
                        ["Male", "Female"]
                    )

                    # Inherit average parental speed, with variation.
                    speed_var = (
                        Other["speed"]
                        + Gooblet["speed"]
                    ) / 2 + random.randint(-2, 2)

                    if speed_var <= 0:
                        speed_var = 0.5

                    # Inherit average max hunger (satiety capacity), with a
                    # slightly larger mutation each time a Gooblet is born.
                    max_hunger_var = (
                        Other["max_hunger"]
                        + Gooblet["max_hunger"]
                    ) / 2 + random.randint(-8, 8)

                    # Inherit vision distance with random variation.
                    vision_dist_var = (
                        Other["vision_dist"]
                        + Gooblet["vision_dist"]
                    ) / 2 + random.randint(-15, 15)

                    # Inherit health with random variation.
                    health_var = (
                        Other["health"]
                        + Gooblet["health"]
                    ) / 2 + random.randint(-7, 7)

                    # Give the newborn an ID one greater than the highest ID.
                    ID_var = max(
                        g["ID"] for g in GOOBLETS
                    ) + 1

                    # Assign colour consistently with gender.
                    if gender_var == "Male":
                        colour_var = BLUE
                    else:
                        colour_var = PINK

                    # Create the newborn halfway between its parents.
                    baby = {
                        "ID": ID_var,
                        "pos 1": (
                            Gooblet["pos 1"]
                            + Other["pos 1"]
                        ) / 2,
                        "pos 2": (
                            Gooblet["pos 2"]
                            + Other["pos 2"]
                        ) / 2,
                        "health": health_var,
                        "vision_dist": vision_dist_var,
                        "hunger": 22,
                        "max_hunger": max_hunger_var,
                        "colour": colour_var,
                        "speed": speed_var,
                        "chase_gooblets": True,
                        "Wander": True,
                        "wander_x": 0,
                        "wander_y": 0,
                        "wander_timer": 0,
                        "pause_timer": 0,
                        "touching border": False,
                        "was_touching_border": False,
                        "reproduction_timer": 0,
                        "Gender": gender_var,
                        "Flight": False,
                        "Flight_Timer": 0,
                        "Fleeing_From": None
                    }

                    GOOBLETS.append(baby)

                    # Print the newborn's stats.
                    print(
                        f"New baby stats: "
                        f"ID: {ID_var} | "
                        f"Gender: {gender_var} | "
                        f"Colour: {colour_var} | "
                        f"Health: {health_var} | "
                        f"Vision distance: {vision_dist_var} | "
                        f"Max hunger: {max_hunger_var} | "
                        f"Speed: {speed_var}"
                    )

                    # Prevent both parents reproducing again for 30 seconds.
                    Gooblet["reproduction_timer"] = 30
                    Other["reproduction_timer"] = 30

    # Remember pairs touching this frame.
    pairs_touching_last_frame = pairs_touching_this_frame

    # Display avr speed
    if GOOBLETS:
        average_gooblet_speed = round(
            statistics.mean(Gooblet["speed"] for Gooblet in GOOBLETS), 2
        )
        average_gooblet_vision = round(
            statistics.mean(Gooblet["vision_dist"] for Gooblet in GOOBLETS), 2
        )
        average_gooblet_max_hunger = round(
            statistics.mean(Gooblet["max_hunger"] for Gooblet in GOOBLETS), 2
        )

        draw_text(
            f"Average Gooblet speed: {average_gooblet_speed}",
            font,
            BLACK,
            20,
            20
        )
        draw_text(
            f"Average Gooblet vision: {average_gooblet_vision}",
            font,
            BLACK,
            20,
            60
        )
        draw_text(
            f"Average Gooblet satiety: {average_gooblet_max_hunger}",
            font,
            BLACK,
            20,
            100
        )

    # Draw the speed button beside the vision-circle toggle.
    pygame.draw.rect(
        screen,
        (211, 211, 211),
        SPEED_BUTTON_RECT,
        border_radius=12
    )

    draw_text(
        f"Speed: {Speed_Up}x",
        small_font,
        BLACK,
        SPEED_BUTTON_RECT.centerx,
        SPEED_BUTTON_RECT.centery,
        center=True
    )

    # Draw the hunger-display toggle button.
    pygame.draw.rect(
        screen,
        (211, 211, 211),
        HUNGER_DISPLAY_RECT,
        border_radius=12
    )

    draw_text(
        f"Hunger: {'ON' if Hunger_On else 'OFF'}",
        small_font,
        BLACK,
        HUNGER_DISPLAY_RECT.centerx,
        HUNGER_DISPLAY_RECT.centery,
        center=True
    )

    # Draw the vision-circle toggle button last so it stays visible.
    pygame.draw.rect(
        screen,
        (211, 211, 211),
        VISION_CIRCLE_CLOSE_RECT,
        border_radius=12
    )

    draw_text(
        f"Vision: {'ON' if Vision_On else 'OFF'}",
        small_font,
        BLACK,
        VISION_CIRCLE_CLOSE_RECT.centerx,
        VISION_CIRCLE_CLOSE_RECT.centery,
        center=True
    )

    # Update the display and maintain the target frame rate.
    pygame.display.flip()
    clock.tick(FPS)

# Clean up when the game closes.
pygame.quit()
sys.exit()
