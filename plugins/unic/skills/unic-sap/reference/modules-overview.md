# SAP module map (for the in-house IT helpdesk)

Use to route a staff question to the right module, then answer from the module's process. Only well-established module scope is listed; exact app/T-code per release → verify in Fiori Apps Library / help.sap.com.

## Core ERP (S/4HANA)
| Module | Scope (what staff ask about) | Typical owner |
|---|---|---|
| **FI** Financial Accounting | G/L, AP (vendors), AR (customers), bank accounting, tax, period-end close | Accounting |
| **FI-AA** Asset Accounting | Fixed assets, acquisition, retirement, depreciation | Accounting |
| **CO** Controlling | Cost centers, internal orders, profit centers, product costing, CO-PA | Management accounting |
| **TRM / Treasury**, **FSCM** | Cash/liquidity, in-house cash, credit & collections, dispute management | Treasury / Finance |
| **MM** Materials Management | Purchasing (PR/PO), inventory, invoice verification, material master, vendor evaluation | Procurement / Warehouse |
| **SD** Sales & Distribution | Sales orders, pricing, delivery, billing, shipping, credit blocks | Sales admin |
| **LE / WM / EWM** | Logistics execution, warehouse management (EWM in S/4) | Warehouse |
| **PP** Production Planning | BOM, routing, MRP, production orders, capacity | Production |
| **QM** Quality Management | Inspection lots, quality notifications, certificates | Quality |
| **PM / EAM** Plant/Asset Maintenance | Equipment, maintenance orders/notifications | Maintenance |
| **PS** Project System | WBS, project budgeting & settlement | Project office |
| **CS** Customer Service | Service orders, contracts, warranty | Service |
| **HCM / HR** (or SuccessFactors) | Personnel admin, time, payroll, org management — **confidential** | HR |
| **GTS / TM / IBP / EHS** | Trade compliance / transportation / planning / environment-health-safety | Specialist teams |
| **Analytics / BW / SAC / Datasphere** | Reporting, dashboards, data models | BI team |
| **BTP / Integration Suite / PI-PO** | Integration, extensions, APIs | IT integration |
| **Ariba / Concur / Fieldglass** | Cloud procurement, travel & expense, external workforce | Procurement / Finance |
| **Basis / Security (GRC)** | System admin, transports, users & roles, SoD | IT / Basis |

## Cross-module flows
- **P2P**: MM → FI (AP) · **O2C**: SD → FI (AR) · **R2R**: FI/CO · **M2S** (plan-to-produce): PP/QM/MM/SD · **H2R**: HR.
Details: [processes.md](processes.md). Company focus (SD, MM, FI/CO): [s4hana-sd-mm-fico.md](s4hana-sd-mm-fico.md).

## Triage guide: "which module is this?"
| Staff says | Likely module |
|---|---|
| "Can't post invoice / payment" | FI (AP/AR) or MM (MIRO) |
| "PO not approved / can't receive goods" | MM (release strategy / GR) |
| "Can't create sales order / delivery / bill" | SD |
| "Cost center / budget / allocation" | CO |
| "Asset depreciation / asset not found" | FI-AA |
| "Stock differs / negative stock" | MM-IM (inventory) |
| "BOM / production order / MRP" | PP |
| "Payslip / leave / attendance" | HCM (confidential — route to HR + HR authorizations) |
| "No authorization / can't open app" | Security (role) — see it-support.md |
| "Slow / dump / can't log in" | Basis — see it-support.md |

## Answer policy for modules outside the company focus
Give the process-level explanation and where to look; for configuration/master-data decisions point to the module's key user or consultant. Never invent T-codes — mark `[cần kiểm tra]`.
