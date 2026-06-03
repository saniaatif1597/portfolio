
---

## README for `traffic_stgcn/`

```markdown
# Spatio‑Temporal GCN for Traffic Prediction

This project implements a **Spatio‑Temporal Graph Convolutional Network (ST‑GCN)** to predict short‑term traffic volume at 100 sensor nodes arranged on a 10×10 grid. The model learns both **temporal patterns** (via 1D convolutions) and **spatial dependencies** (via graph convolutions on a normalized adjacency matrix).

## Key Skills Demonstrated

- Spatio‑temporal forecasting on graph‑structured data
- Graph convolution using normalized Laplacian / adjacency
- Temporal feature extraction with Conv1D + BatchNorm
- Sliding‑window data preparation for time‑series prediction
- Z‑score normalization and inverse rescaling for interpretable plots
- Cyclic learning rate scheduling
- Evaluation with Mean Squared Error (MSE)
- Node‑level visualization of true vs. predicted traffic

## Tech Stack

| Component         | Libraries                              |
|-------------------|----------------------------------------|
| Graph construction| NetworkX, NumPy                        |
| Model             | PyTorch (nn.Conv1d, custom GCNLayer)   |
| Training          | Adam, CyclicLR                         |
| Visualization     | Matplotlib                             |

## Architecture

The ST‑GCN processes a sliding window of the last 24 time steps (history) to predict the next time step for all 100 nodes simultaneously.

**Forward flow:**
1. Input: `[batch, time_steps=24, nodes=100]`
2. **Temporal block** – Conv1d (kernel=3, padding=1) → BatchNorm → ReLU (operates on node dimension)
3. **Spatial block** – Two GCN layers:
   - First GCN: `time_steps → hidden_dim` (with ReLU)
   - Second GCN: `hidden_dim → 1` (output per node)
4. Output: `[batch, nodes]` – predicted traffic for the next time step

GCNLayer implements: `A_norm @ X @ W^T` (i.e., linear layer after graph diffusion).

## Dataset

- **Grid graph**: 10×10 = 100 nodes, edges between orthogonal neighbors.
- **Normalized adjacency** `A_norm` = `D_hat^{-1/2} * (A + I) * D_hat^{-1/2}`
- **Traffic signals**: 500 time steps of sinusoidal patterns with Gaussian noise (σ=0.05), then z‑scored per sensor using first 424 steps (train+val).
- **Sliding windows**: 24 input steps → 1 target step → 476 samples.
- **Split**: First 400 for training, remaining 76 for testing.

## Results

- Training MSE decreased from ~0.35 at epoch 30 to ~0.23 at epoch 480.
- Test MSE: ~2.35 (higher due to noise and limited generalization – expected for simulated data).
- Node 50 prediction plot shows the model captures the overall trend but smooths out high‑frequency fluctuations.

## How to Run

```bash
cd portfolio/traffic_stgcn

# Install dependencies
pip install torch numpy networkx matplotlib

# Run the script
python 24030009_PA6_part3.py