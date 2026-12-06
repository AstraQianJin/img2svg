# img2svg

**Turn any raster image into a clean SVG vector — from the command line, from Python, or from inside [Grok Build](https://x.ai/cli).**

Logos, icons, mascots, illustrations: drop in a PNG/JPG/WebP, get back a
lightweight, infinitely scalable SVG. Powered by the
[vtracer](https://github.com/visioncortex/vtracer) engine.

## Why

- **Three ways to use it** — CLI, Python API, and an MCP tool that plugs
  straight into Grok Build (and other MCP hosts).
- **Logo mode** — `--binary` traces black & white artwork into a tiny
  single-colour SVG.
- **No uploads, no SaaS** — everything runs locally on your machine.

## Quick start

```bash
pip install -r requirements.txt

# CLI
python -m img2svg.cli logo.png                 # -> logo.svg
python -m img2svg.cli mascot.png --binary      # logo / line-art mode
python -m img2svg.cli photo.jpg -o photo.svg --colors 4
```

```python
from img2svg import convert_image
convert_image("logo.png", "logo.svg", colormode="binary")
```

## Use it inside Grok Build

This repo is a Grok Build plugin. It ships:

- `.grok-plugin/plugin.json` — plugin manifest
- `.mcp.json` — registers the `image_to_svg` MCP tool (stdio server)
- `skills/img2svg/SKILL.md` — teaches the agent when and how to vectorize

Once installed, just tell Grok Build:

> "Vectorize `assets/mascot.png` into an SVG for the website header."

## Options

| Option | Default | Meaning |
| --- | --- | --- |
| `--binary` | off | black & white tracing for logos / line art |
| `--polygon` | off | straight polygon paths instead of smooth splines |
| `--speckle` | 4 | ignore specks smaller than N px² |
| `--colors` | 6 | colour precision (1–8) in colour mode |

## Roadmap

- [ ] Batch conversion and folder watch mode
- [ ] SVG optimizer pass (path simplification, size report)
- [ ] Web demo (drag & drop, side-by-side preview)
- [ ] Publish to the Grok plugin marketplace

## 中文说明

把 PNG/JPG/WebP 位图一键转成干净的 SVG 矢量图。三种用法：命令行、
Python 调用、以及作为 Grok Build 插件的 MCP 工具——在 Grok Build 里
说一句“把这张图转成 SVG”就能用。Logo 和线稿用 `--binary` 黑白模式，
文件更小、更干净。全部本地运行，不上传图片。

## License

MIT
