import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

from module_pmm import MODULE_DELIVERABLE_TYPES, MODULE_SOURCES, generate_module_pmm  # noqa: E402


KB_DRAFT = """# Configure a Northwind App workspace

Version: 1.0
Last updated: 2026-12-09

## Overview

The Northwind App lets administrators configure a workspace. [KB-01]

## Prerequisites

- Access to the workspace. [KB-01]

## Steps

1. Select Settings. [KB-01]

## Example

Select Settings. [KB-01]

## Troubleshooting

If Settings is unavailable, confirm workspace access. [KB-01]
"""


def test_module_generator_creates_five_unapproved_drafts_per_module(tmp_path):
    kb_root = tmp_path / "02-draftbase" / "KB"
    pmm_root = tmp_path / "02-draftbase" / "PMM"
    facts_path = tmp_path / "01-samples" / "knowledge-base" / "facts.md"
    facts_path.parent.mkdir(parents=True)
    facts_path.write_text("<!-- KB-01 -->\n## Workspace\nAdministrators can configure a workspace.\n", encoding="utf-8")

    for kb_name in MODULE_SOURCES.values():
        drafts_dir = kb_root / kb_name / "drafts"
        drafts_dir.mkdir(parents=True)
        (drafts_dir / "draft-v2.md").write_text(KB_DRAFT, encoding="utf-8")
        (drafts_dir / "review-report.json").write_text(
            json.dumps({"facts_source": "01-samples/knowledge-base/facts.md"}),
            encoding="utf-8",
        )

    generated = generate_module_pmm(kb_root, pmm_root, tmp_path)
    outputs = list((pmm_root / "modules").glob("*/*/draft-final.md"))

    assert generated == len(MODULE_SOURCES) * len(MODULE_DELIVERABLE_TYPES)
    assert len(outputs) == generated
    assert all("approved=true" not in path.read_text(encoding="utf-8").lower() for path in outputs)

    before = {path: path.read_text(encoding="utf-8") for path in outputs}
    assert generate_module_pmm(kb_root, pmm_root, tmp_path) == generated
    assert all(path.read_text(encoding="utf-8") == text for path, text in before.items())
