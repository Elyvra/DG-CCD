# DG-CCD: A Density Gradient-Based Cognitive Contour Detector for Sparse-Structured Objects

This paper proposes a novel density-gradient-based cognitive contour detector (DG-CCD) for sparse-structured objects. By characterizing the spatial density variations of structural units, the proposed method effectively handles complex topological scenarios involving both outer and inner contours of individual objects and multiple coexisting objects. Additionally, a new dataset, named Sparse-Structured Objects in Complex Scenarios (SPOCS), is constructed to facilitate the evaluation of cognitive contour detection in these challenging scenarios.

This repository provides the SPOCS dataset, the corresponding ground-truth contour maps, and the data augmentation code used in this paper. The complete DG-CCD implementation will be made available upon publication.

## SPOCS Dataset

### Dataset Overview

The SPOCS dataset is specifically developed to extend the evaluation of cognitive contour detection beyond the outer contours of individual sparse-structured objects. It consists of 74 original images covering two challenging scenarios:

| Category | Description | Number of Images |
| :--- | :--- | :---: |
| SPOCS-C1 | Complex sparse-structured objects with both outer and inner contours | 43 |
| SPOCS-C2 | Scenes containing multiple coexisting sparse-structured objects | 31 |
| **Total** | | **74** |

### Dataset Construction

The images are primarily collected from the Internet, depicting various real-world scenarios, such as animal flocks, unmanned aerial vehicle (UAV) swarms, and street-level LED signs.

To further enrich the structural diversity of the dataset, suitable images are also selected from existing edge-detection benchmarks and processed via digital dithering. Specifically, spatial downsampling is combined with error diffusion and stochastic threshold quantization to produce vintage newsprint-like dot-matrix renderings, in which spatially separated structural units collectively convey the original object shapes.

### Ground-Truth Annotation

Establishing reliable ground-truth contours for sparse-structured objects is a key challenge in constructing the SPOCS dataset, since the cognitive contours are collectively formed by spatially separated structural units and may traverse gaps without explicit intensity transitions.

The ground-truth contours were manually annotated by the first author using [Label Studio](https://labelstud.io/), an open-source data labeling platform supporting interactive image segmentation with zoom, pan, and multi-region management. The annotation and quality control procedures are described as follows:

- **Coarse-to-fine localization.** The annotator repeatedly zoomed out to perceive the overall Gestalt shape of each sparse-structured object and zoomed in to inspect local structural details. This process facilitated the identification of perceptually coherent contours based on Gestalt grouping principles, including proximity, continuity, similarity, and closure.

- **Polygon annotation.** Both outer contours and interior structures were manually traced by placing vertices along the perceived contour trajectories to form closed polygons. For scenes containing multiple coexisting objects, the cognitive contours of individual objects were annotated separately.

- **Annotation quality control.** For regions with clear and consistent structural trends, polygon vertices were placed directly along the perceived contour trajectories. For locally ambiguous boundaries, such as subtle indentations and narrow gaps along sparse perimeters, the first author provided multiple candidate annotations reflecting alternative perceptual interpretations. All authors subsequently voted to determine the final contour with reference to the original image.

- **Ground-truth generation.** Following iterative multi-scale inspection and vertex refinement, the polygon coordinates were exported in JSON format and subsequently rasterized into binary ground-truth contour maps.

### Dataset Download

The SPOCS dataset, including the original images and corresponding ground-truth contour maps, is available at:

- [Download SPOCS Dataset (Google Drive)](https://drive.google.com/file/d/1eYzXQR8gnut6ZCfR00nkIkUsxd5vUt52/view?usp=sharing)

## Robustness Evaluation

To evaluate the robustness of cognitive contour detection under varying geometric conditions, five types of geometric transformations are applied to each original image in both the SOIS and SPOCS datasets.

- **Rotation:** The rotation angle θ is sampled from [-180°, 180°] with an interval of 20°, excluding 0°.

- **Uniform scaling:** The same scaling factor is applied in the horizontal and vertical directions, i.e., sx = sy. The scaling factor is sampled from [0.5, 2.0] with an interval of 0.1, excluding 1.0.

- **Non-uniform scaling:** The horizontal and vertical scaling factors sx and sy are independently sampled from [0.7, 1.5] with an interval of 0.1, excluding cases where sx = sy.

- **Combined rotation and scaling:** Rotation is first performed with θ sampled from [-45°, 45°] at an interval of 15°, excluding 0°, followed by uniform or non-uniform scaling with sx and sy sampled from [0.8, 1.2] at an interval of 0.1.

- **Shearing:** The horizontal and vertical shearing factors hx and hy are sampled from (0, 0.4] with an interval of 0.05.

The data augmentation code is available in [augmentation.py](./augmentation.py).
