# S/4HANA focus: Sales (SD), Procurement (MM), Finance/Controlling (FI/CO)

Company profile: S/4HANA; main modules SD, MM, FI/CO. Release (2022/2023/2024…) and deployment (on-prem / Private Cloud / Public Cloud) unknown → ask once when it matters. Public Cloud restricts config and custom code: "Clean Core" applies.

## What changed vs ECC (high-confidence, stable facts)
- **Business Partner (T-code BP)** is the single master for customers and suppliers (CVI links to legacy customer/vendor records). XK01/XD01 etc. are replaced.
- **Universal Journal**: FI and CO line items live in one table (ACDOCA); no separate reconciliation between FI and CO. Cost elements are G/L accounts (FS00), not KA01.
- **Material documents** are in MATDOC (replaces MKPF/MSEG); material number up to 40 chars.
- **New Asset Accounting** is mandatory (classic AA gone); depreciation areas post to the Universal Journal.
- **Credit management** moved to SAP Credit Management (FSCM); classic SD credit (FD32/VKM) is obsolete — check what the company uses.
- **Fiori launchpad** is the main UI; many classic T-codes still run in SAP GUI but have Fiori app equivalents. Find them in the Fiori Apps Library (app name + required role) — do not quote app IDs from memory.
- **Account-based CO-PA** is the default profitability analysis in S/4HANA.

## Sales (SD) — typical questions
Sales order → delivery → goods issue → billing → payment. Stuck points: pricing condition not found, credit/billing/delivery block, incomplete document (check incompletion log), availability (ATP) differences, output/printing set-up (S/4 output management may differ from ECC NACE), document flow to see what follows what.
Advice pattern: identify the document, read the **document flow**, check blocks and status, then master data (customer sales area, pricing records), then config (consultant).

## Procurement (MM) — typical questions
PR → PO → goods receipt → invoice verification → payment. Stuck points: release strategy (PO/PR not approved), tolerance block on invoice, GR/IR differences, missing info record / source list, vendor blocked (payment/posting block), account determination error at GR/IR (OBYC — consultant), unplanned delivery costs.
Advice pattern: PO history (ME23N → PO History tab), then MIRO/GR documents, then vendor/material master, then config.

## Finance / Controlling (FI/CO) — typical questions
Period-end: posting periods (OB52 / Fiori), accruals, FX revaluation, asset depreciation run, GR/IR clearing, CO allocations/settlements, reconciliation (FBL1N/FBL5N/FAGLL03). Company-specific close checklist → chief accountant owns it.
Stuck points: period closed, G/L not assigned to company code, missing cost center / profit center assignment, currency/rate missing, tax code/account determination, clearing differences, intercompany.
VN legal layer (VAS TT200/TT99, e-invoice, VAT): SAP mechanics from this skill; accounting/tax treatment must be confirmed by the chief accountant/tax adviser. Localization (Vietnam) is usually a partner add-on or custom — ask IT what is installed.

## Cross-module (integration points to remember)
- SD billing → FI revenue/receivable posting (account determination VKOA — consultant).
- MM GR/IR and invoice → FI payables/inventory (account determination OBYC — consultant).
- CO objects (cost center/profit center/internal order/WBS) must be valid on postings from SD/MM.
- Reports to Excel: Fiori apps/list "Export → Spreadsheet" or ALV export; then model in Excel via `unic-office` + `xlsx`.

## Questions to ask the user (only when it changes the answer)
Release/deployment · Fiori app or SAP GUI · own role (end user/key user/accountant) · exact error text + number · document number involved (no amounts/names in screenshots).
