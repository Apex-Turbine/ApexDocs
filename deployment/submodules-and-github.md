# GitHub Repository Structure & Submodules

The unified documentation portal lives on GitHub under the **`Apex-Turbine`** organization and combines standalone product manuals with two Git submodules.

## Repository Inventory

| Path in `ApexDocs` | Hosting Model | GitHub Repository | Tracking Branch |
| :--- | :--- | :--- | :--- |
| Root, `DS/`, `DX/`, `GageMap/`, `Custom Development/DS-API/`, `License Manager/`, `Release Policies/`, `deployment/` | Direct files in `ApexDocs` | `https://github.com/Apex-Turbine/ApexDocs` | `main` |
| `DX+/` | Git Submodule | `https://github.com/Apex-Turbine/dxplus-doc` | `main` |
| `Custom Development/Phoenix API/` | Git Submodule | `https://github.com/Apex-Turbine/phoenix-doc` | `main` |

## Cloning `ApexDocs` with Submodules

Always pass `--recurse-submodules` when cloning:

```bash
git clone --recurse-submodules https://github.com/Apex-Turbine/ApexDocs.git
cd ApexDocs
```

If the repository was already cloned without submodules, initialize them with:

```bash
git submodule update --init --recursive
```

To fast-forward both submodules to the latest commits on `main` (`.gitmodules` tracking branch):

```bash
git submodule update --remote --merge
```

## Editing Inside a Submodule

1. Enter the submodule and confirm you are on `main` (not detached `HEAD`):

   ```bash
   cd DX+   # or "Custom Development/Phoenix API"
   git checkout main
   git pull origin main
   ```

2. Commit and push changes inside the submodule first:

   ```bash
   git add -A
   git commit -m "docs: update DX+ documentation"
   git push origin main
   ```

3. Return to the `ApexDocs` root repository, rebuild HTML and PDF outputs, and push the updated submodule pointer and built files:

   ```bash
   cd ..
   ./build.sh    # or .\build.ps1 on Windows
   git add -A
   git commit -m "chore: bump DX+ submodule and rebuild docs"
   git push origin main
   ```

## Content & Asset Conventions

- **Zero GitBook artifacts**: Do not re-introduce `.gitbook/`, `SUMMARY.md` GitBook sidebars, YAML `cover:` frontmatter, `{% hint %}` / `{% embed %}` Liquid tags, or `<table data-view="cards">` blocks.
- **Directory index files**: Use **`README.md`** as the landing page in every folder so browsing natively on GitHub and building with MkDocs Material behave identically.
- **Case-exact relative links**: Although Windows filesystems are case-insensitive, GitHub Pages, Linux environments, and Git are case-sensitive. Always match exact on-disk casing in Markdown links and image paths.
- **Spaces in paths**: URL-encode spaces as `%20` in Markdown links (for example `[Phoenix API](Phoenix%20API/README.md)`, `[DB Manager](Tools/DB%20Manager/README.md)`).
