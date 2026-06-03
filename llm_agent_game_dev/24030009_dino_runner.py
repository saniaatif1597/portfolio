import pygame
import random
import sys

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
FPS = 60
GRAVITY = 0.8
JUMP_VELOCITY = -15
GROUND_Y = 350
INITIAL_OBSTACLE_SPEED = 6

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 128, 0)
BROWN = (139, 69, 19)
RED = (255, 0, 0)
GREY = (128, 128, 128)

class Dinosaur:
    def __init__(self):
        self.height = 50
        self.width = 40
        self.x = 100
        self.y = GROUND_Y - self.height
        self.velocity_y = 0
        self.is_grounded = True
        self.is_ducking = False

    def jump(self):
        if self.is_grounded:
            self.velocity_y = JUMP_VELOCITY
            self.is_grounded = False

    def duck(self):
        self.is_ducking = True

    def stand(self):
        self.is_ducking = False

    def apply_gravity(self):
        self.velocity_y += GRAVITY

    def update(self):
        self.y += self.velocity_y
        if self.y + self.height > GROUND_Y:
            self.y = GROUND_Y - self.height
            self.is_grounded = True
            self.velocity_y = 0

class Cactus:
    def __init__(self, x):
        self.width = random.randint(20, 40)
        self.height = random.randint(40, 60)
        self.x = x
        self.y = GROUND_Y - self.height
        self.speed = INITIAL_OBSTACLE_SPEED

    def update(self):
        self.x -= self.speed

    def is_off_screen(self):
        return self.x < -self.width

class Pterodactyl:
    def __init__(self, x):
        self.width = 60
        self.height = 30
        self.x = x
        self.y = 250  # Changed to 250
        self.speed = INITIAL_OBSTACLE_SPEED
        self.wing_frame = 0

    def update(self):
        self.x -= self.speed
        self.wing_frame = (self.wing_frame + 1) % 30

    def is_off_screen(self):
        return self.x < -self.width

def draw_text(screen, text, x, y, color, font_size):
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dinosaur = Dinosaur()
    obstacles = []
    score = 0
    high_score = 0
    obstacle_spawn_timer = 0
    obstacle_speed = INITIAL_OBSTACLE_SPEED
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    dinosaur.jump()
                elif event.key == pygame.K_DOWN:
                    dinosaur.duck()
                elif event.key == pygame.K_r and game_over:
                    game_over = False
                    dinosaur = Dinosaur()
                    obstacles = []
                    score = 0
                    obstacle_spawn_timer = 0
                    obstacle_speed = INITIAL_OBSTACLE_SPEED
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    dinosaur.stand()

        if not game_over:
            dinosaur.apply_gravity()
            dinosaur.update()

            obstacle_spawn_timer += 1
            if obstacle_spawn_timer >= random.randint(80, 130):
                obstacle_spawn_timer = 0
                if random.random() < 0.5:
                    obstacles.append(Cactus(SCREEN_WIDTH))
                else:
                    obstacles.append(Pterodactyl(SCREEN_WIDTH))

            for obstacle in obstacles:
                obstacle.speed = obstacle_speed
                obstacle.update()
                if isinstance(obstacle, Cactus):
                    dino_rect = pygame.Rect(dinosaur.x, dinosaur.y, dinosaur.width, dinosaur.height if not dinosaur.is_ducking else dinosaur.height // 2)
                    cactus_rect = pygame.Rect(obstacle.x, obstacle.y, obstacle.width, obstacle.height)
                    if dino_rect.colliderect(cactus_rect):
                        game_over = True
                elif isinstance(obstacle, Pterodactyl):
                    dino_rect = pygame.Rect(dinosaur.x, dinosaur.y, dinosaur.width, dinosaur.height if not dinosaur.is_ducking else dinosaur.height // 2)
                    ptero_rect = pygame.Rect(obstacle.x, obstacle.y, obstacle.width, obstacle.height)
                    if dino_rect.colliderect(ptero_rect):
                        game_over = True
                if obstacle.is_off_screen():
                    obstacles.remove(obstacle)

            obstacle_speed += 0.002
            score += 1 / 60

            if score > high_score:
                high_score = score

        screen.fill(WHITE)
        pygame.draw.rect(screen, GREEN, (dinosaur.x, dinosaur.y, dinosaur.width, dinosaur.height if not dinosaur.is_ducking else dinosaur.height // 2))
        pygame.draw.rect(screen, GREEN, (dinosaur.x + dinosaur.width // 2 - 10, dinosaur.y - 20, 20, 20))
        pygame.draw.circle(screen, WHITE, (dinosaur.x + dinosaur.width // 2, dinosaur.y - 10), 5)
        pygame.draw.circle(screen, BLACK, (dinosaur.x + dinosaur.width // 2, dinosaur.y - 10), 2)
        if dinosaur.is_ducking:
            pygame.draw.rect(screen, BLACK, (dinosaur.x + dinosaur.width // 2 - 5, dinosaur.y + dinosaur.height // 2 - 10, 10, 10))
            pygame.draw.rect(screen, BLACK, (dinosaur.x + dinosaur.width // 2 - 15, dinosaur.y + dinosaur.height // 2 - 10, 10, 10))
        else:
            pygame.draw.rect(screen, BLACK, (dinosaur.x + dinosaur.width // 2 - 5, dinosaur.y + dinosaur.height - 10, 10, 10))
            pygame.draw.rect(screen, BLACK, (dinosaur.x + dinosaur.width // 2 - 15, dinosaur.y + dinosaur.height - 10, 10, 10))
        pygame.draw.line(screen, BLACK, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y))

        for obstacle in obstacles:
            if isinstance(obstacle, Cactus):
                pygame.draw.rect(screen, DARK_GREEN, (obstacle.x, obstacle.y, obstacle.width, obstacle.height))
                pygame.draw.rect(screen, DARK_GREEN, (obstacle.x - 10, obstacle.y + obstacle.height // 2, 10, 20))
                pygame.draw.rect(screen, DARK_GREEN, (obstacle.x + obstacle.width, obstacle.y + obstacle.height // 2 - 20, 10, 20))
            elif isinstance(obstacle, Pterodactyl):
                pygame.draw.ellipse(screen, BROWN, (obstacle.x, obstacle.y, obstacle.width, obstacle.height))
                if obstacle.wing_frame < 15:
                    pygame.draw.rect(screen, BROWN, (obstacle.x + obstacle.width, obstacle.y, 20, 10))
                else:
                    pygame.draw.rect(screen, BROWN, (obstacle.x + obstacle.width, obstacle.y + obstacle.height - 10, 20, 10))

        draw_text(screen, f'Score: {int(score)}', SCREEN_WIDTH - 150, 10, BLACK, 24)
        draw_text(screen, f'High Score: {int(high_score)}', SCREEN_WIDTH - 150, 40, BLACK, 24)

        if game_over:
            draw_text(screen, 'GAME OVER', SCREEN_WIDTH // 2 - 75, SCREEN_HEIGHT // 2 - 24, RED, 48)
            draw_text(screen, 'Press R to restart', SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 24, GREY, 24)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        pygame.quit()
        sys.exit()