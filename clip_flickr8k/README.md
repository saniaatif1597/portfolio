# CLIP from Scratch – Multimodal Vision‑Language Model

This project implements **CLIP (Contrastive Language–Image Pre‑training)** from scratch using PyTorch. The model learns a shared embedding space for images and text, enabling zero‑shot classification and image‑text retrieval. It was trained on the Flickr8k dataset.

## Key Skills Demonstrated

- Multimodal learning (vision + language)
- Dual encoders: ResNet50 (image) + DistilBERT (text)
- Learnable projection heads to align embeddings
- Contrastive loss (InfoNCE) with temperature scaling
- Zero‑shot classification without task‑specific fine‑tuning
- Data loading, tokenization, and augmentation for paired data
- Training with different learning rates per module + cosine annealing

## Tech Stack

| Component       | Libraries / Models                                               |
|----------------|------------------------------------------------------------------|
| Image encoder   | ResNet50 (timm, pretrained, without classifier head)            |
| Text encoder    | DistilBERT (Hugging Face, frozen except projection)             |
| Projection heads| Custom MLP with BatchNorm + GELU + residual skip                |
| Training        | PyTorch, AdamW, cosine annealing scheduler                      |
| Data            | Flickr8k dataset (images + captions), DistilBERT tokenizer      |
| Augmentations   | RandomHorizontalFlip, RandomRotation, ColorJitter, Normalization|

## Architecture Overview

Image → ResNet50 → [2048] → Projection Head → [768]

Text → DistilBERT → [CLS] → Projection Head → [768]

**Contrastive Loss:**
- Compute similarity matrix `image_embeds @ text_embeds.T`
- Maximize diagonal (matching pairs), minimize off‑diagonal
- Symmetric cross‑entropy loss + label smoothing

## Training Details

- **Dataset**: Flickr8k – 8,000 images, 5 captions each. Deduplicated to one caption per image for training.
- **Batch size**: 32
- **Epochs**: 15
- **Learning rates**:
  - Image encoder: 1e‑4
  - Text encoder: 1e‑4
  - Projection heads: 1e‑3 (with weight decay 1e‑3)
- **Scheduler**: CosineAnnealingLR
- **Temperature**: Learnable `logit_scale` clamped to max ~4.6
- **Training time**: ~30 minutes on GPU (Colab)

## Results

- Achieved **>85% zero‑shot accuracy** on a held‑out test set of unseen images with 10 class labels.
- The model can classify images into categories it never saw during training (zero‑shot) by comparing image embeddings with text embeddings of class descriptions.
- Sample confusion matrix and per‑class accuracy available in the script output.

## How to Run

```bash
cd portfolio/clip_flickr8k

# Install dependencies
pip install torch torchvision timm transformers pandas pillow tqdm matplotlib

# Download Flickr8k dataset (requires Kaggle API)
# Or manually place Images/ and captions.txt in flickr8k/ folder

# Run training
python 24030009_pa4_1.py