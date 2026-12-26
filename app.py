"""Generador de sitio estático mínimo para el laboratorio de CI/CD.

`render_index()` arma el HTML (testeable sin tocar disco) y `build()` escribe
`index.html` en el directorio de salida. El CLI usa `--out` (default: dist/).
"""

from __future__ import annotations

import argparse
import html
from pathlib import Path

TITLE = "Laboratorio CI/CD con GitHub Actions"
SUBTITLE = "Sitio desplegado automáticamente en cada push a main"
STAGES = ("build", "test", "deploy")


def render_index(
    title: str = TITLE,
    subtitle: str = SUBTITLE,
    stages: tuple[str, ...] = STAGES,
) -> str:
    items = "\n".join(f"      <li>{html.escape(stage)}</li>" for stage in stages)
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
</head>
<body>
  <main>
    <h1>{html.escape(title)}</h1>
    <p>{html.escape(subtitle)}</p>
    <ol>
{items}
    </ol>
  </main>
</body>
</html>
"""


def build(output_dir: Path) -> Path:
    """Escribe index.html dentro de output_dir y devuelve su ruta."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    index = output_dir / "index.html"
    index.write_text(render_index(), encoding="utf-8")
    return index


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera el sitio estático del laboratorio.")
    parser.add_argument("--out", default="dist", help="Directorio de salida (default: dist)")
    args = parser.parse_args()
    index = build(Path(args.out))
    print(f"Sitio generado en {index}")


if __name__ == "__main__":
    main()
