# Core business processes in SAP (conceptual flow; verify details per release/config)

## Procure-to-Pay (P2P) — MM + FI
1. Purchase Requisition (ME51N) → approval/release (company-specific)
2. Purchase Order (ME21N) → approval
3. Goods Receipt (MIGO) → posts stock/GR-IR clearing
4. Invoice Verification (MIRO) → three-way match PO/GR/Invoice
5. Payment (F110 payment run or F-53) → vendor line item cleared (FBL1N)
Common issues: price/quantity tolerance block on MIRO, GR/IR open items at period-end, missing vendor master/bank data, period closed.

## Order-to-Cash (O2C) — SD + FI
1. Sales order (VA01) → availability/credit check
2. Delivery (VL01N) → Pick/Pack → Post Goods Issue (VL02N)
3. Billing (VF01) → accounting document created
4. Incoming payment (F-28) → customer line item cleared (FBL5N)
Common issues: blocked billing, credit block, incomplete order data, pricing condition missing.

## Record-to-Report (R2R) — FI/CO
Daily: postings, reconciliation. Month-end typical checklist (company-specific — confirm with the chief accountant): open/close posting periods → accruals/prepaids → foreign-currency revaluation → asset depreciation run → GR/IR clearing → intercompany reconciliation → CO allocations/settlements → reports and financial statements → lock period.
Year-end: carry-forward balances, asset year-end closing, final statements — follow the company's close calendar.

## Hire-to-Retire (HCM/SuccessFactors)
Highly confidential. Explain process only; never ask for or repeat employee/payroll data.

## Master data hygiene
Single owner per master data type; duplicate check before creating vendor/customer/material; deletion = block/flag, not physical delete; changes need approval and are logged (change documents).
