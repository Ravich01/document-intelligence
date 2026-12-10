#!/usr/bin/env python3
"""Custom Validator MCP server. Returns rule-based JSON, not model opinion.

Run: python mcp-server/validate_server.py  (stdio transport, see .mcp.json)
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP  # noqa: E402
from guardrail_monitor import run_monitor  # noqa: E402
from validate_core import (  # noqa: E402
    check_terminology_file,
    validate_dita_file,
    validate_draft_file,
    verify_claims_file,
)

mcp = FastMCP("northwind-validator")


@mcp.tool()
def validate_draft(draft_path: str) -> dict:
    """Score a Markdown draft against the Northwind App rules. Returns score, readiness, and per-check results."""
    return validate_draft_file(draft_path)


@mcp.tool()
def validate_dita(dita_path: str) -> dict:
    """Check that a DITA-XML file is well-formed and has a topic root with a title."""
    return validate_dita_file(dita_path)


@mcp.tool()
def check_terminology(text_path: str) -> dict:
    """List retired terms and banned words found in a text file."""
    return check_terminology_file(text_path)


@mcp.tool()
def verify_claims(draft_path: str, kb_path: str = "") -> dict:
    """Check that every number, role ID, and template code in a draft is cited with [KB-NN] and appears in that chunk."""
    return verify_claims_file(draft_path, kb_path or None)


@mcp.tool()
def monitor_guardrails(draft_paths: list[str]) -> dict:
    """Guardrail check for agent output. Fails if the RAG index is older than the KB, or if a draft states a claim that no KB chunk contains (ahead_of_kb)."""
    return run_monitor(draft_paths)


if __name__ == "__main__":
    mcp.run()
