# PixelCNN from Scratch – Autoregressive Image Generation on MNIST

This project implements **PixelCNN**, an autoregressive generative model that generates images pixel‑by‑pixel. Trained on the MNIST dataset, it learns the conditional distribution of each pixel given previous pixels using **masked convolutions** and **residual blocks**.

## Key Skills Demonstrated

- Autoregressive image generation with PixelCNN
- Masked convolutions (type A and B) for causal pixel dependencies
- Residual blocks with batch normalisation and ReLU
- Pixel‑wise binary cross‑entropy training
- Sequential generation from scratch (no pre‑trained components)
- Visualisation of generated samples after 10, 20, and 30 epochs

## Tech Stack

| Component           | Libraries / Implementation                     |
|---------------------|------------------------------------------------|
| Deep learning       | PyTorch, torchvision                           |
| Model architecture  | Custom `PixelConv`, `ResidualBlock`, `PixelCNN`|
| Training            | Adam, ReduceLROnPlateau, gradient clipping     |
| Data                | MNIST (binarised to 0/1)                       |
| Visualisation       | Matplotlib                                     |

## Architecture Overview

- **Input**: 28×28 binary images (after thresholding at 0.5)
- **First layer**: PixelConv (mask type A, kernel 7) to ensure causal dependency
- **Residual blocks**: 5 blocks, each with two PixelConv (mask type B) layers, batch norm and ReLU, plus a skip connection
- **Output layers**: Two 1×1 convolutions + final 1‑channel output with sigmoid logits
- **Parameter count**: ~360k (well under 600k limit)

## Training Details

- **Loss**: Binary cross‑entropy with logits
- **Optimizer**: Adam (lr=3e‑4, weight decay=1e‑5)
- **Scheduler**: ReduceLROnPlateau (patience=2, factor=0.5)
- **Epochs**: 30 (trained in three phases of 10 epochs)
- **Batch size**: 64
- **Gradient clipping**: max norm 1.0
- **Training time**: ~30 minutes on GPU

## Results

- After 10 epochs: generated digits are barely recognisable, mostly noise
- After 20 epochs: digits start to become distinguishable (e.g., 0, 1, 7)
- After 30 epochs: clearer shapes, but some digits remain blurry or incorrectly formed – typical for PixelCNN on MNIST without advanced conditioning
- Loss curves show steady decrease; validation loss slightly higher than training loss

## How to Run

```bash
cd portfolio/pixelcnn_mnist

# Install dependencies
pip install torch torchvision matplotlib tqdm

# Run training and generation
python 24030009_pa3_1.py