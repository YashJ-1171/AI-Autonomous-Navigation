import os
import cv2
import numpy as np
from perception import PerceptionModule
from planner import AStarPlanner
from simulation import Simulation

def create_dummy_map(filepath):
    """Creates a basic map with obstacles if one doesn't exist."""
    print("Generating default map...")
    img = np.ones((600, 800), dtype=np.uint8) * 255
    # Draw some black obstacles
    cv2.rectangle(img, (200, 100), (300, 400), 0, -1)
    cv2.rectangle(img, (500, 200), (600, 500), 0, -1)
    cv2.circle(img, (400, 300), 50, 0, -1)
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    cv2.imwrite(filepath, img)
    print(f"Map saved to {filepath}")

if __name__ == "__main__":
    MAP_PATH = "assets/map_1.png"
    GRID_SIZE = 20

    # 1. Prepare Environment
    if not os.path.exists(MAP_PATH):
        create_dummy_map(MAP_PATH)

    # 2. Perception (Process Image -> Occupancy Grid)
    print("Initializing Perception Module...")
    perception = PerceptionModule(MAP_PATH, GRID_SIZE)
    grid, (width, height) = perception.generate_occupancy_grid()

    # 3. Path Planning
    print("Initializing Path Planner...")
    planner = AStarPlanner(grid)
    
    # Define start and goal in grid coordinates (row, col)
    start_node = (5, 5)        # Top-leftish
    goal_node = (25, 35)       # Bottom-rightish
    
    print(f"Planning route from {start_node} to {goal_node}...")
    path = planner.find_path(start_node, goal_node)

    if not path:
        print("ERROR: No path found! Obstacles might be blocking the goal.")
    else:
        print(f"Path found! Length: {len(path)} steps.")
        # 4. Run Simulation
        print("Launching Simulation...")
        sim = Simulation(width, height, GRID_SIZE, grid, path)
        sim.run()