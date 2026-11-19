# DG-CCD: A Density Gradient-Based Cognitive Contour Detector for Sparse-Structured Objects

This paper proposes a novel density-gradient-based method for detecting cognitive contours of sparse-structured objects, which can effectively handle complex topological scenarios involving both outer and inner contours and multiple coexisting objects. Additionally, a new image dataset, named SPOCS, is constructed for evaluating cognitive contour detection performance in these challenging scenarios. Here are the SPOCS dataset and the augmentation code used in this paper. The complete DG-CCD implementation will be made available upon publication.

### Dataset

The SPOCS dataset consists of real-world multi-object scenes collected from online sources and processed images derived from MSRA10K. For the processed MSRA10K images, points are sampled according to gray-level variations in the original images using a fixed sampling radius of 0.5 pixels.

Establishing reliable ground truth for each test image is a key challenge. For real-world multi-object scenes collected from online sources, manual annotation of cognitive contours requires substantial time and effort. Specifically, two of the authors independently annotated all samples with polygon masks on the Label Studio platform (https://labelstud.io/) without discussion, following unified Gestalt-based grouping principles (proximity, continuity, similarity, and closure) to delineate overall shapes, including both outer contours and inner enclosed regions. To evaluate consistency between the two annotations, we convert the polygon masks into binary masks and compute region Intersection-over-Union (IoU) and contour F-score with a spatial matching tolerance of 0.0075 times the image diagonal, a scale-normalized tolerance convention adopted from contour and boundary evaluation literature. High-agreement matched regions ($\mathrm{IoU}\geq0.80$) are merged via binary mask union to preserve complete agreed regions, whereas low-agreement or unmatched regions—such as missed units or conflicting inner and outer contours—are reviewed by a third senior researcher against the original images to determine or refine the mask. The resulting binary masks are then converted into boundary maps and refined using morphological thinning to obtain single-pixel-wide ground-truth contours. For the MSRA10K-derived images sampled with a fixed radius of 0.5 pixels, ground-truth contours are directly extracted from the boundaries of the original object masks to avoid manual subjectivity. 

Download the SPOCS dataset from [Google Drive](https://drive.google.com/file/d/1eYzXQR8gnut6ZCfR00nkIkUsxd5vUt52/view?usp=sharing).

### Robustness Evaluation

Five geometric transformations are used for robustness evaluation:

- **Rotation:** The rotation angle θ is sampled from [-180°, 180°] with an interval of 20°, excluding 0°.
- **Uniform scaling:** The same scaling factor is used in the horizontal and vertical directions, i.e., sx = sy. The scaling factor is sampled from [0.5, 2.0] with an interval of 0.1, excluding 1.0.
- **Non-uniform scaling:** sx and sy are independently sampled from [0.7, 1.5] with an interval of 0.1, excluding the cases where sx = sy.
- **Combined transformation:** Rotation is first performed with θ ∈ [-45°, 45°] at an interval of 15°, excluding 0°; uniform or non-uniform scaling is then applied with sx, sy ∈ [0.8, 1.2] at an interval of 0.1.
- **Shearing:** The horizontal and vertical shearing factors hx and hy are sampled from (0, 0.4] with an interval of 0.05.

The augmentation code is available in [augmentation.py](./augmentation.py).

