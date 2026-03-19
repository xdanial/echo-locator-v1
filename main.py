import pygame
import sys
import math
import asyncio # For github purposes
from settings import *
from entities import Player, Obstacle, Target

# ==========================================
#        (Error Handling Section)          #
# ==========================================
def safe_init():
    # Attempt to initialize Pygame safely, catching errors if they occur
    try:
        pygame.init()
        print("Pygame initialized correctly.")
    except Exception as e:
        print(f"Critical error while starting Pygame: {e}")
        sys.exit()

# ==========================================
#            MAIN GAME LOGIC               #
# ==========================================
async def main(): # Added async for github purposes
    safe_init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Echo Locator V1")
    clock = pygame.time.Clock()

    # Sprites group
    all_sprites = pygame.sprite.Group()
    obstacles = pygame.sprite.Group()

    # Create the player
    player = Player(50, HEIGHT // 2)
    all_sprites.add(player)

    # Create the target
    target = Target(700, HEIGHT // 2 - 25, 50, 50)
    all_sprites.add(target)

    # Create some obstacles (can be modified to create more or not)
    obs_list = [
        Obstacle(200, 100, 50, 400),
        Obstacle(400, 0, 50, 300),
        Obstacle(400, 450, 50, 150),
        Obstacle(600, 150, 50, 300)
    ]
    for obs in obs_list:
        obstacles.add(obs)
        all_sprites.add(obs)

    # Variables for the Pulse (Eco)
    pulse_active = False
    pulse_radius = 0
    max_pulse_radius = 200

    running = True
    while running:
        # 1. Handling events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Activate the pulse with the spacebar
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not pulse_active:
                    pulse_active = True
                    pulse_radius = 0

        # 2. LOGIC UPDATE
        all_sprites.update()

        # Pulse expansion logic
        if pulse_active:
            pulse_radius += 10 # Wave expansion speed
            if pulse_radius >= max_pulse_radius:
                pulse_active = False
            
            # Detect if the pulse touches an obstacle using distance calculation
            for obs in obstacles:
                # Calculate the distance from the player's center to the obstacle's center
                dist_x = obs.rect.centerx - player.rect.centerx
                dist_y = obs.rect.centery - player.rect.centery
                distance = math.hypot(dist_x, dist_y)
                
                if distance < pulse_radius + (obs.rect.width / 2):
                    obs.reveal()

        # Collision Detection
        # Player collides with obstacle -> Return to start
        if pygame.sprite.spritecollide(player, obstacles, False):
            player.rect.center = (50, HEIGHT // 2) # Reset position
            print("You crashed! Returning to start...")

        # Player collides with target -> Win
        if pygame.sprite.collide_rect(player, target):
            print("You Won!")
            running = False # End the game for now

        # 3. DRAWING (Render)
        screen.fill(BLACK) # Clear screen with black

        # Draw the target (Always visible)
        screen.blit(target.image, target.rect)

        # Draw obstacles ONLY if they have been revealed by the pulse
        for obs in obstacles:
            if obs.reveal_timer > 0:
                screen.blit(obs.image, obs.rect)

        # Draw the pulse as an unfilled circle (2 pixels thick)
        if pulse_active:
            pygame.draw.circle(screen, PULSE_COLOR, player.rect.center, pulse_radius, 2)

        # Draw the player (Always visible)
        screen.blit(player.image, player.rect)

        pygame.display.flip()
        clock.tick(FPS)
        await asyncio.sleep(0) # For github purposes/allow the browser to sleep

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    asyncio.run(main())