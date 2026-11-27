# DG-CCD: A Density Gradient-Based Cognitive Contour Detector for Sparse-Structured Objects

This paper proposes a novel density-gradient-based method for detecting cognitive contours of sparse-structured objects, which can effectively handle complex topological scenarios involving both outer and inner contours and multiple coexisting objects. Additionally, a new image dataset, named SPOCS, is constructed for evaluating cognitive contour detection performance in these challenging scenarios. Here are the SPOCS dataset and the augmentation code used in this paper. The complete DG-CCD implementation will be made available upon publication.

### Dataset

The SPOCS dataset consists of real-world images collected from online sources and processed images derived from MSRA10K, covering both complex sparse-structured objects with outer and inner contours and scenes containing multiple coexisting objects. For the processed MSRA10K images, points are sampled according to gray-level variations in the original images using a fixed sampling radius of 0.5 pixels.

Establishing reliable ground truth for each test image is a key challenge. For real-world images collected from online sources, manual annotation of cognitive contours requires substantial time and effort. Specifically, annotations are conducted on the open-source data labeling platform Label Studio (https://labelstud.io/), which supports interactive polygon annotation. Our annotation follows a "coarse-to-fine" recognition and localization mechanism based on dynamic visual scale adjustments, achieved by repeatedly zooming in and out of the images on the platform: zooming out provides a high-level view to perceive overall Gestalt grouping trends (proximity, continuity, similarity, and closure), covering both outer contours and inner enclosed regions, whereas zooming in enables fine-scale inspection to place polygon vertices accurately along the object. For samples with clear and consistent structural trends, polygon vertices are placed directly along the perceived contour trajectory; for ambiguous samples with unclear local trends (such as narrow gaps or concavities), multiple candidate contours are annotated to reflect alternative interpretations, and the final ground truth is determined via collective discussion against the original images. Through iterative multi-scale zooming and point-by-point refinement, the platform exports precise polygon coordinates in JSON format, which are then rasterized and refined via morphological thinning to obtain single-pixel-wide ground-truth contours. For the MSRA10K images, ground-truth contours are directly extracted from the boundaries of the original object masks to avoid manual subjectivity.

Download the SPOCS dataset from [Google Drive](https://drive.google.com/file/d/1eYzXQR8gnut6ZCfR00nkIkUsxd5vUt52/view?usp=sharing).

### Robustness Evaluation

Five geometric transformations are used for robustness evaluation:

- **Rotation:** The rotation angle θ is sampled from [-180°, 180°] with an interval of 20°, excluding 0°.
- **Uniform scaling:** The same scaling factor is used in the horizontal and vertical directions, i.e., sx = sy. The scaling factor is sampled from [0.5, 2.0] with an interval of 0.1, excluding 1.0.
- **Non-uniform scaling:** sx and sy are independently sampled from [0.7, 1.5] with an interval of 0.1, excluding the cases where sx = sy.
- **Combined transformation:** Rotation is first performed with θ ∈ [-45°, 45°] at an interval of 15°, excluding 0°; uniform or non-uniform scaling is then applied with sx, sy ∈ [0.8, 1.2] at an interval of 0.1.
- **Shearing:** The horizontal and vertical shearing factors hx and hy are sampled from (0, 0.4] with an interval of 0.05.

The augmentation code is available in [augmentation.py](./augmentation.py).

