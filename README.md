# Pipeline CI/CD con GitHub Actions

Laboratorio del curso: pipeline básico que construye, prueba y despliega un sitio estático en cada `push` a `main`.

## Flujo

```text
push a main ──> [Build] ──> [Test] ──> [Deploy (GitHub Pages)]
                  │            │              │
             genera dist/   unittest       publica el
             y lo sube     (los 3)         artefacto
             como artefacto               en Pages
```

## Estructura

```text
app.py                        # generador del sitio estático (Python stdlib)
test_app.py                   # 3 tests unitarios
guia-workflow.yml             # GUÍA de referencia (no es un workflow activo)
.github/workflows/ci.yml      # lo escribís vos a mano siguiendo la guía
```

## Etapas

| Job | Qué hace | Por qué está separado |
|---|---|---|
| **build** | Instala Python 3.12, ejecuta `python app.py --out dist` y publica `dist/` como artefacto | Aísla la construcción; produce el único insumo del deploy |
| **test** | Clona el repo y ejecuta `python -m unittest discover -v` | Valida el código antes de publicar; si falla, corta el pipeline (`needs`) |
| **deploy** | Descarga el artefacto, lo empaqueta para Pages y lo publica con `actions/deploy-pages` | Solo corre si build y test pasaron; queda registrado en el environment `github-pages` con su URL |

## Trigger

Automático en cada `push` a `main` (`on.push.branches`). Además `workflow_dispatch` permite relanzarlo a mano desde la pestaña Actions.

## Decisiones de diseño

- **Reproducible**: sin dependencias externas (solo stdlib de Python) y versión fijada `python-version: "3.12"`; acciones pinneadas por major tag.
- **Separación de etapas**: tres jobs encadenados con `needs`; el artefacto es el contrato entre build y deploy.
- **Permisos mínimos**: `contents: read`, `pages: write`, `id-token: write`; ninguna credencial de AWS.
- **Concurrencia**: un solo deploy a la vez (`group: pages`), sin cancelar el que está en curso.

## Configuración inicial (una vez)

1. Crear el repositorio en GitHub y subir la rama `main`.
2. En el repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
   GitHub habilitará el environment `github-pages` que usa el job `deploy` (repo público, o privado con GitHub Pro).
3. Hacer un `push` a `main` y ver la ejecución en la pestaña **Actions**.

## Ejecución local

```bash
python app.py --out dist          # genera dist/index.html
python -m unittest discover -v    # corre los tests
```

## Evidencias para la entrega

- Captura de una ejecución en verde con los tres jobs (`Build`, `Test`, `Deploy`).
- Captura de los logs de `Test` (y opcionalmente una ejecución en rojo rompiendo un test a propósito).
- Captura del job `Deploy` con la URL publicada y el environment `github-pages`.
