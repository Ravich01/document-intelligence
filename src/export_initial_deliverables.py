#!/usr/bin/env python3
"""Export draftbase Markdown deliverables to initialdeliverables HTML and PDF."""

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import markdown


REPO = Path(__file__).resolve().parent.parent
DRAFTBASE = REPO / "draftbase"
SAMPLES = REPO / "samples"
OUT = REPO / "initialdeliverables"

EDGE_CANDIDATES = (
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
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

CSS = """
@page { size: A4; margin: 18mm; }
body { font-family: Arial, sans-serif; color: #202124; line-height: 1.45; }
h1, h2, h3 { color: #17365d; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #b8b8b8; padding: 6px; text-align: left; }
code { background: #f2f2f2; padding: 1px 3px; }
"""


def browser() -> Path:
    for candidate in EDGE_CANDIDATES:
        if candidate.exists():
            return candidate
    raise RuntimeError("Chrome or Microsoft Edge is required for PDF export")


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


def write_formats(source: Path, destination: Path, title: str) -> tuple[Path, Path]:
    destination.mkdir(parents=True, exist_ok=True)
    stem = safe_name(title)
    body = markdown.markdown(
        source.read_text(encoding="utf-8"),
        extensions=["tables", "fenced_code"],
    )
    html_text = (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        f"<title>{title}</title><style>{CSS}</style></head><body>"
        f"{body}</body></html>"
    )
    html_path = destination / f"initial-{stem}.html"
    pdf_path = destination / f"initial-{stem}.pdf"
    html_path.write_text(html_text, encoding="utf-8")
    subprocess.run(
        [
            str(browser()),
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return html_path, pdf_path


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
    samples_registry["entries"] = [
        entry for entry in samples_registry["entries"]
        if "drafts/previous/" not in entry.get("source", "")
        and not (entry.get("source", "").endswith("/consolidcomplete/draft-final.md")
                 and entry.get("title") == "initial-draft-final")
    ]
    draftbase_registry_data["entries"] = [
        entry for entry in draftbase_registry_data["entries"]
        if "drafts/previous/" not in entry.get("source", "")
        and not (entry.get("source", "").endswith("/consolidcomplete/draft-final.md")
                 and entry.get("title") == "initial-draft-final")
    ]
    if (OUT / "KB").exists():
        import shutil
        shutil.rmtree(OUT / "KB")
    if (OUT / "PMM").exists():
        import shutil
        shutil.rmtree(OUT / "PMM")
    for area in ("KB", "PMM"):
        area_dir = DRAFTBASE / area
        if not area_dir.exists():
            continue
        for source in sorted(area_dir.rglob("draft-final.md")):
            if area == "PMM":
                continue
            relative = source.relative_to(area_dir)
            if "previous" in relative.parts:
                continue
            name = relative.parts[0]
            title = name
            folder = module_folder(area, name)
            html_path, pdf_path = write_formats(source, OUT / area / folder, title)
            entry = {
                "timestamp": timestamp,
                "area": area,
                "source": source.relative_to(REPO).as_posix(),
                "title": f"initial-{title}",
                "module": folder,
                "html": html_path.relative_to(REPO).as_posix(),
                "pdf": pdf_path.relative_to(REPO).as_posix(),
            }
            register(samples_registry, entry)
            register(draftbase_registry_data, entry)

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
        folder = "01-initial-general-northwind-app"
        html_path, pdf_path = write_formats(source, OUT / "PMM" / folder, title)
        entry = {
            "timestamp": timestamp,
            "area": "PMM",
            "source": source.relative_to(REPO).as_posix(),
            "title": f"initial-{title}",
            "module": folder,
            "html": html_path.relative_to(REPO).as_posix(),
            "pdf": pdf_path.relative_to(REPO).as_posix(),
        }
        register(samples_registry, entry)
        register(draftbase_registry_data, entry)

    SAMPLES.mkdir(parents=True, exist_ok=True)
    (SAMPLES / "draftbase-entry.json").write_text(
        json.dumps(samples_registry, indent=2) + "\n",
        encoding="utf-8",
    )
    (DRAFTBASE / "initialdeliverables-entry.json").write_text(
        json.dumps(draftbase_registry_data, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Exported initialdeliverables: {(OUT).relative_to(REPO)}")


if __name__ == "__main__":
    main()
