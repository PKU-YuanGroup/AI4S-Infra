#!/usr/bin/env python3
"""ESP 图后处理：TGA→PNG 干净重存 + 放大 + 可选 BWR 色标合成。

坑 28/29/30 的固化：PNG 必须 clean re-save（否则部分查看器加载失败）；
色标用 matplotlib bwr 生成透明 PNG 后合成到右侧，范围与渲染色阶一致。
"""

from __future__ import annotations

import argparse
import io
import os
import sys

from PIL import Image


def clean_save_rgb(image: Image.Image, path: str) -> Image.Image:
    """Re-encode as plain RGB so the PNG carries no stray metadata."""
    rgb = image.convert("RGB")
    rgb.save(path, "PNG", optimize=True)
    return rgb


def colorbar_png(
    *,
    vmin: float,
    vmax: float,
    height: int,
    width: int = 140,
    label: str = "ESP (a.u.)",
) -> Image.Image:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure = plt.figure(figsize=(1.4, height / 100.0))
    axis = figure.add_axes([0.05, 0.05, 0.25, 0.9])
    color_map = plt.get_cmap("bwr")
    normalized = matplotlib.colors.Normalize(vmin=vmin, vmax=vmax)
    axis.imshow([[vmin, vmax]], cmap=color_map, norm=normalized, aspect="auto")
    axis.yaxis.tick_right()
    axis.yaxis.set_label_position("right")
    axis.set_ylabel(label)
    axis.set_xticks([])
    axis.set_yticks([vmin, 0, vmax])
    axis.set_yticklabels([f"{vmin:.2f}", "0", f"{vmax:.2f}"])
    buffer = io.BytesIO()
    figure.savefig(buffer, format="PNG", transparent=True, dpi=300, bbox_inches="tight")
    plt.close(figure)
    colorbar = Image.open(buffer).convert("RGBA")
    scale = height / colorbar.height
    return colorbar.resize((max(1, int(colorbar.width * scale)), height), Image.LANCZOS)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="tachyon 输出的 TGA")
    parser.add_argument("--output", required=True, help="最终 PNG 路径")
    parser.add_argument("--scale", type=int, default=2, help="放大倍数（默认 2）")
    parser.add_argument(
        "--colorbar",
        type=float,
        default=0.03,
        help="色标半范围（a.u.），默认 0.03；传 0 表示不合成色标",
    )
    args = parser.parse_args()

    image = Image.open(args.input)
    image.load()
    rgb = clean_save_rgb(image, args.output)
    if args.scale and args.scale != 1:
        rgb = rgb.resize((rgb.width * args.scale, rgb.height * args.scale), Image.LANCZOS)
    if args.colorbar and args.colorbar > 0:
        bar = colorbar_png(vmin=-args.colorbar, vmax=args.colorbar, height=rgb.height)
        canvas = Image.new("RGB", (rgb.width + bar.width + 8, rgb.height), "white")
        canvas.paste(rgb, (0, 0))
        canvas.paste(bar, (rgb.width + 8, 0), bar)
        rgb = canvas
    rgb.save(args.output, "PNG", optimize=True)

    with Image.open(args.output) as check:
        check.load()
        assert not check.info, f"PNG metadata not clean: {check.info}"
    print(
        os.path.abspath(args.output),
        Image.open(args.output).size,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
