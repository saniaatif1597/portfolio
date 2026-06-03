# Structure‑from‑Motion (SfM) – 3D Reconstruction from Images

This project implements a complete **incremental Structure‑from‑Motion** pipeline in Python. It takes a sequence of 2D images of a static scene and outputs a 3D point cloud, camera poses, and interactive visualizations.

No external SfM libraries (like COLMAP) are used — everything is built with OpenCV, NumPy, and SciPy.

## Features

- ORB feature extraction and matching with Lowe’s ratio test
- Two‑view reconstruction (essential matrix, pose recovery, triangulation)
- Incremental camera registration (PnP + RANSAC)
- Triangulation of new points from consecutive image pairs
- Bundle adjustment (Levenberg‑Marquardt) to refine camera poses and 3D points
- Depth‑filtering and outlier removal
- 3D point cloud export (PLY) and camera trajectory JSON
- Interactive 3D viewer using Plotly

## Tech Stack

| Component       | Libraries                                                                 |
|----------------|---------------------------------------------------------------------------|
| Core vision     | OpenCV (ORB, essential matrix, PnP, triangulation)                        |
| Optimization    | SciPy (`least_squares`)                                                   |
| 3D / point cloud| Open3D, NumPy                                                             |
| Visualization   | Matplotlib, Plotly                                                        |

## Pipeline Steps

1. **Load images** from a folder (supports JPG/PNG, sorted naturally).
2. **Feature matching** between consecutive images – visualize matches.
3. **Two‑view reconstruction** on the first image pair – compute initial 3D points.
4. **Multi‑view expansion** – for each new image:
   - Extract ORB features.
   - Find 2D‑3D correspondences with existing 3D points.
   - Estimate camera pose via `solvePnPRANSAC`.
   - Triangulate new 3D points from the latest image pair.
5. **Bundle adjustment** – run periodically to minimise reprojection error.
6. **Visualisation & export** – point cloud (PLY) + camera poses (JSON).

## Results

- **Point cloud**: `week3_proper_ba_reconstruction_pointcloud.ply`
- **Camera poses**: `week3_proper_ba_reconstruction_poses.json`
- **Interactive Plotly 3D plot** showing camera trajectory and dense point cloud

Typical output for a small image sequence (10–15 images):
- 100–500 3D points after two‑view reconstruction
- 500–2000 points after multi‑view expansion
- Bundle adjustment reduces reprojection error by 30–50%

## How to Run

```bash
# Clone the repo and navigate to this folder
cd portfolio/pointcloud_sfm

# Install dependencies
pip install opencv-python open3d numpy matplotlib scipy plotly

# Run the pipeline (change folder name to your image directory)
python pointcloud_cameraposes_generation.py