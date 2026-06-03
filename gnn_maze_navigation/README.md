# GNN vs Dijkstra – Learning to Navigate Mazes with Graph Neural Networks

This project trains a **Graph Neural Network (GraphSAGE)** to imitate the optimal shortest‑path policy in grid mazes. The agent sees only a local 2‑hop ego‑graph and learns which neighbor to move toward the treasure. Performance is compared against the ground‑truth Dijkstra path.

## Key Skills Demonstrated

- Graph representation of grid mazes (NetworkX)
- Supervised imitation learning from optimal paths
- GraphSAGE convolutional layers (PyTorch Geometric)
- Ego‑graph extraction and feature normalization
- Greedy roll‑out with loop avoidance fallback
- Path visualization comparing optimal vs. learned policy

## Tech Stack

| Component       | Libraries                                                                 |
|----------------|---------------------------------------------------------------------------|
| Graph handling  | NetworkX, PyTorch Geometric (`from_networkx`)                             |
| GNN model       | PyTorch, `SAGEConv`                                                       |
| Pathfinding     | Custom Dijkstra (heapq)                                                   |
| Visualization   | Matplotlib, NetworkX drawing                                              |

## Pipeline Overview

1. **Maze generation** – 5×5, 8×8, 10×10 grids with random edge removal (kept solvable).
2. **Optimal paths** – Dijkstra from start (top‑left) to treasure (bottom‑right).
3. **Training dataset** – For each step on optimal path, extract radius‑2 ego‑graph around current node. Node features = normalized (row, col). Label = index of next node inside ego‑graph.
4. **Model** – Two‑layer GraphSAGE with ReLU, output log‑softmax over ego‑graph nodes. Trained with NLL loss.
5. **Roll‑out** – Starting from start, repeatedly extract ego‑graph, feed to GNN, move to highest‑probability unvisited neighbor (fallback to Dijkstra’s second step if loop detected).
6. **Evaluation** – Compare path length and route against optimal on all three mazes.

## Results

- Training loss decreased from ~1.8 to <0.5 after 100 epochs.
- On the 5×5 maze, the GNN path exactly matches the optimal path.
- On larger mazes, the GNN finds a valid path but may take 1‑2 extra steps due to local view limitations.
- Visualizations overlay optimal (red solid) vs. GNN (blue dashed) paths.

## How to Run

```bash
# Navigate to project folder
cd portfolio/gnn_maze_navigation

# Install dependencies
pip install networkx torch torch-geometric matplotlib numpy

# Run the script (it will generate mazes, train, and evaluate)
python 24030009_PA6_part1.py