"""img2svg command line interface."""
from __future__ import annotations

import argparse
import os
import sys

from .convert import convert_image


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="img2svg",
        description="Convert raster images (PNG/JPG/WebP) to clean SVG vectors.",
    )
    p.add_argument("input", help="input image file")
    p.add_argument("-o", "--output", help="output .svg file (default: input name + .svg)")
    p.add_argument("--binary", action="store_true", help="black & white (logo / line-art) mode")
    p.add_argument("--polygon", action="store_true", help="polygon mode instead of smooth splines")
    p.add_argument("--speckle", type=int, default=4, help="filter speckle size (default 4)")
    p.add_argument("--colors", type=int, default=6, help="color precision 1-8 (default 6)")
    args = p.parse_args(argv)

    output = args.output or os.path.splitext(args.input)[0] + ".svg"
    convert_image(
        args.input,
        output,
        colormode="binary" if args.binary else "color",
        mode="polygon" if args.polygon else "spline",
        filter_speckle=args.speckle,
        color_precision=args.colors,
    )
    size = os.path.getsize(output)
    print(f"{args.input} -> {output} ({size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
