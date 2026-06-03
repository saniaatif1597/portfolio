
---

## README : `gan_mnist_celeba/` (PA3_3)

```markdown
# GAN for MNIST + Latent Space Interpolation and Arithmetic (with Pretrained CelebA)

This project implements a **vanilla GAN** on MNIST from scratch, then explores **latent space interpolation** and **vector arithmetic** using a pretrained CelebA GAN. It demonstrates both generative adversarial training and the geometric properties of learned latent spaces.

## Key Skills Demonstrated

- GAN architecture: Generator (MLP with BatchNorm, LeakyReLU) and Discriminator (MLP with dropout)
- Adversarial training loop with binary cross‑entropy loss
- Saving best models based on generator loss
- Latent space interpolation (`z = α·z₁ + (1‑α)·z₂`) to morph between generated images
- Latent vector arithmetic (addition, subtraction, weighted average, negation) to combine semantic features
- Using a pretrained DCGAN on CelebA for high‑quality face generation

## Tech Stack

| Component           | Libraries / Implementation                     |
|---------------------|------------------------------------------------|
| Deep learning       | PyTorch, torchvision                           |
| GAN architecture    | Custom MLP generator + MLP discriminator (MNIST) |
| Pretrained model    | DCGAN on CelebA (provided)                    |
| Training            | Adam, BCE loss                                 |
| Visualisation       | Matplotlib                                     |

## Part 1: Vanilla GAN on MNIST

- **Generator**: Input noise (100‑dim) → Linear(256) → BN → LeakyReLU → Linear(512) → BN → LeakyReLU → Linear(1024) → BN → LeakyReLU → Linear(784) → Tanh
- **Discriminator**: Input (784) → Linear(1024) → LeakyReLU → Dropout → Linear(512) → LeakyReLU → Dropout → Linear(256) → LeakyReLU → Dropout → Linear(1) → Sigmoid
- **Training**: 30 epochs, batch size 64, learning rate 2e‑4 (Adam)
- **Loss**: Binary cross‑entropy (real vs. fake)

### Results

- Generator loss decreased from ~1.5 to ~0.7 over 30 epochs
- Discriminator loss oscillated between 0.5 and 1.2
- Generated digits after 30 epochs: recognisable but some distortion and mode collapse evident (e.g., repeated digit shapes)
- Best generator saved based on lowest generator loss

## Part 2: Latent Space Interpolation (MNIST)

Using the trained generator, two random latent vectors `z₁` and `z₂` are sampled. Images are generated for linearly interpolated points:
