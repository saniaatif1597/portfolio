
---

## README : `beta_vae_celeba/` (PA3_2)

```markdown
# β‑VAE on CelebA – Disentangled Representation Learning

This project implements a **β‑Variational Autoencoder (β‑VAE)** trained on the CelebA dataset (50,000 face images). The model learns a structured latent space where individual dimensions correspond to interpretable facial attributes. We experiment with different β values, latent dimensions, and variational ranges to analyse disentanglement and reconstruction quality.

## Key Skills Demonstrated

- Variational autoencoder (VAE) with reparameterisation trick
- β‑hyperparameter to balance reconstruction vs. KL divergence
- Training on a large‑scale face dataset (CelebA)
- Data preprocessing: resizing, normalisation, train/validation/test split
- Latent space traversal (varying one dimension while keeping others fixed)
- Quantitative comparison of loss components across different β values
- Handling corrupted images in the dataset

## Tech Stack

| Component           | Libraries / Implementation                     |
|---------------------|------------------------------------------------|
| Deep learning       | PyTorch, torchvision                           |
| Model architecture  | Custom encoder (Conv layers) + decoder (ConvTranspose) |
| Training            | Adam, custom training loop with β‑weighted loss |
| Data                | CelebA (subset of 50,000 images, resized to 128×128) |
| Visualisation       | Matplotlib, NumPy                              |

## Architecture Overview

- **Encoder**: 4 convolutional layers (32 → 64 → 128 → 256 channels), each with stride 2, BatchNorm, ReLU. Outputs two vectors: mean (μ) and log‑variance (log σ²) of the latent distribution.
- **Latent space**: dimension configurable (experiments with 10, 25, 60, 120)
- **Decoder**: Symmetric transposed convolutions (256 → 128 → 64 → 32 → 3), with BatchNorm, ReLU, and final Sigmoid.
- **Reparameterisation**: `z = μ + σ * ε` where ε ∼ N(0, variational_range)
- **Loss**: `L = reconstruction_loss + β * KL_divergence`

## Experiments Performed

| Experiment               | Parameters varied                              |
|--------------------------|------------------------------------------------|
| Latent dimension         | 10, 60, 120                                    |
| Number of samples (reparameterisation) | 1, 3, 5                      |
| Variational range        | 1.0, 3.0, 5.0                                  |
| β values                 | 1, 5, 10, 50                                   |

All experiments ran for 3 epochs (due to time constraints) on a subset of 10,000 training images, 2,000 validation, 2,000 test.

## Results

- **Latent dimension**: Larger latent dim (120) gave lower total loss but higher KL divergence; small dim (10) led to blurry reconstructions.
- **Number of samples**: Increasing samples increased training time but didn't significantly improve reconstruction; 1 sample was sufficient.
- **Variational range**: Larger range (5.0) increased KL divergence and reduced reconstruction quality.
- **β value**: Higher β (e.g., 50) increased KL loss dramatically and degraded reconstruction; β=1 gave best reconstruction but least disentanglement. β=5 offered a reasonable trade‑off.

*Loss curves for different β values are included in the script output.*

## Latent Space Disentanglement Visualisation

The script includes a function `visualize_disentangled_latent_factors` that:
- Takes a base latent vector (all zeros)
- Varies one latent dimension over a range (e.g., -3 to 3)
- Generates images for each value
- Shows how changing a single dimension affects the output

Due to computational constraints, the visualisation was limited, but the code is fully implemented and ready for further exploration.

## How to Run

```bash
cd portfolio/beta_vae_celeba

# Install dependencies
pip install torch torchvision matplotlib pandas tqdm pillow

# Download CelebA dataset and place it in /content/drive/My Drive/celeba/
# The script expects aligned and cropped images (img_align_celeba.zip)

python 24030009_pa3_2.py