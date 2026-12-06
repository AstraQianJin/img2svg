---
name: img2svg
description: Convert raster images (PNG, JPG, WebP, BMP) to SVG vector files when the user asks to vectorize an image, turn a logo or icon into SVG, or needs a scalable version of a bitmap.
---

# img2svg

Use the `image_to_svg` MCP tool (or the `img2svg` CLI) to convert a local
raster image into a clean SVG.

## When to use

- The user has a PNG/JPG logo, icon, mascot or illustration and wants SVG.
- The user says "vectorize", "trace this image", "转成 SVG", "矢量化".

## How

1. Call `image_to_svg` with the image path. Leave `output_path` empty to
   write next to the source as `<name>.svg`.
2. For logos and line art, set `binary: true` — it produces a much smaller,
   single-colour SVG.
3. For photos and rich illustrations, expect a large SVG; suggest resizing
   the source down first if the file comes out huge.
4. Report the output path and file size. Never paste the raw SVG into chat
   unless the user asks for the code itself.
