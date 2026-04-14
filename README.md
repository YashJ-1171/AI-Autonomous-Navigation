# 🚗 AI-Based Autonomous Navigation System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green.svg)
![Pygame](https://img.shields.io/badge/Pygame-Simulation-yellow.svg)

## 📌 Project Overview
This project is a fully functional 2D autonomous navigation system simulated in Python. It mimics the architecture used in self-driving cars and warehouse robotics by combining Computer Vision (Perception), A* Algorithm (Path Planning), and Kinematic Simulation (Control).

## 🏢 Industry Relevance
Autonomous Guided Vehicles (AGVs) and autonomous systems rely on robust perception and planning pipelines to navigate safely. This project implements the core logic of these systems:
1. **Perception:** Extracting obstacle data from environmental sensors (simulated via OpenCV).
2. **Occupancy Grids:** Translating physical space into computable matrices.
3. **Path Planning:** Finding optimal, collision-free trajectories.

## ⚙️ Tech Stack
* **Python** (Core Logic)
* **OpenCV** (Environmental Processing / Perception)
* **NumPy** (Occupancy Grid & Matrix Math)
* **Pygame** (Physics & System Simulation)

## 📂 Architecture & Data Flow
`Map Image -> OpenCV Processing -> Binary Occupancy Grid -> A* Path Planner -> Pygame Simulation Engine`

## 🚀 How to Run Locally
1. Clone this repository:
   ```bash
   git clone [https://github.com/YourUsername/AI-Autonomous-Navigation-System.git](https://github.com/YourUsername/AI-Autonomous-Navigation-System.git)

## Result and Output

Below is the GIF of the Simulation generated

![Simulation Demo](Outputs/Animation.gif)