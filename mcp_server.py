#!/usr/bin/env python3
"""Minimal stdio MCP server exposing the `image_to_svg` tool.

Implements just enough of the Model Context Protocol (JSON-RPC 2.0 over
stdio) for hosts such as Grok Build to list and call one tool:
convert a local raster image file to SVG.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from img2svg.convert import convert_image  # noqa: E402

TOOLS = [
    {
        "name": "image_to_svg",
        "description": (
            "Convert a local raster image (PNG, JPG, WebP, BMP) to a vector SVG file. "
            "Use binary=true for logos and line art."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "input_path": {"type": "string", "description": "Path to the source image"},
                "output_path": {"type": "string", "description": "Where to write the .svg (optional)"},
                "binary": {"type": "boolean", "description": "Black & white mode for logos/line art"},
            },
            "required": ["input_path"],
        },
    }
]


def handle(req: dict) -> dict | None:
    method = req.get("method", "")
    rid = req.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "img2svg", "version": "0.1.0"},
        }}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        args = (req.get("params") or {}).get("arguments") or {}
        try:
            out = args.get("output_path") or os.path.splitext(args["input_path"])[0] + ".svg"
            convert_image(args["input_path"], out, colormode="binary" if args.get("binary") else "color")
            text = f"Converted {args['input_path']} -> {out} ({os.path.getsize(out):,} bytes)"
            return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": text}]}}
        except Exception as exc:  # noqa: BLE001
            return {"jsonrpc": "2.0", "id": rid, "result": {
                "content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True}}
    if rid is not None:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Unknown method {method}"}}
    return None


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            resp = handle(json.loads(line))
        except Exception as exc:  # noqa: BLE001
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
