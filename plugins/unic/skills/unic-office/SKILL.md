---
name: unic-office
description: Office-work improvement layer for UNIC. Use for Vietnamese office documents (công văn, tờ trình, báo cáo, biên bản, hợp đồng, hồ sơ), Excel calculation/report workbooks, slide decks, and clean landing/web/UI visuals for office users. Sits on top of the basic docx / xlsx / pptx / pdf skills and adds standards, layout and quality checks.
triggers: ["word", "docx", "excel", "xlsx", "slide", "pptx", "powerpoint", "báo cáo", "công văn", "tờ trình", "biên bản", "hợp đồng", "hồ sơ", "bảng tính", "văn phòng", "trình chiếu", "office"]
---

# UNIC Office Skill

Improvement layer. **File mechanics belong to the basic skills** — load them for the actual read/write:

| File type | Basic skill (mechanics) | UNIC adds (this skill) |
|-----------|-------------------------|------------------------|
| .docx | `docx` | Vietnamese document standards, layout, checklist |
| .xlsx | `xlsx` | Calculation model rules, report layout, checks |
| .pptx | `pptx` | Slide structure, density and design rules |
| .pdf  | `pdf` | Form fill / merge / export conventions |
| web / UI visuals | `frontend-design`, `canvas-design`, `uiux` | Clean office-style defaults |

If a basic skill is not installed, say so and continue with the rules below using python-docx / openpyxl / python-pptx.

## Workflow (every office task)

1. **Clarify minimum**: purpose, audience, language (default Vietnamese), existing template/file. Ask only if it changes the output; otherwise decide and state the assumption.
2. **Reuse first**: if the user has a template or previous file, edit a copy — never rebuild from scratch, never overwrite the original.
3. **Build** with the basic skill, applying the rules below.
4. **Verify**: re-open the file, run the checklist in [reference/checklists.md](reference/checklists.md); for slides/docs render to PDF/image and look at it.
5. **Reply short**: output path, what it contains, assumptions, anything the user must fill in (marked `[CẦN ĐIỀN]`).

Never invent facts, figures, names, legal numbers or signatures. Unknown data → visible placeholder.

## Word (.docx) rules

- Vietnamese admin documents (công văn, tờ trình, quyết định, biên bản): follow Nghị định 30/2020/NĐ-CP layout — see [reference/vn-documents.md](reference/vn-documents.md).
- Công văn: generate with `python3 -I templates/make_congvan.py out.docx --subject … --to … --body "đoạn 1||đoạn 2"` (stdlib only, correct header/footer blocks; unfilled fields stay `[CẦN ĐIỀN]`), then edit/extend with the `docx` skill.
- Font: Times New Roman 13–14pt for official documents; Calibri/Arial 11pt for internal reports. One font family per document.
- Use real styles (Heading 1–3, List, Table) — never fake headings with bold + size. Auto TOC for >5 pages.
- Margins (official): top 20mm, bottom 20mm, left 30mm, right 15mm. Line spacing 1.15–1.5, spacing after paragraph 6pt.
- Tables: header row shaded and repeated across pages, no split rows, numbers right-aligned, thousands separator `.` and decimal `,` for Vietnamese output.
- Page numbers in footer; no empty paragraphs used as spacing.

## Excel (.xlsx) rules

- **Formulas, not pasted values.** Every computed cell is a live formula; recalc and check zero `#REF! #DIV/0! #NAME? #VALUE!`.
- Separate sheets: `Nhap_lieu` (inputs) → `Tinh_toan` (calc) → `Bao_cao` (output). Inputs in one colour (blue font), formulas black.
- Constants (rates, thresholds) in labelled cells, never hard-coded inside formulas.
- Use Excel Tables / named ranges; freeze header row; filters on; column widths fitted; print area + landscape + fit to 1 page wide.
- Number formats: `#,##0` money, `0.0%` percent, `dd/mm/yyyy` dates. No merged cells inside data ranges.
- Data validation (dropdowns) on categorical inputs; conditional formatting only for exceptions (overdue, negative, over budget).
- Add a `Check` row/cell: totals reconcile with source; shows OK / LỆCH.
- Charts: one message per chart, titled, axis labelled, ≤6 series (see `dataviz` skill if available).

## Slides (.pptx) rules

- One message per slide; title is the conclusion ("Doanh thu Q3 tăng 12%"), not a topic ("Doanh thu").
- ≤ 6 lines, ≤ 12 words/line on body; ≥ 24pt body, ≥ 32pt title. Detail goes to notes or appendix.
- Structure: Title → Context/Goal → 3–5 content slides → Decision/Next steps → (Appendix). Meeting deck ≈ 1 slide/2 min.
- 16:9. Use slide master/layouts; 1 font pair, 1 primary + 1 accent colour, consistent margins ≥ 0.5in.
- Visual over text: chart/table/diagram/icon per slide; no clip-art, no decorative gradients, contrast ≥ 4.5:1.
- Always render to images and inspect for overflow, overlap, orphan text.

## Web / UI visuals for office users

- Clean, light, high-contrast; generous whitespace; 8px spacing grid; 1 accent colour; system or Inter/Be Vietnam Pro fonts (Vietnamese diacritics must render).
- Forms/tables/dashboards: reuse project tokens and components (`uiux` skill), keep every existing field/action.
- Landing/one-page sites: hero (one promise + one CTA) → 3 benefits → proof → contact. Responsive, no horizontal scroll at 360px.

## Safety

- Do not send, share or upload documents; produce files locally only.
- Personal/financial data stays in the file the user gave; do not copy it elsewhere.
- Macros (.xlsm/.docm) only if the user asks explicitly.
