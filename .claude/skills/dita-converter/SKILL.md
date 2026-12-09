---
name: dita-converter
description: Converts finished Northwind App Markdown topics into well-formed DITA-XML and applies pre-conversion cleanup. Use whenever a topic must become DITA, XML topic markup, or a structured CCMS-ready file, or whenever Markdown needs duplicate-sentence and heading cleanup before publishing.
---

# DITA converter

## Cleanup before conversion
1. Remove duplicate sentences anywhere in the document. Keep the first occurrence.
2. Remove filler words and spoken asides, if any remain.
3. Make heading levels consistent. The title is H1 and sections are H2.
4. Split any paragraph longer than four lines.
5. Keep `[C:...]` citation markers. Convert each one to an XML comment.

## Mapping rules
| Markdown | DITA-XML |
|---|---|
| `# Title` | `<topic id="..."><title>...</title>` |
| `## Section` | `<section><title>...</title>` ... `</section>` |
| Prose paragraph | `<p>...</p>` |
| Numbered step list | `<ol><li><p>...</p></li></ol>` |
| Bullet list | `<ul><li><p>...</p></li></ul>` |
| Code block | `<codeblock>...</codeblock>` |
| Note or warning callout | `<note>...</note>` |
| Image | `<image href="..."><alt>...</alt></image>` |
| `[C:id]` marker | `<!-- C: id -->` |

## Rules
- Use one `topic` root with a unique `id` derived from the title, lowercase with hyphens.
- Escape `&`, `<`, and `>` in text.
- Do not put `--` inside an XML comment.
- Output must be well-formed XML. The validator checks well-formedness, a `topic` root, and a `title` child.
- Output only XML. No code fences and no commentary.
- Never add `approved=true` to generated DITA. Only a human may add `<!-- approved=true -->` after reviewing the final KB Markdown and DITA. Until then, neither file is eligible for `03-initialdeliverables/`.
