import cv2
import numpy as np

class PerceptionModule:
    def __init__(self, map_path, grid_size=20):
        self.map_path = map_path
        self.grid_size = grid_size # Size of grid cells for planning
        
    def generate_occupancy_grid(self):
        # 1. Read the image map
        img = cv2.imread(self.map_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            raise FileNotFoundError(f"Could not load map image from {self.map_path}")

        # 2. Thresholding: Make dark pixels obstacles (1), light pixels free space (0)
        _, thresh = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY_INV)
        
        # 3. Downsample to grid
        height, width = thresh.shape
        grid_h, grid_w = height // self.grid_size, width // self.grid_size
        occupancy_grid = np.zeros((grid_h, grid_w), dtype=int)

        for y in range(grid_h):
            for x in range(grid_w):
                # Extract chunk of image for this grid cell
                chunk = thresh[y*self.grid_size:(y+1)*self.grid_size, 
                               x*self.grid_size:(x+1)*self.grid_size]
                # If there's enough obstacle pixels in this cell, mark as obstacle
                if np.sum(chunk) > (self.grid_size * self.grid_size * 255 * 0.1): 
                    occupancy_grid[y][x] = 1

        return occupancy_grid, (width, height)