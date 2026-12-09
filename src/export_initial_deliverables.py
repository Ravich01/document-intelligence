#!/usr/bin/env python3
"""Export draftbase Markdown deliverables to initialdeliverables HTML and PDF."""

import html as html_lib
import json
import re
import sys
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import markdown


REPO = Path(__file__).resolve().parent.parent
DRAFTBASE = REPO / "02-draftbase"
SAMPLES = REPO / "01-samples"
OUT = REPO / "03-initialdeliverables"

sys.path.insert(0, str(REPO / "src"))

from grammar_reports import propagate_to_initialdeliverables  # noqa: E402
from feed_layout import input_name, module_of_draft_dir  # noqa: E402
from pmm_transform import PMM_TYPES  # noqa: E402

APPROVAL_MARKER = re.compile(
    r"(?im)^\s*(?:<!--\s*)?approved\s*=\s*true(?:\s*-->)?\s*$"
)

MODULE_BY_NAME = (
    ("customer-support", "02-initial-customer-support"),
    ("support", "02-initial-customer-support"),
    ("finance", "05-initial-finance"),
    ("supply-chain", "03-initial-supply-chain"),
    ("supply_chain", "03-initial-supply-chain"),
    ("retail", "04-initial-retail-pos-sync"),
    ("admin", "06-initial-admin-center"),
)

MODULE_FOLDER_BY_SLUG = {
    "general": "01-initial-general-northwind-app",
    "customer-support": "02-initial-customer-support",
    "supply-chain": "03-initial-supply-chain",
    "retail": "04-initial-retail-pos-sync",
    "finance": "05-initial-finance",
    "admin": "06-initial-admin-center",
}

CSS = """
/* Theme matched to the release-notes HTML (outputs/html/rnitems.html) */
* { box-sizing: border-box; }
body {
  margin: 0; padding: 40px 20px; min-height: 100vh;
  font-family: Segoe UI, Arial, sans-serif; background: #f3f5f9; color: #1d2433;
}
main, .page { max-width: 880px; margin: 0 auto; }
h1 { margin: 0 0 8px; font-size: 1.9em; color: #1d2433; }
p.sub { margin: 0 0 32px; color: #5b6478; }
h2 { margin: 36px 0 16px; font-size: 1.4em; color: #1565c0; }
h3 { margin: 0 0 12px; font-size: 1.2em; color: #1d2433; }
.card, article {
  position: relative; background: #fff; border-radius: 18px; padding: 28px; margin: 0 0 24px;
  border-top: 8px solid #1565c0;
  box-shadow: 0 2px 6px rgba(20,30,50,.08), 0 10px 28px rgba(20,30,50,.08);
}
p, li { line-height: 1.5; color: #4a5268; }
a { color: #1565c0; font-weight: 600; }
table { border-collapse: collapse; width: 100%; margin: 12px 0; }
th, td { border: 1px solid #d9dee8; padding: 8px; text-align: left; }
th { background: #f3f5f9; color: #1d2433; }
code { background: #eef1f6; padding: 1px 4px; border-radius: 4px; }
hr { border: 0; border-top: 1px solid #d9dee8; margin: 32px 0; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 20px; margin: 0 0 16px; }
.tile {
  position: relative; aspect-ratio: 1 / 1; display: flex; flex-direction: column; justify-content: space-between;
  padding: 20px; border-radius: 18px; background: #fff; text-decoration: none; color: inherit; overflow: hidden;
  border-top: 8px solid var(--accent, #1565c0);
  box-shadow: 0 2px 6px rgba(20,30,50,.08), 0 10px 28px rgba(20,30,50,.08);
  transition: transform .15s ease, box-shadow .15s ease;
}
.tile:hover, .tile:focus-visible { transform: translateY(-4px); box-shadow: 0 4px 10px rgba(20,30,50,.12), 0 18px 36px rgba(20,30,50,.14); }
.tile .label { font-size: 1.1em; font-weight: 700; color: var(--accent, #1565c0); word-break: break-word; }
.tile .desc { font-size: .9em; color: #4a5268; }
.tile .open { font-weight: 600; color: var(--accent, #1565c0); }
@media (max-width: 560px) { body { padding: 20px 12px; } article { padding: 20px; } }
@page { size: A4; margin: 18mm; }
"""


def safe_name(name: str) -> str:
    name = "".join(ch.lower() if ch.isalnum() else "-" for ch in name)
    return "-".join(filter(None, name.split("-")))


def module_folder(area: str, name: str) -> str:
    lowered = name.lower()
    if area == "PMM" and lowered in {
        "01-positioning-messaging-house",
        "02-buyers-guide",
        "03-sales-datasheet",
        "04-competitive-battlecard",
        "05-launch-brief",
        "gtm-plan",
        "markstyleguide",
    }:
        return "01-initial-general-northwind-app"
    if lowered in {"general-kb-inputs", "consolidcomplete", "consolreview", "consoliddraft", "consolismefeedback"}:
        return "01-initial-general-northwind-app"
    for keyword, folder in MODULE_BY_NAME:
        if keyword in lowered:
            return folder
    return "01-initial-general-northwind-app"


def render_body(text: str) -> str:
    return markdown.markdown(text, extensions=["tables", "fenced_code"])


def write_formats(source: Path, destination: Path, title: str) -> Path:
    """Write the per-document HTML. Deliverables are HTML only."""
    destination.mkdir(parents=True, exist_ok=True)
    stem = safe_name(title)
    html_text = (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        f"<title>{title}</title><style>{CSS}</style></head><body>"
        f"<main class=\"page\">{render_body(source.read_text(encoding='utf-8'))}</main></body></html>"
    )
    html_path = destination / f"initial-{stem}.html"
    html_path.write_text(html_text, encoding="utf-8")
    return html_path


ACCENTS = ("#2e7d32", "#ef6c00", "#1565c0", "#6a1b9a", "#00838f", "#ad1457")


def render_tile_page(title: str, subtitle: str, tiles: list[tuple[str, str, str]], accent_key: list[str]) -> str:
    """Square link tiles (same card style as the release-notes index). tiles: (label, href, desc)."""
    cards = []
    for label, href, desc in tiles:
        accent = ACCENTS[accent_key.index(desc) % len(ACCENTS)]
        cards.append(
            f'<a class="tile" href="{html_lib.escape(href)}" style="--accent: {accent}">'
            f'<span class="label">{html_lib.escape(label)}</span>'
            f'<span class="desc">{html_lib.escape(desc)}</span>'
            f'<span class="open">Open &rarr;</span></a>'
        )
    return (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        f"<title>{html_lib.escape(title)}</title><style>{CSS}</style></head><body>"
        f"<main class=\"page\"><h1>{html_lib.escape(title)}</h1>"
        f"<p class=\"sub\">{html_lib.escape(subtitle)}</p>"
        f"<div class=\"grid\">{''.join(cards)}</div></main></body></html>"
    )


def write_indexes() -> None:
    """Square-tile index pages: one per module folder, one per area, and one at the top of 03-initialdeliverables/."""
    top_tiles = []
    for area in ("KB", "PMM"):
        area_dir = OUT / area
        if not area_dir.is_dir():
            continue
        module_dirs = sorted(d for d in area_dir.iterdir() if d.is_dir())
        area_label = "Knowledge Base" if area == "KB" else "Product Marketing"
        area_tiles = []
        for module_dir in module_dirs:
            docs = sorted(f for f in module_dir.glob("*.html") if f.name != "index.html")
            if not docs:
                continue
            doc_tiles = [(f.stem.replace("initial-", "", 1), urllib.parse.quote(f.name), module_dir.name) for f in docs]
            module_html = render_tile_page(
                f"{area_label}: {module_dir.name}",
                "Approved documents in this module.",
                doc_tiles,
                [module_dir.name],
            )
            (module_dir / "index.html").write_text(module_html, encoding="utf-8")
            area_tiles.append((module_dir.name, urllib.parse.quote(f"{module_dir.name}/index.html"), area))
        consolidated = area_dir / f"{area.lower()}-consolidated.html"
        if consolidated.exists():
            area_tiles.insert(0, (f"All {area_label} documents", urllib.parse.quote(consolidated.name), area))
        if area_tiles:
            (area_dir / "index.html").write_text(
                render_tile_page(f"Northwind App {area_label}", "Choose a module or the full consolidated view.",
                                 area_tiles, [area]),
                encoding="utf-8",
            )
            top_tiles.append((f"{area_label}", urllib.parse.quote(f"{area}/index.html"), "Area"))
    if top_tiles:
        (OUT / "index.html").write_text(
            render_tile_page("Northwind App initial deliverables", "Choose an area.", top_tiles, ["Area"]),
            encoding="utf-8",
        )


def write_consolidated(area: str, documents: list[tuple[str, str, str, Path]]) -> Path:
    """One HTML file per area (KB or PMM) holding every approved document, grouped by module folder.

    documents: (module folder, title, Markdown text, per-document HTML path) for each exported document.
    """
    out_dir = OUT / area
    out_dir.mkdir(parents=True, exist_ok=True)
    label = "Knowledge Base" if area == "KB" else "Product Marketing"
    ordered = sorted(documents, key=lambda d: (d[0], d[1]))
    tiles = []
    for index, (folder, title, _text, html_path) in enumerate(ordered):
        href = urllib.parse.quote(html_path.relative_to(out_dir).as_posix())
        accent = ACCENTS[sorted({d[0] for d in ordered}).index(folder) % len(ACCENTS)]
        tiles.append(
            f'<a class="tile" href="{href}" style="--accent: {accent}">'
            f'<span class="label">{html_lib.escape(title)}</span>'
            f'<span class="desc">{html_lib.escape(folder)}</span>'
            f'<span class="open">Open &rarr;</span></a>'
        )
    parts = [f'<div class="grid">{"".join(tiles)}</div>']
    current_folder = None
    for folder, title, text, html_path in ordered:
        if folder != current_folder:
            parts.append(f"<h2>{html_lib.escape(folder)}</h2>")
            current_folder = folder
        parts.append(f"<article><h3>{html_lib.escape(title)}</h3>{render_body(text)}</article><hr>")
    html_text = (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        f"<title>Northwind App {label} - Initial deliverables</title><style>{CSS}</style></head><body>"
        f"<main class=\"page\"><h1>Northwind App {label}: initial deliverables</h1>"
        f"<p class=\"sub\">Approved documents in this area, grouped by module.</p>"
        + "".join(parts)
        + "</main></body></html>"
    )
    path = out_dir / f"{area.lower()}-consolidated.html"
    path.write_text(html_text, encoding="utf-8")
    return path


def is_approved(source: Path) -> bool:
    return bool(APPROVAL_MARKER.search(source.read_text(encoding="utf-8")))


def sample_registry() -> dict:
    path = SAMPLES / "draftbase-entry.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"version": 1, "entries": []}


def draftbase_registry() -> dict:
    path = DRAFTBASE / "initialdeliverables-entry.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"version": 1, "entries": []}


def register(registry: dict, entry: dict) -> None:
    identity = (entry["area"], entry["source"], entry["title"])
    for existing in registry["entries"]:
        if (existing.get("area"), existing.get("source"), existing.get("title")) == identity:
            existing.update(entry)
            return
    registry["entries"].append(entry)


def main() -> None:
    timestamp = datetime.now(timezone.utc).isoformat()
    samples_registry = sample_registry()
    draftbase_registry_data = draftbase_registry()
    OUT.mkdir(parents=True, exist_ok=True)
    exported = 0
    consolidated: dict[str, list[tuple[str, str, str, Path]]] = {"KB": [], "PMM": []}
    for area in ("KB", "PMM"):
        area_dir = DRAFTBASE / area
        if not area_dir.exists():
            continue
        for source in sorted(area_dir.rglob("draft-final.md")):
            relative = source.relative_to(area_dir)
            if area == "PMM" and len(relative.parts) == 1:
                continue
            if "previous" in relative.parts:
                continue
            if area == "KB":
                dita_source = source.with_suffix(".dita")
                if not is_approved(source) or not dita_source.is_file() or not is_approved(dita_source):
                    print(f"SKIP {source.relative_to(REPO).as_posix()}: approve both Markdown and DITA")
                    continue
            else:
                report_path = source.parent / "drafts" / "review-report.json"
                report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
                if report.get("doc_type") not in PMM_TYPES:
                    print(f"SKIP {source.relative_to(REPO).as_posix()}: unsupported PMM deliverable type")
                    continue
                if not is_approved(source):
                    print(f"SKIP {source.relative_to(REPO).as_posix()}: approval marker missing")
                    continue
            # Draft folders are draft-kb-<module>/draft-<name>/ (or draft-PMM-<module>/...);
            # the input name is the folder name without its "draft-" prefix.
            name = input_name(source.parent.name)
            group = MODULE_FOLDER_BY_SLUG.get(module_of_draft_dir(source.parent))
            if area == "PMM":
                module = report.get("module")
                title = f"{report['doc_type']}-{module or name}"
                folder = MODULE_FOLDER_BY_SLUG.get(module) or group
                if folder is None:
                    folder = module_folder(area, name)
            else:
                title = name
                folder = group or module_folder(area, name)
            html_path = write_formats(source, OUT / area / folder, title)
            consolidated[area].append((folder, title, source.read_text(encoding="utf-8"), html_path))
            entry = {
                "timestamp": timestamp,
                "area": area,
                "source": source.relative_to(REPO).as_posix(),
                "title": f"initial-{title}",
                "module": folder,
                "html": html_path.relative_to(REPO).as_posix(),
                "approved": True,
            }
            register(samples_registry, entry)
            register(draftbase_registry_data, entry)
            exported += 1

    pmm_deliverables = (
        ("Positioning + Messaging House", DRAFTBASE / "PMM" / "01-positioning-messaging-house.md"),
        ("Buyer's Guide", DRAFTBASE / "PMM" / "02-buyers-guide.md"),
        ("Sales One-Pager Datasheet", DRAFTBASE / "PMM" / "03-sales-datasheet.md"),
        ("Competitive Battlecard", DRAFTBASE / "PMM" / "04-competitive-battlecard.md"),
        ("Launch Solutions Brief", DRAFTBASE / "PMM" / "05-launch-brief.md"),
    )
    for title, source in pmm_deliverables:
        if not source.exists():
            continue
        if not is_approved(source):
            print(f"SKIP {source.relative_to(REPO).as_posix()}: approval marker missing")
            continue
        folder = "01-initial-general-northwind-app"
        html_path = write_formats(source, OUT / "PMM" / folder, title)
        consolidated["PMM"].append((folder, title, source.read_text(encoding="utf-8"), html_path))
        entry = {
            "timestamp": timestamp,
            "area": "PMM",
            "source": source.relative_to(REPO).as_posix(),
            "title": f"initial-{title}",
            "module": folder,
            "html": html_path.relative_to(REPO).as_posix(),
            "approved": True,
        }
        register(samples_registry, entry)
        register(draftbase_registry_data, entry)
        exported += 1

    SAMPLES.mkdir(parents=True, exist_ok=True)
    (SAMPLES / "draftbase-entry.json").write_text(
        json.dumps(samples_registry, indent=2) + "\n",
        encoding="utf-8",
    )
    (DRAFTBASE / "initialdeliverables-entry.json").write_text(
        json.dumps(draftbase_registry_data, indent=2) + "\n",
        encoding="utf-8",
    )
    for area in ("KB", "PMM"):
        if consolidated[area]:
            write_consolidated(area, consolidated[area])
    write_indexes()
    propagate_to_initialdeliverables()
    print(f"Exported {exported} approved deliverables to {(OUT).relative_to(REPO)}")


if __name__ == "__main__":
    main()
