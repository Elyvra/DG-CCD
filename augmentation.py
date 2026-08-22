"""SIOS Fig. 11 five-group augmentation specifications."""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class TransformSpec:
    group: str
    name: str
    params: dict[str, float]
    matrix: np.ndarray


def frange(start: float, stop: float, step: float) -> list[float]:
    count = int(round((stop - start) / step))
    return [round(start + i * step, 10) for i in range(count + 1)]


def rotation_matrix(angle_deg: float) -> np.ndarray:
    theta = math.radians(angle_deg)
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s, 0.0], [s, c, 0.0]], dtype=np.float32)


def scaling_matrix(sx: float, sy: float) -> np.ndarray:
    return np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0]], dtype=np.float32)


def shearing_matrix(hx: float, hy: float) -> np.ndarray:
    return np.array([[1.0, hx, 0.0], [hy, 1.0, 0.0]], dtype=np.float32)


def compose(first: np.ndarray, second: np.ndarray) -> np.ndarray:
    first_3x3 = np.vstack([first, [0.0, 0.0, 1.0]])
    second_3x3 = np.vstack([second, [0.0, 0.0, 1.0]])
    return (second_3x3 @ first_3x3)[:2].astype(np.float32)


def build_transform_specs(include_original: bool = True) -> list[TransformSpec]:
    specs: list[TransformSpec] = []

    if include_original:
        specs.append(
            TransformSpec(
                group="original",
                name="orig",
                params={},
                matrix=scaling_matrix(1.0, 1.0),
            )
        )

    # Rotation: [-180, 180], step 20, excluding 0; 18 variants.
    for angle in range(-180, 181, 20):
        if angle == 0:
            continue
        specs.append(
            TransformSpec(
                group="rotation",
                name=f"rot_{angle:+04d}",
                params={"angle_deg": float(angle)},
                matrix=rotation_matrix(angle),
            )
        )

    # U-Scaling: sx=sy in [0.5, 2.0], step 0.1, excluding 1.0; 15 variants.
    for scale in frange(0.5, 2.0, 0.1):
        if math.isclose(scale, 1.0):
            continue
        specs.append(
            TransformSpec(
                group="u_scaling",
                name=f"us_{scale:.1f}",
                params={"scale": scale},
                matrix=scaling_matrix(scale, scale),
            )
        )

    # N-Scaling: sx,sy in [0.7, 1.5], step 0.1, excluding sx=sy; 72 variants.
    non_uniform_values = frange(0.7, 1.5, 0.1)
    for sx in non_uniform_values:
        for sy in non_uniform_values:
            if math.isclose(sx, sy):
                continue
            specs.append(
                TransformSpec(
                    group="n_scaling",
                    name=f"ns_{sx:.1f}_{sy:.1f}",
                    params={"sx": sx, "sy": sy},
                    matrix=scaling_matrix(sx, sy),
                )
            )

    # Combined: rotation then x/y scaling; 6 angles * 5 sx * 5 sy = 150 variants.
    combined_angles = [-45, -30, -15, 15, 30, 45]
    combined_values = frange(0.8, 1.2, 0.1)
    for angle in combined_angles:
        for sx in combined_values:
            for sy in combined_values:
                specs.append(
                    TransformSpec(
                        group="combined",
                        name=f"cmb_{angle:+03d}_{sx:.1f}_{sy:.1f}",
                        params={"angle_deg": float(angle), "sx": sx, "sy": sy},
                        matrix=compose(
                            rotation_matrix(angle),
                            scaling_matrix(sx, sy),
                        ),
                    )
                )

    # Shearing: hx,hy in [0.00, 0.40], step 0.05, excluding hx=hy; 72 variants.
    shear_values = frange(0.0, 0.4, 0.05)
    for hx in shear_values:
        for hy in shear_values:
            if math.isclose(hx, hy):
                continue
            specs.append(
                TransformSpec(
                    group="shearing",
                    name=f"shr_{hx:.2f}_{hy:.2f}",
                    params={"hx": hx, "hy": hy},
                    matrix=shearing_matrix(hx, hy),
                )
            )

    return specs


def print_summary(source_images: int = 815) -> None:
    specs = build_transform_specs(include_original=True)
    counts = Counter(spec.group for spec in specs)
    for group in ("rotation", "u_scaling", "n_scaling", "combined", "shearing"):
        print(f"{group:12s}: {counts[group]:3d} variants per source image")
    print(f"{'original':12s}: {counts['original']:3d} image per source image")
    print(f"{'total':12s}: {len(specs):3d} images per source image")
    print(f"dataset total: {source_images} * {len(specs)} = {source_images * len(specs):,}")


if __name__ == "__main__":
    print_summary()
