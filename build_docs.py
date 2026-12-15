#!/usr/bin/env python3
"""
APEX Documentation Builder (build_docs.py)

Builds downloadable PDF manuals (`pdf/*.pdf`), generates APEX favicons
(`favicon.ico` and `config/assets/images/favicon.png`), and compiles the unified
GitHub Pages web portal at the repository root (`index.html`, `404.html`,
`pages/`, `assets/`, `search/`).

Examples:
    py -3.13 build_docs.py                  # Full build: favicons + PDFs + strict HTML
    py -3.13 build_docs.py --skip-pdf       # Rebuild HTML site reusing existing pdf/*.pdf
    py -3.13 build_docs.py --pdf-only       # Rebuild only pdf/*.pdf
    py -3.13 build_docs.py --pdf-only --target DX
    py -3.13 build_docs.py --standalone-html --target DS --output dist
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import html
import os
import re
import shutil
import struct
import subprocess
import sys
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import markdown
import yaml


ROOT_DIR = Path(__file__).resolve().parent
CONFIG_ASSETS_DIR = ROOT_DIR / "config" / "assets"
SITE_BASE_URL = "https://docs.apexturbine.com"


@dataclass(frozen=True)
class TargetSpec:
    key: str
    folder: str
    slug: str
    title: str
    subtitle: str


TARGETS: Dict[str, TargetSpec] = {
    "DS": TargetSpec(
        key="DS",
        folder="DS",
        slug="DS",
        title="APEX Data System (DS) Documentation",
        subtitle="DS Acquisition, DR Remote, DM Automation, DO Output & Hardware Drivers",
    ),
    "DX": TargetSpec(
        key="DX",
        folder="DX",
        slug="DX",
        title="APEX Data Explorer (DX) Documentation",
        subtitle="Post-Test Data Visualization, Processing, Filtering & Limits Analysis",
    ),
    "GageMap": TargetSpec(
        key="GageMap",
        folder="GageMap",
        slug="GageMap",
        title="APEX GageMap Suite Documentation",
        subtitle="GageMap Classic (GM), GMx, GmScript, GM Theory, SDRFM & SDR Converter",
    ),
    "DX+": TargetSpec(
        key="DX+",
        folder="DX+",
        slug="DX-Plus",
        title="APEX DX+ Platform Documentation",
        subtitle="DX+DAQ, Online & Offline Analysis, Viewers, DB Manager & DXNet Bridges",
    ),
    "DXNet-Rx": TargetSpec(
        key="DXNet-Rx",
        folder="DXNet-Rx",
        slug="DXNet-Rx",
        title="DXNet-Rx Live Telemetry Viewer Documentation",
        subtitle="Cross-Platform Windows & Android Live DXNet Telemetry, 9 Plot Types, Multi-Page Dashboards & Global Limits",
    ),
    "DXNet Control": TargetSpec(
        key="DXNet Control",
        folder="DXNet-Control",
        slug="DXNet-Control",
        title="DXNet Control Documentation",
        subtitle="Cross-Platform Windows & Android Remote DX+ Fleet Control, Event Recording, Scalar Telemetry & Audit Logging",
    ),
    "Custom Development": TargetSpec(
        key="Custom Development",
        folder="Custom Development",
        slug="Custom-Development",
        title="APEX Custom Development & API Documentation",
        subtitle="DS-API (C++, MATLAB, Python) & Phoenix API (C++, Python) Developer Guide",
    ),
    "License Manager": TargetSpec(
        key="License Manager",
        folder="License Manager",
        slug="License-Manager",
        title="APEX License Manager (ApexLM) Documentation",
        subtitle="Workstation & Floating Server Daemons, CLI Tools, Web Admin UI & Offline Reservations",
    ),
    "Release Policies": TargetSpec(
        key="Release Policies",
        folder="Release Policies",
        slug="Release-Policies",
        title="APEX Software Release Policies & License Agreement",
        subtitle="Distribution, 18-Month Version Lifecycle, System Requirements, Maintenance & End-User SLA",
    ),
}

TARGET_FOLDER_NAMES = {spec.folder for spec in TARGETS.values()}

SKIP_COPY_DIRS = {
    ".git",
    "build",
    "dist",
    "site",
    "pages",
    "pdf",
    "search",
    "assets",
    ".venv",
    "venv",
    "__pycache__",
    "legacy-redirect-swa",
    "config",
    "deployment",
}

SKIP_ROOT_FILES = {
    "CMakeLists.txt",
    "requirements.txt",
    "build_docs.py",
    "build.ps1",
    "build.sh",
    "CNAME",
    ".nojekyll",
    "favicon.ico",
    "index.html",
    "404.html",
    "sitemap.xml",
    "sitemap.xml.gz",
}

SKIP_EXTS = {".dpd", ".xlsx", ".rst", ".dox", ".odt"}

ALERT_MAP = {
    "NOTE": "note",
    "TIP": "tip",
    "IMPORTANT": "info",
    "WARNING": "warning",
    "CAUTION": "danger",
}

ALERT_LABELS = {
    "NOTE": "Note",
    "TIP": "Tip",
    "IMPORTANT": "Important",
    "WARNING": "Warning",
    "CAUTION": "Caution",
}


# ---------------------------------------------------------------------------
# Link mapping & Markdown pre-processing helpers
# ---------------------------------------------------------------------------

def _resolved_path_to_site_url(resolved: Path, frag: str = "") -> str | None:
    """Map a resolved file or directory inside ROOT_DIR to its published GitHub Pages URL."""
    try:
        rel_path = resolved.resolve().relative_to(ROOT_DIR.resolve())
    except ValueError:
        return None
    if resolved.is_dir():
        readme = resolved / "README.md"
        if not readme.exists():
            return None
        rel_path = readme.relative_to(ROOT_DIR)
    posix_rel = rel_path.as_posix()
    low = posix_rel.lower()

    if low == "readme.md":
        html_rel = "index.html"
    elif low.startswith("pdf/"):
        html_rel = posix_rel
    elif low in {"doc_index.md", "products.md"} or (rel_path.parts and rel_path.parts[0] in TARGET_FOLDER_NAMES):
        if low.endswith("/readme.md"):
            html_rel = "pages/" + posix_rel[: -len("README.md")] + "index.html"
        elif rel_path.suffix.lower() == ".md":
            html_rel = "pages/" + posix_rel[:-3] + ".html"
        else:
            html_rel = "pages/" + posix_rel
    else:
        return None

    quoted = "/".join(urllib.parse.quote(part) for part in html_rel.split("/") if part)
    return f"{SITE_BASE_URL}/{quoted}{frag}"


def _transform_markdown_links_outside_code(md_text: str, transform_fn) -> str:
    """Apply transform_fn(label, href, rest) to Markdown links outside code fences and inline code."""
    link_re = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")

    def _replace_segment(segment: str) -> str:
        code_spans = [(cm.start(), cm.end()) for cm in re.finditer(r"`+[^`]*`+", segment)]

        def _repl(m: re.Match) -> str:
            if any(s <= m.start() < e or s < m.end() <= e for s, e in code_spans):
                return m.group(0)
            label, inner = m.group(1), m.group(2).strip()
            if inner.startswith("<"):
                end = inner.find(">")
                if end == -1:
                    return m.group(0)
                href, rest = inner[1:end], inner[end + 1 :]
            else:
                parts = inner.split(None, 1)
                href = parts[0]
                rest = f" {parts[1]}" if len(parts) > 1 else ""
            if not href or href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                return m.group(0)
            updated = transform_fn(label, href, rest)
            return updated if updated is not None else m.group(0)

        return link_re.sub(_repl, segment)

    out_lines: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in md_text.splitlines(keepends=True):
        stripped = line.lstrip()
        if not in_fence:
            m_fence = re.match(r"^(`{3,}|~{3,})", stripped)
            if m_fence:
                in_fence = True
                fence_char = m_fence.group(1)[0]
                fence_len = len(m_fence.group(1))
                out_lines.append(line)
                continue
        else:
            m_close = re.match(rf"^({re.escape(fence_char)}{{{fence_len},}})\s*$", stripped)
            if m_close:
                in_fence = False
                out_lines.append(line)
                continue
            out_lines.append(line)
            continue

        out_lines.append(_replace_segment(line))

    return "".join(out_lines)


def _rewrite_cross_folder_md_links(md_text: str, src_md: Path, folder_root: Path) -> str:
    """Rewrite Markdown links pointing outside a standalone target folder to the published portal URL."""
    folder_resolved = folder_root.resolve()
    root_resolved = ROOT_DIR.resolve()

    def _transform(label: str, href: str, rest: str) -> Optional[str]:
        frag = ""
        raw_path = href
        if "#" in href:
            raw_path, f = href.split("#", 1)
            frag = f"#{f}"
        path_part = urllib.parse.unquote(raw_path.strip())
        resolved = (src_md.parent / path_part).resolve()
        if not resolved.exists():
            return None
        try:
            resolved.relative_to(folder_resolved)
            return None
        except ValueError:
            pass
        try:
            resolved.relative_to(root_resolved)
        except ValueError:
            return None
        site_url = _resolved_path_to_site_url(resolved, frag)
        if not site_url:
            return None
        return f"[{label}]({site_url}{rest})"

    return _transform_markdown_links_outside_code(md_text, _transform)


def _strip_maintainer_blocks(md_text: str) -> str:
    """Remove maintainer-only HTML comment blocks from root README when building public web pages."""
    return re.sub(
        r"\n*<!--\s*maintainer-only-start\s*-->.*?<!--\s*maintainer-only-end\s*-->\s*",
        "\n",
        md_text,
        flags=re.S | re.I,
    )


def _rewrite_root_readme_links_for_pages(md_text: str) -> str:
    """Prefix links to DOC_INDEX.md and product suites in root README with `pages/`."""

    def _transform(label: str, href: str, rest: str) -> Optional[str]:
        if href.startswith(("pages/", "pdf/", "assets/", "/")):
            return None
        raw_path = href.split("#", 1)[0]
        unquoted = urllib.parse.unquote(raw_path.strip()).lstrip("./")
        first_seg = unquoted.split("/", 1)[0]
        if unquoted in {"DOC_INDEX.md", "PRODUCTS.md", "PDF_MANUALS.md"} or first_seg in TARGET_FOLDER_NAMES:
            cleaned = href[2:] if href.startswith("./") else href
            return f"[{label}](pages/{cleaned}{rest})"
        return None

    return _transform_markdown_links_outside_code(md_text, _transform)


def _rewrite_pages_root_backlinks(md_text: str, src_md: Path, pages_root: Path) -> str:
    """If any page under pages/ links directly to ROOT_DIR/README.md or DOC_INDEX.md, keep it valid inside pages/."""
    rel_dir = src_md.parent.relative_to(ROOT_DIR)
    depth_in_pages = 1 + len(rel_dir.parts)  # +1 for `pages/`

    def _transform(label: str, href: str, rest: str) -> Optional[str]:
        frag = ""
        raw_path = href
        if "#" in href:
            raw_path, f = href.split("#", 1)
            frag = f"#{f}"
        path_part = urllib.parse.unquote(raw_path.strip())
        if not path_part:
            return None
        resolved = (src_md.parent / path_part).resolve()
        if resolved == (ROOT_DIR / "README.md").resolve():
            prefix = "../" * depth_in_pages
            return f"[{label}]({prefix}index.md{frag}{rest})"
        if resolved == (ROOT_DIR / "DOC_INDEX.md").resolve():
            prefix = "../" * (depth_in_pages - 1)
            return f"[{label}]({prefix}DOC_INDEX.md{frag}{rest})"
        if resolved == (ROOT_DIR / "PRODUCTS.md").resolve():
            prefix = "../" * (depth_in_pages - 1)
            return f"[{label}]({prefix}PRODUCTS.md{frag}{rest})"
        if raw_path.startswith("pdf/") or raw_path.startswith("./pdf/"):
            cleaned_pdf = raw_path[2:] if raw_path.startswith("./") else raw_path
            prefix = "../" * depth_in_pages
            return f"[{label}]({prefix}{cleaned_pdf}{frag}{rest})"
        return None

    return _transform_markdown_links_outside_code(md_text, _transform)


def _inject_pdf_download_banner(md_text: str, spec: TargetSpec) -> str:
    """Insert a prominent MkDocs Material tip banner linking to the suite's downloadable PDF."""
    rel_parts = len(Path(spec.folder).parts)
    rel_to_pdf = "../" * (rel_parts + 1) + f"pdf/{spec.slug}.pdf"
    rel_to_all = "../" * rel_parts + "PDF_MANUALS.md"
    banner = (
        f"> [!TIP] Downloadable PDF Manual\n"
        f"> Prefer an offline printable manual? **[Download {spec.title} ({spec.slug}.pdf)]({rel_to_pdf})** "
        f"— or browse all manuals on the **[PDF Manuals]({rel_to_all})** page.\n"
    )
    lines = md_text.splitlines(keepends=True)
    for idx, line in enumerate(lines):
        if line.lstrip().startswith("# "):
            insert_at = idx + 1
            while insert_at < len(lines) and lines[insert_at].strip() == "":
                insert_at += 1
            before = "".join(lines[: idx + 1])
            after = "".join(lines[insert_at:])
            return f"{before}\n{banner}\n{after}"
    return f"{banner}\n{md_text}"


def convert_github_alerts_for_mkdocs(md_text: str) -> str:
    """Convert GitHub `> [!NOTE]` callouts into MkDocs Material `!!! note` blocks."""
    lines = md_text.splitlines()
    out: List[str] = []
    in_fence = False
    fence_marker = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        fence_m = re.match(r"^\s*(```+|~~~+)", line)
        if fence_m:
            marker = fence_m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
            out.append(line)
            i += 1
            continue

        if not in_fence:
            alert_m = re.match(r"^\s*>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", line, re.I)
            if alert_m:
                kind = alert_m.group(1).upper()
                mk_kind = ALERT_MAP[kind]
                extra_title = alert_m.group(2).strip()
                header = f'!!! {mk_kind} "{extra_title}"' if extra_title else f"!!! {mk_kind}"
                out.append(header)
                i += 1
                while i < len(lines) and re.match(r"^\s*>", lines[i]):
                    body_line = re.sub(r"^\s*>\s?", "", lines[i])
                    out.append(f"    {body_line}" if body_line else "")
                    i += 1
                continue

        out.append(line)
        i += 1
    return "\n".join(out) + ("\n" if md_text.endswith("\n") else "")


def convert_github_alerts_for_html(md_text: str) -> str:
    """Convert GitHub `> [!NOTE]` callouts into clean HTML div callout blocks for PDF."""
    lines = md_text.splitlines()
    out: List[str] = []
    in_fence = False
    fence_marker = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        fence_m = re.match(r"^\s*(```+|~~~+)", line)
        if fence_m:
            marker = fence_m.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
            out.append(line)
            i += 1
            continue

        if not in_fence:
            alert_m = re.match(r"^\s*>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", line, re.I)
            if alert_m:
                kind = alert_m.group(1).upper()
                label = alert_m.group(2).strip() or ALERT_LABELS[kind]
                body_lines: List[str] = []
                i += 1
                while i < len(lines) and re.match(r"^\s*>", lines[i]):
                    body_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                body_html = markdown.markdown(
                    "\n".join(body_lines),
                    extensions=["tables", "fenced_code", "sane_lists"],
                )
                out.append(
                    f'<div class="apex-callout apex-callout-{kind.lower()}">'
                    f'<div class="apex-callout-title">{html.escape(label)}</div>'
                    f'<div class="apex-callout-body">{body_html}</div>'
                    f"</div>"
                )
                out.append("")
                continue

        out.append(line)
        i += 1
    return "\n".join(out) + "\n"


def extract_title(md_path: Path) -> str:
    text = md_path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("# "):
            return s[2:].strip()
    return md_path.stem.replace("-", " ").replace("_", " ").title()


# ---------------------------------------------------------------------------
# Staging & MkDocs HTML compilation
# ---------------------------------------------------------------------------

def _copy_config_assets(dst_docs_dir: Path) -> None:
    if CONFIG_ASSETS_DIR.exists():
        shutil.copytree(CONFIG_ASSETS_DIR, dst_docs_dir / "assets", dirs_exist_ok=True)


def stage_tree(src_dirs: Sequence[Path], dst_docs_dir: Path, strip_prefix: Optional[Path] = None) -> None:
    if dst_docs_dir.exists():
        shutil.rmtree(dst_docs_dir)
    dst_docs_dir.mkdir(parents=True, exist_ok=True)
    _copy_config_assets(dst_docs_dir)

    def copy_item(src: Path, rel: Path) -> None:
        dst = dst_docs_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix.lower() == ".md":
            raw = src.read_text(encoding="utf-8", errors="replace")
            if strip_prefix is not None and strip_prefix != ROOT_DIR:
                raw = _rewrite_cross_folder_md_links(raw, src, strip_prefix)
            dst.write_text(convert_github_alerts_for_mkdocs(raw), encoding="utf-8")
        else:
            shutil.copy2(src, dst)

    for sdir in src_dirs:
        if sdir.is_file():
            rel = sdir.relative_to(ROOT_DIR) if strip_prefix is None else sdir.relative_to(strip_prefix)
            copy_item(sdir, rel)
            continue
        for root, dirs, files in os.walk(sdir):
            root_p = Path(root)
            dirs[:] = [d for d in sorted(dirs) if d not in SKIP_COPY_DIRS and not d.startswith(".")]
            for fn in sorted(files):
                if fn.startswith(("~$", ".")) or fn in SKIP_ROOT_FILES:
                    continue
                fp = root_p / fn
                if fp.suffix.lower() in SKIP_EXTS:
                    continue
                if root_p == ROOT_DIR and fn not in {"README.md", "DOC_INDEX.md", "PRODUCTS.md"}:
                    continue
                rel = fp.relative_to(strip_prefix or ROOT_DIR)
                copy_item(fp, rel)


def _transform_nav_for_pages(nav_items: List) -> List:
    new_nav: List = []
    for entry in nav_items:
        if isinstance(entry, dict):
            new_entry = {}
            for k, v in entry.items():
                if isinstance(v, str):
                    if v == "README.md":
                        new_entry[k] = "index.md"
                    elif v == "DOC_INDEX.md":
                        new_entry[k] = "pages/DOC_INDEX.md"
                    else:
                        new_entry[k] = f"pages/{v}"
                elif isinstance(v, list):
                    new_entry[k] = _transform_nav_for_pages(v)
                else:
                    new_entry[k] = v
            new_nav.append(new_entry)
            if entry.get("Index") == "DOC_INDEX.md":
                new_nav.append({"PDF Manuals": "pages/PDF_MANUALS.md"})
        elif isinstance(entry, str):
            if entry == "README.md":
                new_nav.append("index.md")
            elif entry == "DOC_INDEX.md":
                new_nav.append("pages/DOC_INDEX.md")
                new_nav.append({"PDF Manuals": "pages/PDF_MANUALS.md"})
            else:
                new_nav.append(f"pages/{entry}")
    return new_nav


def _build_pdf_manuals_markdown(pdf_dir: Path) -> str:
    rows: List[str] = []
    for spec in TARGETS.values():
        pdf_file = pdf_dir / f"{spec.slug}.pdf"
        if pdf_file.exists() and pdf_file.stat().st_size > 0:
            size_mb = f"{pdf_file.stat().st_size / (1024 * 1024):.1f} MB"
        else:
            size_mb = "Not built"
        folder_url = urllib.parse.quote(spec.folder) + "/README.md"
        rows.append(
            f"| **[{spec.title}]({folder_url})** | {spec.subtitle} | {size_mb} | "
            f"**[Download `{spec.slug}.pdf`](../pdf/{spec.slug}.pdf)** |"
        )

    table_body = "\n".join(rows)
    return (
        "# Downloadable PDF Manuals\n\n"
        "Every **APEX** product suite is compiled into a self-contained, printable PDF manual with a cover page, "
        "clickable Table of Contents, embedded diagrams, and page numbers for offline engineering use.\n\n"
        "| Product Suite | Coverage | Size | Download |\n"
        "| :--- | :--- | :--- | :--- |\n"
        f"{table_body}\n\n"
        "---\n\n"
        "See also the **[Overview](../index.md)** and full **[Index](DOC_INDEX.md)**.\n"
    )


def make_mkdocs_config(
    cfg_path: Path,
    docs_dir: Path,
    site_dir: Path,
    site_name: str,
    nav: Optional[List] = None,
    use_directory_urls: bool = False,
) -> None:
    base_cfg = yaml.unsafe_load((ROOT_DIR / "config" / "mkdocs.yml").read_text(encoding="utf-8"))
    base_cfg["site_name"] = site_name
    base_cfg["docs_dir"] = str(docs_dir.resolve())
    base_cfg["site_dir"] = str(site_dir.resolve())
    base_cfg["use_directory_urls"] = use_directory_urls
    base_cfg.pop("exclude_docs", None)
    if not use_directory_urls:
        base_cfg.pop("site_url", None)
    if nav is not None:
        base_cfg["nav"] = nav
    else:
        base_cfg.pop("nav", None)
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    cfg_path.write_text(yaml.dump(base_cfg, sort_keys=False, allow_unicode=True), encoding="utf-8")


def run_mkdocs_build(cfg_path: Path, strict: bool) -> None:
    cmd = [sys.executable, "-m", "mkdocs", "build", "-f", str(cfg_path), "--clean"]
    if strict:
        cmd.append("--strict")
    proc = subprocess.run(cmd, cwd=str(ROOT_DIR))
    if proc.returncode != 0:
        raise RuntimeError(f"MkDocs build failed ({proc.returncode}) for config {cfg_path}")


def patch_html_favicons(site_dir: Path) -> int:
    """Ensure every generated HTML page advertises the SVG favicon and root ICO fallback."""
    icon_re = re.compile(
        r'<link\s+rel="icon"\s+href="([^"]*)assets/images/apex-favicon\.svg"\s*/?>',
        re.IGNORECASE,
    )
    updated = 0
    for html_file in site_dir.rglob("*.html"):
        text = html_file.read_text(encoding="utf-8")

        def _repl(m: re.Match) -> str:
            prefix = m.group(1)
            return (
                f'<link rel="icon" type="image/svg+xml" href="{prefix}assets/images/apex-favicon.svg">\n'
                f'      <link rel="alternate icon" href="{prefix}favicon.ico">'
            )

        new_text, count = icon_re.subn(_repl, text)
        if count:
            html_file.write_text(new_text, encoding="utf-8")
            updated += 1
    return updated


def ensure_offline_index(out_dir: Path) -> None:
    """When use_directory_urls=False, MkDocs emits README.html; add index.html redirect if absent."""
    idx = out_dir / "index.html"
    readme_html = out_dir / "README.html"
    if not idx.exists() and readme_html.exists():
        idx.write_text(
            '<!DOCTYPE html><html><head><meta charset="utf-8">'
            '<meta http-equiv="refresh" content="0; url=README.html">'
            '<title>APEX Documentation</title></head>'
            '<body><p>Redirecting to <a href="README.html">README.html</a>...</p></body></html>\n',
            encoding="utf-8",
        )


def build_github_pages_site(pdf_dir: Path, strict: bool = True) -> None:
    """Compile the unified portal into GitHub Pages root files (`index.html`, `pages/`, `assets/`, `search/`)."""
    print("\n=== Building GitHub Pages site -> repository root ===")
    stage_root = ROOT_DIR / "build" / ".staging" / "ghpages"
    docs_dir = stage_root / "docs"
    out_dir = stage_root / "out"
    if stage_root.exists():
        shutil.rmtree(stage_root)
    docs_dir.mkdir(parents=True, exist_ok=True)

    # 1. Shared theme assets (with generated APEX favicon.png)
    _copy_config_assets(docs_dir)

    # 2. Placeholder PDFs in staging so `mkdocs build --strict` validates every PDF download link
    staged_pdf_dir = docs_dir / "pdf"
    staged_pdf_dir.mkdir(parents=True, exist_ok=True)
    for spec in TARGETS.values():
        (staged_pdf_dir / f"{spec.slug}.pdf").write_bytes(b"")

    # 3. Root landing page (`README.md` -> `docs/index.md` -> `index.html`)
    root_readme = ROOT_DIR / "README.md"
    root_raw = root_readme.read_text(encoding="utf-8", errors="replace")
    root_clean = _strip_maintainer_blocks(root_raw)
    root_clean = _rewrite_root_readme_links_for_pages(root_clean)
    (docs_dir / "index.md").write_text(convert_github_alerts_for_mkdocs(root_clean), encoding="utf-8")

    # 4. Pages directory (`PRODUCTS.md`, `DOC_INDEX.md`, `PDF_MANUALS.md`, and all product folders)
    pages_dir = docs_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    products_src = ROOT_DIR / "PRODUCTS.md"
    if products_src.exists():
        products_raw = products_src.read_text(encoding="utf-8", errors="replace")
        products_raw = _rewrite_pages_root_backlinks(products_raw, products_src, pages_dir)
        (pages_dir / "PRODUCTS.md").write_text(convert_github_alerts_for_mkdocs(products_raw), encoding="utf-8")

    doc_index_raw = (ROOT_DIR / "DOC_INDEX.md").read_text(encoding="utf-8", errors="replace")
    (pages_dir / "DOC_INDEX.md").write_text(convert_github_alerts_for_mkdocs(doc_index_raw), encoding="utf-8")
    (pages_dir / "PDF_MANUALS.md").write_text(_build_pdf_manuals_markdown(pdf_dir), encoding="utf-8")

    for spec in TARGETS.values():
        src_folder = ROOT_DIR / spec.folder
        if not src_folder.exists():
            raise FileNotFoundError(f"Source folder does not exist: {src_folder}")
        folder_readme = (src_folder / "README.md").resolve()
        for root, dirs, files in os.walk(src_folder):
            root_p = Path(root)
            dirs[:] = [d for d in sorted(dirs) if d not in SKIP_COPY_DIRS and not d.startswith(".")]
            for fn in sorted(files):
                if fn.startswith(("~$", ".")) or fn in SKIP_ROOT_FILES:
                    continue
                fp = root_p / fn
                if fp.suffix.lower() in SKIP_EXTS:
                    continue
                rel = fp.relative_to(ROOT_DIR)
                dst = pages_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if fp.suffix.lower() == ".md":
                    raw = fp.read_text(encoding="utf-8", errors="replace")
                    if fp.resolve() == folder_readme:
                        raw = _inject_pdf_download_banner(raw, spec)
                    raw = _rewrite_pages_root_backlinks(raw, fp, pages_dir)
                    dst.write_text(convert_github_alerts_for_mkdocs(raw), encoding="utf-8")
                else:
                    shutil.copy2(fp, dst)

    # 5. Generate staged MkDocs config and compile
    base_cfg = yaml.unsafe_load((ROOT_DIR / "config" / "mkdocs.yml").read_text(encoding="utf-8"))
    nav = _transform_nav_for_pages(base_cfg.get("nav", []))
    cfg_path = stage_root / "mkdocs.yml"
    make_mkdocs_config(cfg_path, docs_dir, out_dir, "APEX Documentation", nav=nav, use_directory_urls=False)
    run_mkdocs_build(cfg_path, strict=strict)

    # 6. Post-process favicons across all generated HTML pages
    patched = patch_html_favicons(out_dir)
    print(f"  [OK] Updated favicon links across {patched} HTML files")

    # 7. Publish generated web assets to repository root (preserving `CNAME` and real `pdf/*.pdf`)
    for folder_name in ("pages", "assets", "search"):
        src_sub = out_dir / folder_name
        dst_sub = ROOT_DIR / folder_name
        if dst_sub.exists():
            shutil.rmtree(dst_sub)
        if src_sub.exists():
            shutil.copytree(src_sub, dst_sub)

    for root_file in ("index.html", "404.html", "sitemap.xml", "sitemap.xml.gz"):
        src_f = out_dir / root_file
        if src_f.exists():
            shutil.copy2(src_f, ROOT_DIR / root_file)

    nojekyll = ROOT_DIR / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_bytes(b"")

    print(f"  [OK] Published GitHub Pages root at {ROOT_DIR}")


def build_folder_html(spec: TargetSpec, output_dir: Path, strict: bool) -> Path:
    print(f"\n=== Building standalone HTML for {spec.key} -> {output_dir / 'html' / spec.slug} ===")
    src_folder = ROOT_DIR / spec.folder
    if not src_folder.exists():
        raise FileNotFoundError(f"Source folder does not exist: {src_folder}")

    stage_root = ROOT_DIR / "build" / ".staging" / f"html-{spec.slug}"
    docs_dir = stage_root / "docs"
    html_dir = output_dir / "html" / spec.slug
    stage_tree([src_folder], docs_dir, strip_prefix=src_folder)

    cfg_path = stage_root / "mkdocs.yml"
    make_mkdocs_config(cfg_path, docs_dir, html_dir, spec.title, nav=None, use_directory_urls=False)
    run_mkdocs_build(cfg_path, strict=strict)
    ensure_offline_index(html_dir)
    patch_html_favicons(html_dir)
    print(f"  [OK] Built standalone HTML at {html_dir}")
    return html_dir


# ---------------------------------------------------------------------------
# Headless Browser Utilities: Favicons & PDF compilation
# ---------------------------------------------------------------------------

def svg_data_uri(svg_path: Path) -> str:
    if not svg_path.exists():
        return ""
    encoded = base64.b64encode(svg_path.read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def launch_browser_for_pdf(playwright_obj):
    edge_win = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    edge_win64 = Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")
    try:
        return playwright_obj.chromium.launch(headless=True)
    except Exception:
        for exe in (edge_win, edge_win64):
            if exe.exists():
                return playwright_obj.chromium.launch(executable_path=str(exe), headless=True)
        return playwright_obj.chromium.launch(channel="msedge", headless=True)


def _pack_ico(png_entries: Sequence[Tuple[int, bytes]]) -> bytes:
    """Pack PNG images into a standard multi-resolution ICO binary."""
    count = len(png_entries)
    header = struct.pack("<HHH", 0, 1, count)
    offset = 6 + 16 * count
    dir_records: List[bytes] = []
    payloads: List[bytes] = []
    for size, png_bytes in png_entries:
        dim = 0 if size >= 256 else size
        dir_records.append(struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(png_bytes), offset))
        payloads.append(png_bytes)
        offset += len(png_bytes)
    return header + b"".join(dir_records) + b"".join(payloads)


def build_favicons(browser=None) -> None:
    """Render `apex-favicon.svg` to multi-size `favicon.ico` and `config/assets/images/favicon.png`."""
    svg_path = CONFIG_ASSETS_DIR / "images" / "apex-favicon.svg"
    if not svg_path.exists():
        raise FileNotFoundError(f"Missing favicon SVG: {svg_path}")

    svg_uri = svg_data_uri(svg_path)
    html_doc = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        "html,body{margin:0;padding:0;background:transparent;overflow:hidden;}"
        "#icon{display:block;width:64px;height:64px;}"
        "</style></head><body>"
        f'<img id="icon" src="{svg_uri}" alt="APEX">'
        "</body></html>"
    )

    def _render_with_browser(br) -> None:
        context = br.new_context(viewport={"width": 256, "height": 256}, device_scale_factor=1)
        try:
            page = context.new_page()
            page.set_content(html_doc, wait_until="load")
            rendered: Dict[int, bytes] = {}
            icon = page.locator("#icon")
            for sz in (16, 32, 48, 64):
                page.evaluate(
                    f"const el = document.getElementById('icon'); el.style.width='{sz}px'; el.style.height='{sz}px';"
                )
                rendered[sz] = icon.screenshot(type="png", omit_background=True)
        finally:
            context.close()

        png_dst = CONFIG_ASSETS_DIR / "images" / "favicon.png"
        png_dst.write_bytes(rendered[64])
        ico_dst = ROOT_DIR / "favicon.ico"
        ico_bytes = _pack_ico([(16, rendered[16]), (32, rendered[32]), (48, rendered[48])])
        ico_dst.write_bytes(ico_bytes)
        print(f"  [OK] Generated favicons: {ico_dst.name} ({len(ico_bytes):,} bytes) & {png_dst.name}")

    print("\n=== Generating APEX Favicons ===")
    if browser is not None:
        _render_with_browser(browser)
        return

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        br = launch_browser_for_pdf(p)
        try:
            _render_with_browser(br)
        finally:
            br.close()


def discover_ordered_markdown(folder: Path) -> List[Path]:
    """Order README.md first, then follow README link order, then remaining files naturally."""
    all_mds = sorted(
        (p.resolve() for p in folder.rglob("*.md") if not any(part in SKIP_COPY_DIRS for part in p.relative_to(folder).parts)),
        key=lambda p: (len(p.relative_to(folder).parts), str(p).lower()),
    )
    all_set = set(all_mds)
    ordered: List[Path] = []
    visited: set[Path] = set()

    def walk_links(md_path: Path) -> None:
        if md_path in visited or md_path not in all_set:
            return
        visited.add(md_path)
        ordered.append(md_path)
        txt = md_path.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", txt):
            raw_t = urllib.parse.unquote(m.group(1).split("#")[0].strip())
            if not raw_t or raw_t.startswith(("http://", "https://", "mailto:", "#")):
                continue
            cand = (md_path.parent / raw_t).resolve()
            if cand.is_dir():
                cand = (cand / "README.md").resolve()
            if cand in all_set and cand not in visited:
                walk_links(cand)

    root_readme = (folder / "README.md").resolve()
    if root_readme in all_set:
        walk_links(root_readme)

    for p in all_mds:
        if p not in visited:
            walk_links(p)
    return ordered


def _md_anchor_id(src_folder: Path, md_path: Path) -> str:
    rel = md_path.relative_to(src_folder).as_posix()
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", rel[:-3]).strip("-").lower()
    return f"doc-{slug}"


def rewrite_links_and_images_for_pdf(
    html_body: str,
    md_path: Path,
    src_folder: Path,
    doc_id_map: Dict[Path, str],
) -> str:
    def repl_img(m: re.Match) -> str:
        pre, src_val, post = m.group(1), m.group(2), m.group(3)
        raw = urllib.parse.unquote(src_val.split("#")[0].strip())
        if raw.startswith(("http://", "https://", "data:", "file://")):
            return m.group(0)
        resolved = (md_path.parent / raw).resolve()
        if resolved.exists():
            return f"{pre}{resolved.as_uri()}{post}"
        return m.group(0)

    def repl_href(m: re.Match) -> str:
        pre, href_val, post = m.group(1), m.group(2), m.group(3)
        if href_val.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        frag = ""
        raw_path = href_val
        if "#" in href_val:
            raw_path, f = href_val.split("#", 1)
            frag = f"#{f}"
        path_part = urllib.parse.unquote(raw_path.strip())
        resolved = (md_path.parent / path_part).resolve()
        if resolved.is_dir():
            resolved = (resolved / "README.md").resolve()
        if resolved in doc_id_map:
            return f"{pre}#{doc_id_map[resolved]}{post}"
        site_url = _resolved_path_to_site_url(resolved, frag)
        if site_url:
            return f"{pre}{site_url}{post}"
        return m.group(0)

    html_body = re.sub(r'(<img\b[^>]*\bsrc=")([^"]+)(")', repl_img, html_body, flags=re.I)
    html_body = re.sub(r'(<a\b[^>]*\bhref=")([^"]+)(")', repl_href, html_body, flags=re.I)
    return html_body


def promote_mermaid_blocks_for_pdf(html_body: str) -> str:
    return re.sub(
        r'<pre><code class="language-mermaid">(.*?)</code></pre>',
        r'<div class="mermaid-diagram"><pre class="mermaid">\1</pre></div>',
        html_body,
        flags=re.S,
    )


def assemble_book_html(spec: TargetSpec, src_folder: Path, work_dir: Path) -> Path:
    ordered_mds = discover_ordered_markdown(src_folder)
    doc_id_map = {p: _md_anchor_id(src_folder, p) for p in ordered_mds}

    toc_entries: List[str] = []
    sections_html: List[str] = []

    md_converter = markdown.Markdown(
        extensions=[
            "tables",
            "fenced_code",
            "def_list",
            "footnotes",
            "attr_list",
            "sane_lists",
            "pymdownx.arithmatex",
        ],
        extension_configs={"pymdownx.arithmatex": {"generic": True}},
    )

    for idx, md_path in enumerate(ordered_mds):
        rel_posix = md_path.relative_to(src_folder).as_posix()
        doc_title = extract_title(md_path)
        anchor_id = doc_id_map[md_path]
        depth = len(md_path.relative_to(src_folder).parts) - 1
        toc_cls = "toc-top" if depth == 0 else "toc-sub"
        toc_entries.append(
            f'<li class="{toc_cls}"><a href="#{anchor_id}">{html.escape(doc_title)}</a> '
            f'<span class="toc-path">{html.escape(rel_posix)}</span></li>'
        )

        raw_md = md_path.read_text(encoding="utf-8", errors="replace")
        prep_md = convert_github_alerts_for_html(raw_md)
        md_converter.reset()
        rendered = md_converter.convert(prep_md)
        rendered = promote_mermaid_blocks_for_pdf(rendered)
        rendered = rewrite_links_and_images_for_pdf(rendered, md_path, src_folder, doc_id_map)

        page_break = "page-break-before: always;" if idx > 0 else ""
        sections_html.append(
            f'<section id="{anchor_id}" class="doc-section" style="{page_break}">'
            f'<div class="doc-breadcrumb">{html.escape(spec.key)} / {html.escape(rel_posix)}</div>'
            f"{rendered}"
            f"</section>"
        )

    today = dt.date.today().isoformat()
    mermaid_js_uri = (CONFIG_ASSETS_DIR / "javascripts" / "mermaid.min.js").resolve().as_uri()
    logo_dark_uri = svg_data_uri(CONFIG_ASSETS_DIR / "images" / "apex-logo-dark.svg")
    logo_img_html = f'<img class="cover-logo" src="{logo_dark_uri}" alt="APEX">' if logo_dark_uri else ""

    book_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(spec.title)}</title>
<script src="{mermaid_js_uri}"></script>
<style>
  @page {{
    size: Letter;
    margin: 0.78in 0.7in 0.78in 0.7in;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.5;
    color: #1e293b;
    margin: 0;
  }}
  .cover-page {{
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 9.2in;
  }}
  .cover-hero {{
    background: linear-gradient(135deg, #151515 0%, #092c48 100%);
    color: #f5f5f5;
    padding: 0.55in 0.5in 0.6in 0.5in;
    border-radius: 8px;
    border-bottom: 6px solid #4488f7;
  }}
  .cover-logo {{
    max-width: 240px;
    height: auto;
    border: none;
    margin: 0 0 24px 0;
    display: block;
  }}
  .cover-kicker {{
    font-size: 10.5pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #4488f7;
    margin-bottom: 10px;
  }}
  .cover-title {{
    font-size: 25pt;
    font-weight: 800;
    color: #f5f5f5;
    border: none;
    padding: 0;
    margin: 0 0 12px 0;
    line-height: 1.18;
  }}
  .cover-subtitle {{
    font-size: 12.5pt;
    color: #cbd5e1;
    margin: 0;
    line-height: 1.45;
  }}
  .cover-meta {{
    border-top: 2px solid #092c48;
    padding-top: 14px;
    font-size: 9.5pt;
    color: #475569;
  }}
  .toc-page {{
    page-break-after: always;
  }}
  .toc-page h2 {{
    color: #092c48;
    border-bottom: 2px solid #4488f7;
    padding-bottom: 6px;
  }}
  .toc-list {{
    list-style: none;
    padding-left: 0;
  }}
  .toc-list li {{
    margin: 5px 0;
    display: flex;
    justify-content: space-between;
    border-bottom: 1px dotted #e2e8f0;
    padding-bottom: 2px;
  }}
  .toc-list li.toc-top {{
    font-weight: 600;
    margin-top: 9px;
  }}
  .toc-list li.toc-sub {{
    padding-left: 16px;
  }}
  .toc-list a {{
    color: #0060ac;
    text-decoration: none;
  }}
  .toc-path {{
    font-family: Consolas, monospace;
    font-size: 8pt;
    color: #64748b;
  }}
  .doc-breadcrumb {{
    font-size: 8pt;
    font-family: Consolas, monospace;
    color: #64748b;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 3px;
    margin-bottom: 10px;
  }}
  h1 {{ font-size: 18pt; color: #092c48; border-bottom: 2px solid #4488f7; padding-bottom: 4px; margin-top: 0; }}
  h2 {{ font-size: 13.5pt; color: #0060ac; margin-top: 1.3em; page-break-after: avoid; }}
  h3 {{ font-size: 11.5pt; color: #092c48; margin-top: 1.1em; page-break-after: avoid; }}
  p, li {{ orphans: 3; widows: 3; }}
  a {{ color: #0060ac; }}
  code {{
    font-family: Consolas, "Courier New", monospace;
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 8.8pt;
  }}
  pre {{
    background: #151515;
    color: #f5f5f5;
    padding: 10px 12px;
    border-radius: 5px;
    font-size: 8.3pt;
    line-height: 1.4;
    white-space: pre-wrap;
    word-break: break-word;
    page-break-inside: avoid;
  }}
  pre code {{
    background: transparent;
    color: inherit;
    padding: 0;
  }}
  pre.mermaid {{
    background: #f8fafc;
    color: #1e293b;
    border: 1px solid #cbd5e1;
    padding: 12px;
    border-radius: 6px;
  }}
  .mermaid-diagram {{
    margin: 14px 0;
    text-align: center;
    page-break-inside: avoid;
  }}
  .mermaid-diagram svg {{
    max-width: 100% !important;
    height: auto !important;
    max-height: 7.2in;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 5px 7px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: #092c48;
    color: #f5f5f5;
    font-weight: 700;
  }}
  img {{
    max-width: 100%;
    max-height: 7.2in;
    height: auto;
    display: block;
    margin: 10px auto;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    page-break-inside: avoid;
  }}
  .doc-section img[src$="apex-logo-dark.svg"],
  .doc-section img[src$="dxplus-logo-dark.svg"] {{
    background: #151515;
    padding: 10px 16px;
    border: 1px solid #092c48;
    max-width: 280px;
  }}
  blockquote {{
    border-left: 4px solid #94a3b8;
    margin: 10px 0;
    padding: 4px 12px;
    color: #334155;
    background: #f8fafc;
  }}
  .apex-callout {{
    border-left: 4px solid #4488f7;
    background: #f8fafc;
    padding: 8px 12px;
    margin: 12px 0;
    border-radius: 0 4px 4px 0;
    page-break-inside: avoid;
  }}
  .apex-callout-title {{
    font-weight: 700;
    color: #092c48;
    margin-bottom: 4px;
  }}
  .apex-callout-warning, .apex-callout-caution {{
    border-left-color: #d97706;
    background: #fffbeb;
  }}
  .apex-callout-warning .apex-callout-title, .apex-callout-caution .apex-callout-title {{
    color: #92400e;
  }}
  .apex-callout-tip {{
    border-left-color: #059669;
    background: #ecfdf5;
  }}
</style>
</head>
<body>
  <div class="cover-page">
    <div class="cover-hero">
      {logo_img_html}
      <div class="cover-kicker">APEX Testing Technologies</div>
      <h1 class="cover-title">{html.escape(spec.title)}</h1>
      <p class="cover-subtitle">{html.escape(spec.subtitle)}</p>
    </div>
    <div class="cover-meta">
      <strong>Repository:</strong> ApexDocs ({html.escape(spec.folder)}/)<br>
      <strong>Generated:</strong> {today}<br>
      <strong>Sections Compiled:</strong> {len(ordered_mds)} documents
    </div>
  </div>
  <div class="toc-page">
    <h2>Table of Contents</h2>
    <ul class="toc-list">
      {''.join(toc_entries)}
    </ul>
  </div>
  {''.join(sections_html)}
<script>
window.__mermaidErrors = [];
(async () => {{
  try {{
    mermaid.initialize({{
      startOnLoad: false,
      securityLevel: "loose",
      theme: "base",
      themeVariables: {{
        primaryColor: "#e8f1fe",
        primaryTextColor: "#092c48",
        primaryBorderColor: "#4488f7",
        lineColor: "#092c48",
        secondaryColor: "#f1f5f9",
        tertiaryColor: "#ffffff",
        fontFamily: "Segoe UI, Roboto, Arial, sans-serif"
      }}
    }});
    const nodes = document.querySelectorAll("pre.mermaid");
    for (const node of nodes) {{
      try {{
        await mermaid.run({{ nodes: [node] }});
      }} catch (err) {{
        window.__mermaidErrors.push(String(err));
      }}
    }}
  }} catch (err) {{
    window.__mermaidErrors.push(String(err));
  }} finally {{
    window.__mermaidDone = true;
  }}
}})();
</script>
</body>
</html>
"""
    work_dir.mkdir(parents=True, exist_ok=True)
    html_file = work_dir / f"{spec.slug}.print.html"
    html_file.write_text(book_html, encoding="utf-8")
    return html_file


def build_pdfs(specs: Sequence[TargetSpec], pdf_dir: Path, browser=None) -> List[Path]:
    pdf_dir.mkdir(parents=True, exist_ok=True)
    work_dir = ROOT_DIR / "build" / ".staging" / "pdf-html"
    produced: List[Path] = []
    logo_light_uri = svg_data_uri(CONFIG_ASSETS_DIR / "images" / "apex-logo-light.svg")
    hdr_logo = (
        f'<img src="{logo_light_uri}" style="height:14px;width:auto;vertical-align:middle;margin-right:8px;" />'
        if logo_light_uri
        else ""
    )

    def _compile_with_browser(br) -> None:
        page = br.new_page()
        try:
            for spec in specs:
                print(f"\n=== Compiling PDF for {spec.key} -> pdf/{spec.slug}.pdf ===")
                src_folder = ROOT_DIR / spec.folder
                book_html = assemble_book_html(spec, src_folder, work_dir)
                out_pdf = pdf_dir / f"{spec.slug}.pdf"
                page.goto(book_html.as_uri(), wait_until="load")
                page.wait_for_function("window.__mermaidDone === true", timeout=60000)
                m_errs = page.evaluate("window.__mermaidErrors")
                if m_errs:
                    raise RuntimeError(f"Mermaid rendering errors in {spec.key} PDF: {m_errs}")
                page.pdf(
                    path=str(out_pdf),
                    format="Letter",
                    print_background=True,
                    display_header_footer=True,
                    header_template=(
                        f'<div style="font-size:7.5pt;color:#64748b;width:100%;padding:0 0.7in;'
                        f'display:flex;justify-content:space-between;align-items:center;">'
                        f'<span style="display:flex;align-items:center;">{hdr_logo}<span>APEX Documentation</span></span>'
                        f'<span>{html.escape(spec.title)}</span></div>'
                    ),
                    footer_template=(
                        '<div style="font-size:7.5pt;color:#64748b;width:100%;padding:0 0.7in;'
                        'display:flex;justify-content:space-between;">'
                        '<span>docs.apexturbine.com</span>'
                        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'
                    ),
                )
                print(f"  [OK] Built PDF {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
                produced.append(out_pdf)
        finally:
            page.close()

    if browser is not None:
        _compile_with_browser(browser)
        return produced

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        br = launch_browser_for_pdf(p)
        try:
            _compile_with_browser(br)
        finally:
            br.close()
    return produced


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------

def resolve_targets(raw_targets: Sequence[str]) -> List[TargetSpec]:
    tokens: List[str] = []
    for item in raw_targets:
        tokens.extend(t.strip() for t in item.split(",") if t.strip())
    if not tokens:
        return list(TARGETS.values())

    specs: List[TargetSpec] = []
    lookup = {k.lower(): v for k, v in TARGETS.items()}
    lookup["dx-plus"] = TARGETS["DX+"]
    lookup["custom-development"] = TARGETS["Custom Development"]
    lookup["license-manager"] = TARGETS["License Manager"]
    lookup["release-policies"] = TARGETS["Release Policies"]

    for tok in tokens:
        tl = tok.lower()
        if tl == "all":
            specs = list(TARGETS.values())
        elif tl in lookup:
            spec = lookup[tl]
            if spec not in specs:
                specs.append(spec)
        else:
            valid = ", ".join(["all"] + list(TARGETS.keys()))
            raise SystemExit(f"Unknown --target '{tok}'. Valid options: {valid}")
    return specs


def main() -> int:
    parser = argparse.ArgumentParser(description="Build APEX PDF manuals and GitHub Pages HTML site.")
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="Target suite(s) for --pdf-only or --standalone-html: all, DS, DX, GageMap, DX+, Custom Development, License Manager, Release Policies.",
    )
    parser.add_argument(
        "--skip-pdf",
        action="store_true",
        help="Skip PDF compilation and rebuild the GitHub Pages HTML site using existing pdf/*.pdf files.",
    )
    parser.add_argument(
        "--pdf-only",
        action="store_true",
        help="Compile only PDF manuals into pdf/ without rebuilding the GitHub Pages HTML site.",
    )
    parser.add_argument(
        "--standalone-html",
        action="store_true",
        help="Also export offline per-folder HTML bundles into --output (default: dist/html/).",
    )
    parser.add_argument(
        "--output",
        default="dist",
        help="Output root for --standalone-html bundles (default: dist).",
    )
    parser.add_argument(
        "--no-strict",
        action="store_true",
        help="Disable MkDocs --strict link validation (strict validation is enabled by default).",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove build/ staging directory before and after building.",
    )
    args = parser.parse_args()

    if args.skip_pdf and args.pdf_only:
        raise SystemExit("Cannot combine --skip-pdf and --pdf-only.")

    strict = not args.no_strict
    pdf_dir = ROOT_DIR / "pdf"
    specs = resolve_targets(args.target)

    if args.clean:
        build_dir = ROOT_DIR / "build"
        if build_dir.exists():
            shutil.rmtree(build_dir)

    if args.pdf_only:
        build_pdfs(specs, pdf_dir)
    else:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = launch_browser_for_pdf(p)
            try:
                build_favicons(browser=browser)
                if not args.skip_pdf:
                    if len(specs) == len(TARGETS) and pdf_dir.exists():
                        valid_names = {f"{s.slug}.pdf" for s in specs}
                        for existing in pdf_dir.glob("*.pdf"):
                            if existing.name not in valid_names:
                                existing.unlink()
                    build_pdfs(specs, pdf_dir, browser=browser)
            finally:
                browser.close()

        build_github_pages_site(pdf_dir=pdf_dir, strict=strict)

    if args.standalone_html:
        output_dir = Path(args.output)
        if not output_dir.is_absolute():
            output_dir = (ROOT_DIR / output_dir).resolve()
        for spec in specs:
            build_folder_html(spec, output_dir, strict=strict)

    if args.clean:
        build_dir = ROOT_DIR / "build"
        if build_dir.exists():
            shutil.rmtree(build_dir)

    print("\nBuild complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
