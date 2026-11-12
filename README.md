# DG-CCD: A Density Gradient-Based Cognitive Contour Detector for Sparse-Structured Objects

This paper proposes a novel density-gradient-based method for detecting cognitive contours of sparse-structured objects, which can effectively handle complex topological scenarios involving both outer and inner contours and multiple coexisting objects. Additionally, a new image dataset, named SPOCS, is constructed for evaluating cognitive contour detection performance in these challenging scenarios. Here are the SPOCS dataset and the augmentation code used in this paper. The complete DG-CCD implementation will be made available upon publication.

### Dataset

The SPOCS dataset consists of real-world multi-object scenes collected from online sources and sparsified images generated from MSRA10K. For the latter, points are sampled according to gray-level variations in the source images, using a fixed sampling radius of 0.5 pixels.

The main challenge lies in establishing the ground truth for each test image. For real-world multi-object scenes collected from online sources, we manually annotated the cognitive contours of sparse-structured objects, a process requiring considerable human effort and time. Specifically, two trained annotators independently labeled all samples using polygon masks on the Label Studio platform (https://labelstud.io/). They followed unified Gestalt-based perceptual grouping guidelines and delineated the overall Gestalt shapes without consulting one another. Annotation consistency was assessed using region IoU and contour F-score, with a spatial matching tolerance of 0.0075 times the image diagonal. Regions with high agreement were consolidated, while discrepant contours were reviewed and adjudicated by a third senior researcher. The consolidated masks were subsequently converted into contour maps and refined through morphological thinning to obtain clean, single-pixel-wide ground-truth contours. For sparsified images generated from MSRA10K, we directly extracted the boundaries of the corresponding original object shapes to define the ground truth.

Download the SPOCS dataset from [Google Drive](https://drive.google.com/file/d/1eYzXQR8gnut6ZCfR00nkIkUsxd5vUt52/view?usp=sharing).

### Robustness Evaluation

Five geometric transformations are used for robustness evaluation:

- **Rotation:** The rotation angle θ is sampled from [-180°, 180°] with an interval of 20°, excluding 0°.
- **Uniform scaling:** The same scaling factor is used in the horizontal and vertical directions, i.e., sx = sy. The scaling factor is sampled from [0.5, 2.0] with an interval of 0.1, excluding 1.0.
- **Non-uniform scaling:** sx and sy are independently sampled from [0.7, 1.5] with an interval of 0.1, excluding the cases where sx = sy.
- **Combined transformation:** Rotation is first performed with θ ∈ [-45°, 45°] at an interval of 15°, excluding 0°; uniform or non-uniform scaling is then applied with sx, sy ∈ [0.8, 1.2] at an interval of 0.1.
- **Shearing:** The horizontal and vertical shearing factors hx and hy are sampled from (0, 0.4] with an interval of 0.05.

The augmentation code is available in [augmentation.py](./augmentation.py).

