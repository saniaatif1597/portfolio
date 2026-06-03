
---

## README for `diffusion_stable/` (Part 2)

```markdown
# Stable Diffusion – Guidance, Inpainting & Style Transfer

This project explores **Stable Diffusion** for controllable image generation. It covers classifier‑free guidance (CFG), inpainting, and style transfer using ControlNet + IP‑Adapter – all with pretrained Hugging Face models.

## Key Skills Demonstrated

- Text‑to‑image generation with `diffusers` pipeline
- Classifier‑free guidance: varying `guidance_scale` to control prompt adherence
- Inpainting with `StableDiffusionInpaintPipeline` and custom masks
- Style transfer: combine ControlNet (canny edges) + IP‑Adapter (style image)
- Loading and using pretrained models: `runwayml/stable-diffusion-v1-5`, `stabilityai/stable-diffusion-2-inpainting`, `lllyasviel/sd-controlnet-canny`, `Yntec/AbsoluteReality`, `h94/IP-Adapter`
- Edge detection with Canny

## Tech Stack

| Component           | Libraries / Models                         |
|---------------------|--------------------------------------------|
| Diffusion pipelines | Hugging Face `diffusers`                   |
| Backend             | PyTorch, `accelerate`, `xformers`          |
| Edge detection      | `controlnet_aux` (Canny)                   |
| Style transfer      | IP‑Adapter (`h94/IP-Adapter`)              |
| Visualization       | Matplotlib, PIL                            |

## Tasks

### 1. Classifier‑Free Guidance (CFG)
- Load Stable Diffusion v1.5
- Generate `"a futuristic cityscape at night"` with CFG scales: `1.0, 5.0, 7.5, 12.0`
- Higher scale = stricter prompt following (but less diversity)

### 2. Inpainting
- Load Stable Diffusion 2 inpainting pipeline
- Provide custom image + binary mask (white = area to fill)
- Prompt: `"a flower pot"` → fills masked region with a flower pot
- Experiment with different prompts and guidance scales

### 3. Style Transfer (ControlNet + IP‑Adapter)
- Load ControlNet (canny) + base model (AbsoluteReality)
- Load IP‑Adapter for style conditioning
- For each set:  
  - Base image → extract Canny edge map  
  - Style image (e.g., watercolor, impressionist)  
  - Prompt describing content  
  - Generate styled image preserving structure
- Two sets shown: mountain landscape with watercolor, portrait with impressionist style

## Results

- CFG: scale 7.5 gives best trade‑off (coherent + aligned)
- Inpainting: plausible fill that blends with surroundings
- Style transfer: successfully transfers artistic style while maintaining original edges

## How to Run

```bash
cd portfolio/diffusion_stable

# Install dependencies
pip install diffusers transformers accelerate safetensors xformers controlnet_aux

# Run the script (requires GPU and Hugging Face login for some models)
python part2_diffusion.py