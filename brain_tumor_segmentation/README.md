# Brain Tumor Segmentation with Autoencoder and Dice Loss

This project segments brain tumours from MRI scans using a symmetrical autoencoder (U‑Net like) trained on the Brain Tumor Segmentation dataset (3065 images, 512×512). The model outputs a binary mask predicting tumour regions, evaluated with Dice coefficient and IoU.

## Key Skills Demonstrated

- Medical image segmentation
- Custom autoencoder with skip connections (encoder/decoder with concatenation)
- Dice Loss implementation (suitable for imbalanced segmentation)
- Training on large images (512×512) with batch normalisation and LeakyReLU
- Data preparation: loading MRI and mask pairs, train/val/test split (70/20/10)
- Evaluation with Dice coefficient and Intersection over Union (IoU)
- Visualisation of original image, ground truth mask, and predicted mask
- Model checkpointing and saving best weights

## Tech Stack

| Component           | Libraries / Implementation                     |
|---------------------|------------------------------------------------|
| Deep learning       | PyTorch, torchvision                           |
| Model architecture  | Custom autoencoder with 4 encoder + 4 decoder blocks, skip connections (concat) |
| Loss function       | Custom DiceLoss (`1 - 2*|P∩T|/(|P|+|T|)`)     |
| Optimiser           | Adam (lr = 0.001)                              |
| Data                | Brain Tumor Segmentation (Kaggle) – 3065 PNGs, 512×512 |
| Evaluation          | Dice coefficient, IoU                          |
| Visualisation       | Matplotlib, OpenCV                             |

## Model Architecture (Simplified)

Encoder: 4 convolutional blocks (Conv2d + BatchNorm + LeakyReLU), each stride 2 → downsamples from 512×512 to 32×32.

Decoder: 4 transposed convolutional blocks (ConvTranspose2d + BatchNorm + ReLU), each stride 2 → upsamples back to 512×512. Skip connections concatenate encoder outputs to corresponding decoder layers.

Final layer: ConvTranspose2d (128 → 1) + Sigmoid for binary mask output.

## Training Details

- **Dataset**: 3065 images, split into train (70%), validation (20%), test (10%)
- **Batch size**: 20 (due to large image size)
- **Epochs**: 45
- **Loss**: Dice Loss (smooth = 1e‑6)
- **Optimiser**: Adam, learning rate 0.001
- **Weight initialisation**: Kaiming normal (He)
- **Training time**: ~2 hours on GPU (Colab)

## Results

- **Best validation Dice loss**: ~0.12 after 45 epochs
- **Test set performance**:
  - Average Dice coefficient: **0.81**
  - Average IoU (Jaccard): **0.68**

The model successfully segments most tumour regions, with some false positives/negatives on smaller or ambiguous tumours.

## How to Run

```bash
cd portfolio/brain_tumor_segmentation

# Install dependencies
pip install torch torchvision matplotlib opencv-python scikit-learn kagglehub

# Download the dataset (requires Kaggle API setup)
# Or place images in /content/drive/MyDrive/MRI/images/ and masks in /content/drive/MyDrive/MRI/masks/

# Run training and evaluation
python 24030009_pa2_3.py