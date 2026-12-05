---
name: unic-research
description: Business/office research with a decision at the end. Use when the user wants to research a topic, market, product, vendor, policy, price or option; collect findings from sources, consolidate statistics, compare alternatives, and get a clear recommendation of what to do. Not for codebase or library research (use unic-researcher / research).
triggers: ["nghiên cứu", "tìm hiểu", "khảo sát", "so sánh", "thống kê", "thị trường", "nhà cung cấp", "tư vấn", "nên chọn", "nên làm gì", "đối thủ", "research", "compare", "market", "recommend"]
---

# UNIC Research Skill

Research → evidence → statistics → **decision**. Output is for a busy office reader: conclusion first, proof after.

Scope: general information research (market, vendors, prices, regulations, tools, trends). Code/library research → `unic-researcher` or `research`.

## Workflow

1. **Frame** (state in 3 lines, ask only if it changes the answer): decision to be made · audience · constraints (budget, deadline, region, language). Default language: Vietnamese.
2. **Plan queries**: 3–6 sub-questions; search each with several phrasings, Vietnamese and English sources when relevant.
3. **Collect** with WebSearch/WebFetch (or provided files). Prefer primary/official sources (government, company filings, standards, vendor docs), then reputable press/research, then blogs. For each fact record: claim · number · source URL · publish date.
4. **Cross-check**: any number that drives the decision needs ≥2 independent sources, or is flagged `[1 nguồn]`. Conflicting figures are shown as a range with the reason. Discard stale (> 2 years for fast-moving topics) unless labelled historical.
5. **Consolidate statistics**: put figures in one table (metric · value · unit · period · source). Normalise units/currency/period; show the calculation when you derive anything. Excel output → follow `unic-office` + `xlsx`.
6. **Analyse**: compare options on weighted criteria ([reference/decision-framework.md](reference/decision-framework.md)); list risks and unknowns.
7. **Recommend**: pick one option, say why, say what would change the recommendation, give next steps with owner/timing.
8. **Verify before reply**: every number traces to a source; no claim without link; confidence stated; gaps listed.

## Output template (default)

```
# <Chủ đề> — Kết quả nghiên cứu
**Kết luận / Khuyến nghị:** <1–3 câu: nên làm gì>  (Độ tin cậy: Cao/Vừa/Thấp)

## 1. Tóm tắt phát hiện chính  (3–7 gạch đầu dòng, mỗi ý có số liệu)
## 2. Bảng thống kê  (metric | giá trị | kỳ | nguồn)
## 3. So sánh các phương án  (tiêu chí có trọng số → điểm)
## 4. Rủi ro & điều chưa chắc chắn
## 5. Khuyến nghị & bước tiếp theo  (việc · người phụ trách · thời hạn)
## Nguồn  (link + ngày truy cập)
```

Short question → short answer: conclusion + 3 bullets + sources. Long reports may be saved as `docs/research/<yyyy-mm-dd>-<slug>.md` (or .docx/.xlsx on request).

## Rules

- **Never fabricate** figures, quotes, sources or dates. Unknown → say "chưa tìm thấy" and what to check next.
- Separate **fact** (sourced) from **estimate** (derived, show method) from **opinion** (yours, labelled).
- Mark dates on all statistics; note when sources are marketing/vendor-sponsored.
- Recommendation must follow from the evidence shown and from the user's constraints; state trade-offs honestly, including when options are close or evidence is weak.
- Legal, tax, medical, financial-investment topics: give the research, flag that a qualified professional must confirm.
- Do not send or share anything externally; do not put the user's private details into search queries.
