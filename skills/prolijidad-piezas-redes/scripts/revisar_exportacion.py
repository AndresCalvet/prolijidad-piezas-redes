#!/usr/bin/env python3
"""Inspect raster export dimensions and create mobile and guide previews."""
import argparse
import json
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageOps
except ImportError:
    raise SystemExit("Se necesita Pillow. Instalalo en tu entorno si deseas utilizar esta herramienta.")

FORMATS = {
    "feed-45": (1080, 1350),
    "feed-34": (1080, 1440),
    "square": (1080, 1080),
    "vertical": (1080, 1920),
    "vertical-ad": (1080, 1920),
    "linkedin-link": (1200, 627),
}


def guides(width, height, preset):
    margin = round(width * 96 / 1080)
    result = {"margen_orientativo": [margin, margin, width-margin, height-margin]}
    if preset in ("feed-45", "feed-34", "square"):
        crop_w = min(width, round(height * 3/4))
        crop_h = min(height, round(width * 4/3))
        x, y = (width-crop_w)//2, (height-crop_h)//2
        result["simulacion_recorte_central_3_4"] = [x, y, x+crop_w, y+crop_h]
    if preset in ("vertical", "vertical-ad"):
        x = round(width * .06)
        result["zona_segura_orientativa"] = [
            x, round(height * .14), width-x, height-round(height * .35)
        ]
    return result


def save_new(image, directory, filename):
    path = directory / filename
    index = 1
    while path.exists():
        path = directory / f"{Path(filename).stem}-{index}.png"
        index += 1
    # Exclusive creation prevents accidental overwrite of an original.
    with path.open("xb") as target:
        image.save(target, format="PNG")
    return str(path)


def inspect(path, preset, preview_width, directory, index):
    with Image.open(path) as original:
        img = ImageOps.exif_transpose(original).convert("RGBA")
    w, h = img.size
    rectangles = guides(w, h, preset)
    expected = FORMATS.get(preset)
    output = {
        "archivo": str(path),
        "dimensiones": [w, h],
        "ratio": round(w/h, 4),
        "preset": preset,
        "dimensiones_esperadas": list(expected) if expected else None,
        "coincide_con_preset": (w, h) == expected if expected else None,
        "guias_xyxy": rectangles,
    }
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        preview = img.resize((preview_width, max(1, round(h * preview_width/w))), Image.Resampling.LANCZOS)
        prefix = f"{index:02d}-{path.stem}"
        output["preview_movil"] = save_new(preview, directory, prefix+"-movil.png")
        marked = img.copy()
        draw = ImageDraw.Draw(marked)
        colors = ["#00C6FF", "#FFBF00", "#F23D88"]
        for i, (_, rect) in enumerate(rectangles.items()):
            if rect[2] > rect[0] and rect[3] > rect[1]:
                draw.rectangle((rect[0], rect[1], min(w-1, rect[2]), min(h-1, rect[3])), outline=colors[i], width=max(2, round(w/300)))
        output["preview_guias"] = save_new(marked, directory, prefix+"-guias.png")
        output["colores_guias"] = dict(zip(rectangles, colors))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("imagenes", nargs="+", type=Path)
    parser.add_argument("--formato", choices=["auto", *FORMATS], default="auto")
    parser.add_argument("--ancho-preview", type=int, default=390)
    parser.add_argument("--preview-dir", type=Path)
    args = parser.parse_args()
    if not 100 <= args.ancho_preview <= 2000:
        parser.error("--ancho-preview debe estar entre 100 y 2000.")
    results = []
    failed = False
    for i, path in enumerate(args.imagenes, 1):
        try:
            result = inspect(path, args.formato, args.ancho_preview, args.preview_dir, i)
            failed |= result["coincide_con_preset"] is False
            results.append(result)
        except (OSError, ValueError) as exc:
            results.append({"archivo": str(path), "error": str(exc)})
            failed = True
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
