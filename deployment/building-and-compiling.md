# Compiling Documentation Locally (HTML & PDF)

All APEX documentation is authored in pure **GitHub-Flavored / MkDocs Material Markdown (`.md`)** and compiled using [`build_docs.py`](https://github.com/Apex-Turbine/ApexDocs/blob/main/build_docs.py) (or the root wrapper scripts [`build.ps1`](https://github.com/Apex-Turbine/ApexDocs/blob/main/build.ps1) and [`build.sh`](https://github.com/Apex-Turbine/ApexDocs/blob/main/build.sh)).

## Prerequisites

### Python & Packages

Python **3.11 or newer** is required. Install build dependencies from [`requirements.txt`](https://github.com/Apex-Turbine/ApexDocs/blob/main/requirements.txt):

=== "Windows (PowerShell)"

    ```powershell
    py -3.13 -m pip install --upgrade pip
    py -3.13 -m pip install -r requirements.txt
    ```

=== "Linux / macOS"

    ```bash
    python3 -m pip install --upgrade pip
    python3 -m pip install -r requirements.txt
    ```

> [!TIP]
> On Windows systems with multiple Python versions, [`build.ps1`](https://github.com/Apex-Turbine/ApexDocs/blob/main/build.ps1) automatically locates a Python 3.11+ interpreter that has `mkdocs`, `markdown`, `pyyaml`, and `playwright` installed.

### Browser Engine for PDF & Favicon Rendering

PDF compilation and raster favicon generation use headless Chromium via **Playwright**:

- **Windows**: `build_docs.py` tries Playwright's bundled Chromium first and automatically falls back to **Microsoft Edge** (`msedge.exe`) if bundled Chromium has not been downloaded.
- **Linux / macOS**: Install Playwright's Chromium binary once:

```bash
python3 -m playwright install chromium
```

## Build Script Usage

Running the script with no flags performs a complete GitHub Pages release build:

=== "Windows (PowerShell)"

    ```powershell
    .\build.ps1
    ```

=== "Linux / macOS"

    ```bash
    ./build.sh
    ```

=== "Direct Python"

    ```powershell
    py -3.13 build_docs.py
    ```

### What a Full Build Generates at Repository Root

1. **APEX Favicons**: Renders `config/assets/images/apex-favicon.svg` into multi-size `favicon.ico` at the repository root and `config/assets/images/favicon.png` (copied into `assets/images/favicon.png`).
2. **Downloadable PDF Manuals (`pdf/*.pdf`)**: Compiles all 7 product suites into `pdf/` so they are directly downloadable from GitHub Pages (`/pdf/<slug>.pdf`) and linked from `index.html`, `pages/PDF_MANUALS.html`, and each suite landing page.
3. **GitHub Pages Web Root**: Builds the MkDocs Material static site in `--strict` mode and writes:
   - `index.html` and `404.html` at the repository root (`/`)
   - `pages/` containing `DOC_INDEX.html`, `PDF_MANUALS.html`, and all 7 product documentation trees (including compiled HTML for submodules `pages/DX+/` and `pages/Custom Development/Phoenix API/`)
   - `assets/` and `search/` at the repository root
   - Preserves `CNAME` (`docs.apexturbine.com`) and `.nojekyll`

### Supported Product Suites

| `--target` Value | Source Folder | Web Subdirectory | PDF Output |
| :--- | :--- | :--- | :--- |
| `DS` | `DS/` | `pages/DS/` | `pdf/DS.pdf` |
| `DX` | `DX/` | `pages/DX/` | `pdf/DX.pdf` |
| `GageMap` | `GageMap/` | `pages/GageMap/` | `pdf/GageMap.pdf` |
| `DX+` | `DX+/` | `pages/DX+/` | `pdf/DX-Plus.pdf` |
| `Custom Development` | `Custom Development/` | `pages/Custom Development/` | `pdf/Custom-Development.pdf` |
| `License Manager` | `License Manager/` | `pages/License Manager/` | `pdf/License-Manager.pdf` |
| `Release Policies` | `Release Policies/` | `pages/Release Policies/` | `pdf/Release-Policies.pdf` |

The maintainer-only `deployment/` folder and `<!-- maintainer-only-start --> ... <!-- maintainer-only-end -->` blocks in `README.md` are excluded from the compiled GitHub Pages HTML and PDF outputs.

## Useful Options & Partial Builds

```powershell
# Clean staging directory before and after a full build
.\build.ps1 -Clean

# Rebuild only the web HTML (reusing existing pdf/*.pdf)
.\build.ps1 -SkipPdf

# Rebuild only a single product PDF manual
.\build.ps1 -PdfOnly -Target DX

# Also export standalone offline per-product HTML bundles to dist/html/
.\build.ps1 -StandaloneHtml -Output dist
```

Equivalent `build_docs.py` / `./build.sh` flags: `--clean`, `--skip-pdf`, `--pdf-only`, `--target <name>`, `--standalone-html`, `--output <dir>`, `--no-strict`.

## Publishing to GitHub Pages

After running the build script and verifying the output locally, commit the updated Markdown sources, generated root HTML files (`index.html`, `404.html`, `favicon.ico`, `pages/`, `assets/`, `search/`), and compiled manuals (`pdf/*.pdf`), then push to `main`:

```powershell
git add -A
git commit -m "docs: rebuild HTML and PDF documentation"
git push origin main
```

GitHub Pages serves the `main` branch root (`/`) automatically at **`https://docs.apexturbine.com/`**.
