import time
import pygame
import random

from pathlib import Path

BASE_DIR = Path(__file__).parent

# FONT SETUP
pygame.font.init()
FONT = pygame.font.SysFont("comicsans", 20)


WIDTH, HEIGHT = (800, 600) # Pixels

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
BG = pygame.transform.scale(pygame.image.load(BASE_DIR / "bg1.jpg"), (WIDTH, HEIGHT))

pygame.display.set_caption("Galaxy Game 🚀")

# Player Setup
PLAYER_WIDTH = 20
PLAYER_HEIGHT = 40
PLAYER_VELOCITY = 5

# Enemies Setup
STAR_WIDTH = 10
STAR_HEIGHT = 20
STAR_VELOCITY = 1



def draw(player, elapsed_time: float, stars: list):
    WIN.blit(BG, (0, 0))
    
    time_text = FONT.render(f"{round(elapsed_time)}s", 1, "white")
    WIN.blit(time_text, (20, 20))
    
    pygame.draw.rect(WIN, "red", player)
    
    for star in stars:
        pygame.draw.rect(WIN, "white", star)
    
    pygame.display.update()



def main():
    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 9
    running = True
    
    star_add_increment = 2000
    star_count = 0
    hit = False
    
    
    player = pygame.Rect(
        (WIDTH // 2) - PLAYER_WIDTH // 2, 
        HEIGHT - PLAYER_HEIGHT - 10, 
        PLAYER_WIDTH, 
        PLAYER_HEIGHT
    )
    
    stars = []
    
    while running:
        star_count += clock.tick(120)
        elapsed_time = time.time() - start_time
        
        if star_count > star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
                stars.append(star)
                
            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0
                
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
                
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left - PLAYER_VELOCITY >= 0:
            player.x -= PLAYER_VELOCITY
        if keys[pygame.K_RIGHT] and player.right + PLAYER_VELOCITY <= WIDTH:
            player.x += PLAYER_VELOCITY
        if keys[pygame.K_UP] and player.top >= HEIGHT - 300:
            player.y -= PLAYER_VELOCITY
        if keys[pygame.K_DOWN] and player.bottom <= HEIGHT - PLAYER_VELOCITY - 10:
            player.y += PLAYER_VELOCITY
        
        if not hit: 
            for star in stars[:]:
                star: pygame.Rect
                star.y += STAR_VELOCITY
                
                if star.y > HEIGHT:
                    stars.remove(star)
                elif star.bottom >= player.top and star.colliderect(player):
                    stars.remove(star)
                    hit = True
                    break
                    
        if hit:
            lost_text = FONT.render("You Lost!", 1, "white")
            WIN.blit(lost_text, ((WIDTH // 2) - lost_text.get_width() / 2, (HEIGHT // 2) - lost_text.get_height() / 2))     
            pygame.display.update()
            pygame.time.delay(4000)
            main()
                

        draw(player, elapsed_time, stars)
                
    pygame.quit()
    
    
if __name__ == "__main__":
    print("Module Name: ", __file__)
    main()
    