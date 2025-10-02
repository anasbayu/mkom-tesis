from random import randint
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SPEED = 5  # Adjust this value to change speed


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))    # Create the game window
    pygame.display.set_caption("Znake!")
    clock = pygame.time.Clock()  # Add clock for frame rate control
    font = pygame.font.Font(None, 36)  # Create font for score display
    running = True

    player = pygame.Rect(375, 275, 50, 50)  # A simple square as the player
    food = spawn_food()
    score = 0  # Local score variable

    while running:
        keys = receive_input()

        if keys == 'quit':
            running = False

        if keys == 'left':
            player.x -= PLAYER_SPEED
        if keys == 'right':
            player.x += PLAYER_SPEED
        if keys == 'up':
            player.y -= PLAYER_SPEED
        if keys == 'down':
            player.y += PLAYER_SPEED

        # Keep player within screen boundaries
        if player.left < 0:
            player.left = 0
        if player.right > SCREEN_WIDTH:
            player.right = SCREEN_WIDTH
        if player.top < 0:
            player.top = 0
        if player.bottom > SCREEN_HEIGHT:
            player.bottom = SCREEN_HEIGHT

        screen.fill((0, 0, 0))  # Fill the screen with black (refresh the display each frame)
        pygame.draw.rect(screen, (255, 255, 0), player)  # Draw the player

        # Draw the food
        pygame.draw.rect(screen, (0, 255, 0), food)
        
        # Display the score
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        pygame.display.update()   # Update the display

        # Check for collision between player and food
        if player.colliderect(food):
            print("Food collected!")
            # Store the current center position
            center_x, center_y = player.center
            
            # Increase player size
            player.width += 2
            player.height += 2
            
            # Re-center the player at the same position
            player.center = (center_x, center_y)
            
            # destroy the food and respawn
            score += 1
            food = spawn_food()
        
        clock.tick(60)  # Limit to 60 FPS

    pygame.quit()


def receive_input():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return 'quit'
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        return 'left'
    elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        return 'right'
    elif keys[pygame.K_UP] or keys[pygame.K_w]:
        return 'up'
    elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
        return 'down'
    elif keys[pygame.K_q] or keys[pygame.K_ESCAPE]:
        return 'quit'
    return None


def spawn_food():
    food_x = randint(0, SCREEN_WIDTH - 50)
    food_y = randint(0, SCREEN_HEIGHT - 50)
    return pygame.Rect(food_x, food_y, 50, 50)