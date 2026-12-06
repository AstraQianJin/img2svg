"""img2svg — raster image to SVG converter, also a Grok Build plugin."""
from .convert import convert_image

__version__ = "0.1.0"
__all__ = ["convert_image", "__version__"]
