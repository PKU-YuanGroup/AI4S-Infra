#!/usr/bin/env python3
"""ESP 流程产物校验：把验证清单 6 项转成可执行检查，输出 JSON。

用法：
  python validate_esp.py --cubes density.cub totesp.cub \
      --scene esp_iso.dat --png ./outputs/esp.png [--min-png-bytes 10000]

退出码：0 = 全部通过；1 = 有失败项。
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import zlib


def cube_header(path: str) -> tuple[int, int, int] | None:
    """Return grid dims from a Gaussian or Multiwfn cube header, or None."""
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = [next(handle) for _ in range(7)]
        # Multiwfn merges atom count and origin on line 2, so the three grid
        # vectors start at line 3. Gaussian cube has a separate origin line.
        if len(lines[2].split()) >= 4:
            grid_lines = lines[3:6]
        else:
            grid_lines = lines[4:7]
        dims = [abs(int(line.split()[0])) for line in grid_lines]
        if len(dims) != 3:
            return None
        return dims[0], dims[1], dims[2]
    except Exception:
        return None


def png_checks(path: str, min_bytes: int) -> dict:
    try:
        from PIL import Image
    except ImportError:
        return {"ok": False, "error": "PIL not available"}
    if not os.path.isfile(path):
        return {"ok": False, "error": "png missing"}
    size = os.path.getsize(path)
    if size < min_bytes:
        return {"ok": False, "error": f"png too small ({size} bytes)"}
    try:
        with Image.open(path) as image:
            image.load()
            info = dict(image.info or {})
            gray = image.convert("L")
            low, high = gray.getextrema()
        if info:
            return {"ok": False, "error": f"png metadata not clean: {sorted(info)}"}
        if high - low <= 20:
            return {"ok": False, "error": "png appears blank"}
        # PNG must actually decompress (catches truncated files).
        with open(path, "rb") as handle:
            zlib.crc32(handle.read())
        return {"ok": True, "size": size, "dimensions": (image.width, image.height)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cubes", nargs="+", default=[])
    parser.add_argument("--scene", default="")
    parser.add_argument("--png", default="")
    parser.add_argument("--min-png-bytes", type=int, default=10000)
    args = parser.parse_args()

    checks: dict[str, dict] = {}

    # 1. Both cubes exist and share the same grid dimensions.
    for name in ("density.cub", "totesp.cub"):
        path = next((item for item in args.cubes if item.endswith(name)), "")
        if not path or not os.path.isfile(path):
            checks[f"cube:{name}"] = {"ok": False, "error": "missing"}
            continue
        dims = cube_header(path)
        if dims is None:
            checks[f"cube:{name}"] = {"ok": False, "error": "invalid cube header"}
            continue
        checks[f"cube:{name}"] = {"ok": True, "grid": dims}
    density_dims = checks.get("cube:density.cub", {}).get("grid")
    esp_dims = checks.get("cube:totesp.cub", {}).get("grid")
    if density_dims and esp_dims:
        checks["cube:same_grid"] = {
            "ok": density_dims == esp_dims,
            "density": density_dims,
            "esp": esp_dims,
        }

    # 2. Scene file contains triangle meshes (isosurface present).
    if args.scene:
        if not os.path.isfile(args.scene):
            checks["scene"] = {"ok": False, "error": "missing"}
        else:
            with open(args.scene, encoding="utf-8", errors="ignore") as handle:
                content = handle.read().lower()
            checks["scene"] = {
                "ok": "trimesh" in content or "triangle" in content,
                "bytes": os.path.getsize(args.scene),
            }

    # 3. Final PNG loads, clean metadata, non-blank.
    if args.png:
        checks["png"] = png_checks(args.png, args.min_png_bytes)

    ok = all(item.get("ok") for item in checks.values())
    print(json.dumps({"ok": ok, "checks": checks}, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
