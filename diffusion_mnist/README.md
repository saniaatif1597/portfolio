# Diffusion Models from Scratch – MNIST Generation

This project implements a **Denoising Diffusion Probabilistic Model (DDPM)** for MNIST digit generation. It includes unconditional, class‑conditional, and CLIP‑guided variants – all built from scratch using PyTorch (no high‑level diffusion libraries).

## Key Skills Demonstrated

- Diffusion theory: forward noise schedule (linear), reverse denoising process
- U‑Net architecture with sinusoidal time embeddings and residual blocks
- Training loop for noise prediction (MSE loss)
- Class‑conditional diffusion with learnable class embeddings
- CLIP‑guided sampling using gradient‑based text conditioning
- Sampling visualisations (grids, intermediate steps)

## Tech Stack

| Component           | Libraries                              |
|---------------------|----------------------------------------|
| Deep learning       | PyTorch, torchvision                   |
| U‑Net / diffusion   | Custom implementation (no external DDPM)|
| CLIP guidance       | OpenAI CLIP                            |
| Visualization       | Matplotlib, torchvision `make_grid`    |

## Project Structure

Three tasks:

1. **Unconditional DDPM**  
   - Linear beta schedule (T=1000)  
   - Forward diffusion: `x_t = sqrt(α̅_t) x_0 + sqrt(1-α̅_t) ε`  
   - U‑Net predicts noise → reverse process generates digits

2. **Class‑Conditional Diffusion**  
   - Add `nn.Embedding` for digit labels (0‑9)  
   - Combine time + class embeddings via MLP  
   - Sample specific digits by passing label

3. **CLIP‑Guided Diffusion**  
   - Load pretrained CLIP (ViT‑B/32)  
   - At each reverse step, predict `x0`, compute CLIP similarity loss with text prompt, backpropagate into `x_t`  
   - Generates digits from text prompts like “three” or “dog”

## Results

- Unconditional model produces realistic digits after 50 epochs (loss ~0.02–0.03)
- Class‑conditional sampling: clean digits for any label 0‑9
- CLIP guidance: generated digits roughly match prompt, but guidance scale sensitive; unrelated prompts yield noise

## How to Run

```bash
cd portfolio/diffusion_mnist

# Install dependencies
pip install torch torchvision matplotlib tqdm clip

# Run the full script (training + sampling)
python part1_diffusion.py