import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# Game variables
GRAVITY = 0.5
MAX_DROP_SPEED = 10
JUMP_STRENGTH = -10
PIPE_SPEED = -3
PIPE_GAP = 120
PIPE_WIDTH = 60
PIPE_SPAWN_RATE = 90  # frames between pipe spawns

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 10
        self.velocity = 0
        
    def flap(self):
        self.velocity = JUMP_STRENGTH
        
    def update(self):
        # Apply gravity
        self.velocity += GRAVITY
        self.velocity = min(self.velocity, MAX_DROP_SPEED)
        
        # Update position
        self.y += self.velocity
        
    def draw(self, screen):
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.radius)
        
    def get_rect(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                          self.radius * 2, self.radius * 2)


class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = PIPE_WIDTH
        # Random gap position
        self.gap_y = random.randint(50, SCREEN_HEIGHT - PIPE_GAP - 50)
        self.passed = False
        
    def update(self):
        self.x += PIPE_SPEED
        
    def draw(self, screen):
        # Top pipe
        pygame.draw.rect(screen, GREEN, (self.x, 0, self.width, self.gap_y))
        # Bottom pipe
        pygame.draw.rect(screen, GREEN, 
                        (self.x, self.gap_y + PIPE_GAP, self.width, 
                         SCREEN_HEIGHT - self.gap_y - PIPE_GAP))
        
    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, self.width, self.gap_y)
        bottom_rect = pygame.Rect(self.x, self.gap_y + PIPE_GAP, self.width,
                                  SCREEN_HEIGHT - self.gap_y - PIPE_GAP)
        return top_rect, bottom_rect
        
    def is_off_screen(self):
        return self.x + self.width < 0


class FlappyBirdGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
        self.reset_game()
        
    def reset_game(self):
        self.bird = Bird(SCREEN_WIDTH // 4, SCREEN_HEIGHT // 2)
        self.pipes = []
        self.score = 0
        self.frame_counter = 0
        self.game_over = False
        self.game_started = False
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if not self.game_started:
                        self.game_started = True
                    elif self.game_over:
                        self.reset_game()
                    else:
                        self.bird.flap()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_over:
                    self.reset_game()
                elif not self.game_started:
                    self.game_started = True
                else:
                    self.bird.flap()
        return True
        
    def update(self):
        if not self.game_started or self.game_over:
            return
            
        self.bird.update()
        self.frame_counter += 1
        
        # Spawn new pipes
        if self.frame_counter % PIPE_SPAWN_RATE == 0:
            self.pipes.append(Pipe(SCREEN_WIDTH))
            
        # Update pipes
        for pipe in self.pipes:
            pipe.update()
            
        # Remove pipes that are off screen
        self.pipes = [pipe for pipe in self.pipes if not pipe.is_off_screen()]
        
        # Check collisions and scoring
        bird_rect = self.bird.get_rect()
        
        # Check pipe collisions
        for pipe in self.pipes:
            top_rect, bottom_rect = pipe.get_rects()
            
            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                self.game_over = True
                
            # Check if bird passed the pipe
            if not pipe.passed and pipe.x + pipe.width < self.bird.x:
                pipe.passed = True
                self.score += 1
                
        # Check if bird hits ground or ceiling
        if self.bird.y - self.bird.radius <= 0 or self.bird.y + self.bird.radius >= SCREEN_HEIGHT:
            self.game_over = True
            
    def draw(self):
        # Draw background
        self.screen.fill((135, 206, 235))  # Light blue sky
        
        # Draw ground
        pygame.draw.rect(self.screen, (139, 69, 19), (0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40))
        
        # Draw pipes
        for pipe in self.pipes:
            pipe.draw(self.screen)
            
        # Draw bird
        self.bird.draw(self.screen)
        
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))
        
        # Draw game state messages
        if not self.game_started:
            start_text = self.large_font.render("FLAPPY BIRD", True, RED)
            instruction_text = self.font.render("Press SPACE or CLICK to start", True, BLACK)
            text_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            instr_rect = instruction_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(start_text, text_rect)
            self.screen.blit(instruction_text, instr_rect)
            
        elif self.game_over:
            game_over_text = self.large_font.render("GAME OVER", True, RED)
            final_score_text = self.font.render(f"Final Score: {self.score}", True, BLACK)
            restart_text = self.font.render("Press SPACE or CLICK to restart", True, BLACK)
            
            go_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80))
            score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
            
            self.screen.blit(game_over_text, go_rect)
            self.screen.blit(final_score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
        
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)  # 60 FPS
            
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = FlappyBirdGame()
    game.run()
