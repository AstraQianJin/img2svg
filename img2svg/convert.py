"""Core raster -> SVG conversion, powered by vtracer (>= 1.0 API)."""
from __future__ import annotations

import os

import vtracer


def convert_image(
    input_path: str,
    output_path: str,
    *,
    colormode: str = "color",
    mode: str = "spline",
    filter_speckle: int = 4,
    color_precision: int = 6,
    path_precision: int = 2,
) -> str:
    """Convert a raster image (PNG/JPG/WebP/BMP) to SVG. Returns output path."""
    if not os.path.isfile(input_path):
        raise FileNotFoundError(input_path)
    if colormode == "binary":
        cfg = vtracer.Config(
            clustering="bw",
            mode=mode,
            filter_speckle=filter_speckle,
            path_precision=path_precision,
        )
    else:
        cfg = vtracer.Config(
            mode=mode,
            filter_speckle=filter_speckle,
            color_precision=color_precision,
            layer_difference=16,
            corner_threshold=60,
            length_threshold=4.0,
            max_iterations=10,
            splice_threshold=45,
            path_precision=path_precision,
        )
    vtracer.convert_file(input_path, output_path, cfg)
    return output_path
