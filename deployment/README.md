# ApexDocs Build, Submodules, and GitHub Pages Hosting

> [!NOTE]
> **Maintainer-Only Documentation**: This `deployment/` folder documents repository build scripts, submodule workflows, and GitHub Pages publishing for `ApexDocs` maintainers. It is intentionally excluded from the user-facing documentation site (`index.html`, `pages/`) and compiled PDF manuals (`pdf/`).

This section documents how the unified **APEX Documentation** (`ApexDocs`) repository is structured, compiled locally to web HTML and downloadable PDF deliverables, maintained across **GitHub submodules**, and published directly from the **`main` branch root (`/`)** via **GitHub Pages** at **`https://docs.apexturbine.com/`**.

## Contents

1. [Compiling Documentation Locally (HTML & PDF)](building-and-compiling.md) — Python prerequisites, build script usage (`build.ps1`, `build.sh`, `build_docs.py`), favicon generation, MkDocs Material static builds, and Playwright PDF compilation.
2. [GitHub Structure & Submodule Workflow](submodules-and-github.md) — Repository layout under `github.com/Apex-Turbine` and working with the `DX+` (`dxplus-doc`) and `Custom Development/Phoenix API` (`phoenix-doc`) submodules on `main`.

## Publishing Architecture

```mermaid
flowchart LR
    Dev["Author Pulls main & Submodules"] --> Sub["DX+ (main) & Phoenix API (main)"]
    Sub --> Build["build.ps1 / build.sh / build_docs.py"]
    Build --> Fav["favicon.ico & assets/images/favicon.png"]
    Build --> PdfOut["pdf/*.pdf (7 Downloadable Manuals)"]
    Build --> WebOut["index.html, 404.html, pages/, assets/, search/"]
    Fav --> Push["git push origin main"]
    PdfOut --> Push
    WebOut --> Push
    Push --> GHP["GitHub Pages Root (docs.apexturbine.com)"]
```
