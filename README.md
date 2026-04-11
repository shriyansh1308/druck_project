# Drucks 3D Printing Assessment

## Overview
This project implements core geometric computations required in a 3D printing slicer pipeline. 
Given an STL file of a shoe model, the program analyzes its geometry and estimates key parameters used in manufacturing.

## Tasks Implemented

### 1. Volume Computation
- Parsed a binary STL file without using external geometry libraries
- Computed volume using the **signed tetrahedron method**
- Each triangle contributes to volume using vector cross and dot products

### 2. Bounding Box & Layer Count
- Extracted all vertices from the mesh
- Computed axis-aligned bounding box (min/max X, Y, Z)
- Calculated model height
- Determined number of layers using:
  - Layer height = 0.2 mm
  - Layers = floor(height / layer_height)

 ### 3. Print Time Estimation
- Assumed hollow model (walls only, no infill)
- Approximated perimeter using bounding box dimensions
- Estimated total toolpath length:
  - `total_path = perimeter × number_of_layers`
- Print time computed using:
  - Speed = 60 mm/s
 
### 4. OrcaSlicer Code Analysis
- Traced how `layer_height` flows through the OrcaSlicer codebase
- Identified key files:
  - `PrintConfig` → parameter definition
  - `PrintObject` → slicing entry point
  - Layer generation → Z increment using layer height
- Explained how Z positions of layers are computed

## How to Run

```bash
python main.py DrucksShoe.stl
