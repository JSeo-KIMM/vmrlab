# Paper Researcher Pro

Academic paper toolkit for robotics and kinematics research.

## Commands

| Command | Description |
|---|---|
| `/research-paper-pro:review <file>` | PhD-level peer review (PDF or Markdown) |
| `/research-paper-pro:convert <file>` | Convert PDF to Obsidian-compatible Markdown |
| `/research-paper-pro:revise <review> <paper>` | Apply tracked revisions based on a review file |
| `/research-paper-pro:paper-draft-pro <draft>` | Polish a casual Korean draft into academic Markdown (optional EN version) |
| `/research-paper-pro:write <draft> [request]` | Co-write and edit a draft with the author under the writing rules |
| `/research-paper-pro:check <draft>` | Review a draft without editing: numbering order, contradictions, numbers, wording |
| `/research-paper-pro:paper-style-conversion-pro <draft> <template>` | Convert a draft .md into a .docx formatted to a journal/conference template |

## Examples

```bash
# Peer review a paper
/research-paper-pro:review ./my_paper.pdf
/research-paper-pro:review ./my_paper.md

# Convert PDF to Markdown
/research-paper-pro:convert ./my_paper.pdf

# Revise a paper based on a review file
/research-paper-pro:revise ./review-detail.md ./my_paper.md

# Polish a Korean draft into an academic-style manuscript
/research-paper-pro:paper-draft-pro ./my_draft.md

# Edit a draft together with the author, or review it without editing
/research-paper-pro:write ./my_draft.md 초록을 다시 써줘
/research-paper-pro:check ./my_draft.md

# Convert a draft into a journal/conference template-formatted .docx
/research-paper-pro:paper-style-conversion-pro ./my_draft.md ./journal_form.docx
```

## Components

- **commands/review.md** — Entry point for peer review
- **commands/convert.md** — Entry point for PDF conversion
- **commands/revise.md** — Entry point for revision based on review
- **commands/paper-draft-pro.md** — Entry point for Korean draft polishing
- **commands/write.md** — Entry point for co-writing a draft under the writing rules
- **commands/check.md** — Entry point for a read-only draft check
- **commands/paper-style-conversion-pro.md** — Entry point for template style conversion
- **agents/paper-reviewer.md** — Robotics & kinematics PhD reviewer agent
- **agents/paper-converter.md** — PDF-to-Markdown conversion agent
- **agents/paper-reviser.md** — Tracked-changes revision agent
- **agents/paper-drafter.md** — Korean draft polishing agent
- **agents/paper-style-converter.md** — Template style conversion agent
- **skills/paper-reviewer-pro/** — Review criteria, checklist, and output format
- **skills/paper-pdf-to-md/** — Conversion rules and Obsidian formatting
- **skills/paper-pdf-to-md/scripts/extract_images.py** — Figure extraction script
- **skills/paper-reviser-pro/** — Tracked-changes revision rules
- **skills/paper-draft-pro/** — Korean draft polishing rules (word count control, [] directive handling, EN translation)
- **skills/paper-write-pro/** — Writing rules collected from the author's feedback (workflow, sentences, sections, figures/tables/citations, full-draft check)
- **skills/paper-write-pro/scripts/check_numbering.py** — Figure/table/reference numbering and Korean particle checker
- **skills/paper-style-conversion-pro/** — Template style conversion rules (template analysis, style mapping, native Word equations)
- **skills/paper-style-conversion-pro/scripts/analyze_template.py** — Template style/margin analyzer
- **skills/paper-style-conversion-pro/scripts/build_paper.py** — Spec-JSON-to-.docx builder with LaTeX→OMML equations

## Requirements

```bash
# PDF conversion
pip install pymupdf

# Template style conversion (paper-style-conversion-pro)
pip install python-docx lxml latex2mathml mathml2omml
```

## Installation

```bash
# Test without installing
claude --plugin-dir ./research-paper-pro

# Install for current user (all projects)
claude plugin install ./research-paper-pro --scope user

# Install for current project only
claude plugin install ./research-paper-pro --scope project
```
