# Autoencoders from Scratch – Linear & Convolutional for CIFAR‑10 and MNIST

This project implements and compares **linear** and **convolutional** autoencoders on CIFAR‑10 (colour, 32×32) and MNIST (grayscale, 28×28). Tasks include image reconstruction, denoising, classification on compressed representations, and latent space interpolation.

## Key Skills Demonstrated

- Linear autoencoder (fully connected) and convolutional autoencoder (Conv2d + ConvTranspose2d)
- Training on two different datasets (CIFAR‑10, MNIST)
- Reconstruction and denoising (additive Gaussian noise)
- Using pretrained autoencoders to create reconstructed/denoised datasets
- Training a separate CNN classifier on original vs. reconstructed/denoised data
- Comparing accuracy, precision, recall, F1‑score, and confusion matrices
- Latent space interpolation (same‑class and different‑class) to visualise smooth transitions
- Saving and loading model checkpoints

## Tech Stack

| Component           | Libraries / Implementation                     |
|---------------------|------------------------------------------------|
| Deep learning       | PyTorch, torchvision                           |
| Autoencoders        | Custom LinearAutoencoder, ConvolutionalAutoencoder |
| Classifier CNN      | Custom CNN with Conv2d + MaxPool + Linear      |
| Loss functions      | MSELoss (autoencoder), CrossEntropy (classifier) |
| Optimiser           | Adam                                           |
| Evaluation metrics  | sklearn (precision, recall, F1, confusion matrix) |
| Visualisation       | Matplotlib, Seaborn                            |

## Project Structure

The project is organised into **seven tasks**:

| Task | Description |
|------|-------------|
| 1    | **Linear Autoencoder – Reconstruction (CIFAR‑10)** – flatten 32×32×3 to 3072 → compress to 128 → reconstruct. |
| 2    | **Convolutional Autoencoder – Reconstruction (CIFAR‑10)** – encoder: Conv2d + MaxPool, decoder: ConvTranspose2d. |
| 3    | **Linear Autoencoder – Denoising (MNIST)** – train to remove Gaussian noise from digits. |
| 4    | **Convolutional Autoencoder – Denoising (MNIST)** – same denoising but with CNN layers. |
| 5    | **Classification on CIFAR‑10 reconstructions** – train CNN on original CIFAR‑10, then evaluate on LAE‑recon and CAE‑recon. |
| 6    | **Classification on MNIST denoised outputs** – same pipeline for denoised digits. |
| 7    | **Latent space interpolation (MNIST)** – train a CAE on MNIST, then interpolate between two latent vectors (same class and different classes) and decode. |

## Training Details

- **Batch size**: 128 (except segmentation where 20)
- **Epochs**: 20 per autoencoder, 20 per classifier
- **Learning rate**: 0.001 (Adam)
- **Noise level for denoising**: Gaussian with σ = 0.1 (clamped to [0,1])
- **Latent dimension**: 128 for linear autoencoders; convolutional autoencoders compress spatially to 4×4×128 = 2048D.
- **Training time**: ~5–10 minutes per model on GPU

## Results (selected)

### Reconstruction (CIFAR‑10)
- **LAE** final test loss: ~0.015 (MSE)
- **CAE** final test loss: ~0.007 (MSE) – noticeably sharper reconstructions.

### Denoising (MNIST)
- **LAE** reduces noise but outputs slightly blurry digits.
- **CAE** preserves edges better; test loss ~0.01 vs LAE ~0.015.

### Classification after reconstruction (CIFAR‑10)
| Dataset       | Accuracy |
|---------------|----------|
| Original      | 73.5%    |
| LAE‑recon     | 62.1%    |
| CAE‑recon     | 66.8%    |

CAE‑recon retains more class‑discriminative information.

### Classification after denoising (MNIST)
| Dataset          | Accuracy |
|------------------|----------|
| Original         | 98.2%    |
| LAE‑denoised     | 94.5%    |
| CAE‑denoised     | 95.1%    |

Both autoencoders recover most information, with CAE slightly better.

### Latent space interpolation
- Same‑class interpolation (e.g., digit 3 → 3) produces smooth morphing.
- Different‑class interpolation (e.g., 0 → 1) transitions through intermediate shapes, showing a structured latent space.

## How to Run

```bash
cd portfolio/autoencoders_cifar_mnist

# Install dependencies
pip install torch torchvision matplotlib seaborn scikit-learn

# Run the script (will download CIFAR‑10 and MNIST automatically)
python 24030009_pa2_2.py