import pygame
import math
import sys

class Simulation:
    def __init__(self, width, height, grid_size, grid, path):
        pygame.init()
        self.width = width
        self.height = height
        self.grid_size = grid_size
        self.grid = grid
        self.path = path
        
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("AI Autonomous Navigation System")
        self.clock = pygame.time.Clock()

        # Colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.RED = (255, 0, 0)
        self.BLUE = (0, 0, 255)
        self.GREEN = (0, 255, 0)

        # Robot properties
        if not path:
            print("No path provided to simulation!")
            sys.exit()
            
        # Convert path grid coords to screen pixels
        self.pixel_path = [(c * grid_size + grid_size//2, r * grid_size + grid_size//2) for r, c in path]
        self.robot_pos = list(self.pixel_path[0])
        self.target_idx = 1
        self.speed = 4.0

    def draw_environment(self):
        self.screen.fill(self.WHITE)
        # Draw obstacles
        for r in range(len(self.grid)):
            for c in range(len(self.grid[0])):
                if self.grid[r][c] == 1:
                    pygame.draw.rect(self.screen, self.BLACK, 
                                     (c * self.grid_size, r * self.grid_size, self.grid_size, self.grid_size))

        # Draw path
        if len(self.pixel_path) > 1:
            pygame.draw.lines(self.screen, self.BLUE, False, self.pixel_path, 3)

        # Draw Start and Goal
        pygame.draw.circle(self.screen, self.GREEN, self.pixel_path[0], 8)
        pygame.draw.circle(self.screen, self.RED, self.pixel_path[-1], 8)

    def update_robot(self):
        if self.target_idx < len(self.pixel_path):
            tx, ty = self.pixel_path[self.target_idx]
            rx, ry = self.robot_pos
            
            # Calculate distance and direction
            dx, dy = tx - rx, ty - ry
            dist = math.hypot(dx, dy)
            
            if dist < self.speed:
                self.robot_pos = [tx, ty]
                self.target_idx += 1
            else:
                self.robot_pos[0] += (dx / dist) * self.speed
                self.robot_pos[1] += (dy / dist) * self.speed

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.draw_environment()
            self.update_robot()
            
            # Draw robot
            pygame.draw.circle(self.screen, self.RED, (int(self.robot_pos[0]), int(self.robot_pos[1])), 6)
            
            pygame.display.flip()
            self.clock.tick(60)
            
        pygame.quit()