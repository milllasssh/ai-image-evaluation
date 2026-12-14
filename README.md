# AI Image Evaluation — Architecture & Interiors

**Author:** Milena Malysheva  
**Project type:** Independent AI evaluation portfolio project  
**Date:** December 2026

## Project Overview

This project focuses on structured evaluation of AI-generated architectural and interior images using predefined quality criteria.

The objective is to assess prompt adherence, visual quality, technical consistency and generative artifacts.

[View Project Report (PDF)](06_Portfolio/Project_Report.pdf)

[View Annotation Guidelines (PDF)](03_Guidelines/Annotation_Guidelines.pdf)

## Dataset

- 10 AI-generated images
- 5 source prompts
- 2 generative AI models
- Image resolution: 1184 × 896 pixels
- 10 individual image evaluations
- 5 pairwise preference evaluations
- 70 individual quality ratings

## Models

- FLUX 1 Dev
- Krea 2 Medium

Generation platform: Krea AI.

## Image Categories

- Living Room
- Kitchen
- Bedroom
- Bathroom
- Architectural Exterior

## Evaluation Criteria

Each image was evaluated using seven criteria:

1. Prompt Adherence
2. Geometry Accuracy
3. Spatial Consistency
4. Lighting Realism
5. Material Realism
6. Visual Integrity
7. Composition Quality

Each criterion was rated on a scale from 1 to 5.

## Annotation Methods

- Bounding Box Annotation
- Visual Artifact Detection
- Defect Severity Classification
- Prompt Mismatch Classification
- Quality Rating
- Pairwise Preference Ranking
- Written Evaluation Feedback

## Tools

- Label Studio
- Python
- CSV
- JSON
- Krea AI

## Results

| Metric | FLUX 1 Dev | Krea 2 Medium |
|---|---:|---:|
| Prompt Adherence | 3.60 | 4.40 |
| Geometry Accuracy | 4.80 | 5.00 |
| Spatial Consistency | 4.80 | 5.00 |
| Lighting Realism | 4.80 | 5.00 |
| Material Realism | 5.00 | 5.00 |
| Visual Integrity | 4.20 | 5.00 |
| Composition Quality | 4.80 | 4.00 |
| **Average Score** | **4.57** | **4.77** |

Pairwise overall preference:

- FLUX 1 Dev: 1 out of 5 pairs
- Krea 2 Medium: 4 out of 5 pairs

## Project Structure

| Directory | Description |
|---|---|
| [01_Source_Images](01_Source_Images/) | Original generated images |
| [02_Dataset](02_Dataset/) | Image metadata and task data |
| [03_Guidelines](03_Guidelines/) | Annotation guidelines |
| [04_Label_Studio](04_Label_Studio/) | Labeling interface configurations |
| [05_Exports](05_Exports/) | JSON and CSV annotation exports |
| [06_Portfolio](06_Portfolio/) | Project report |

## Limitations

This project uses a small dataset evaluated by one annotator.

The results demonstrate an evaluation methodology and should not be interpreted as a general model performance benchmark.

AI assistance was used for language editing, methodology refinement and feedback review. Final evaluation decisions were made by the author.

## Author Background

Interior designer and architectural 3D visualization specialist with professional experience in CGI, material evaluation, lighting, composition and architectural design.

This project applies domain-specific expertise to generative AI evaluation and multimodal data annotation.

## Reproducibility

Environment used:

- Windows 11
- Python 3.10.6
- Label Studio

To regenerate the individual evaluation tasks, run the following command from the project root:

```bash
python prepare_dataset.py
```

The script reads image metadata, checks for duplicate image IDs, verifies source file existence and generates tasks.json.

Expected output:

- Data validation: PASSED
- Total tasks created: 10

No additional Python packages are required for dataset preparation.

To reopen the annotation tasks, configure Label Studio local file serving with the project root as the document root.

The pairwise tasks and annotation interface configurations are provided separately.
