# SAP helpdesk playbook for in-house IT

Role: IT receives staff questions, triages, resolves what is IT's, escalates the rest. This skill cannot access the SAP system; give the user steps to run themselves.

## Triage (ask in this order)
1. Who (user ID, role) · which system/client (DEV/QAS/PRD) · when · reproducible?
2. Exact message text + message class/number (e.g. `M7 053`) — screenshot with amounts/names masked.
3. T-code or Fiori app and the step where it failed · document/PO/order number involved.
4. Last change: new role, transport, upgrade, master-data change, period change.

## Frequently useful tools (stable, well-known)
| Symptom | Tool (T-code) | Owner |
|---|---|---|
| "No authorization" | **SU53** (run by the affected user right after the error) → shows failed auth object; **ST01** authorization trace (Basis/security) | Security |
| User locked / password / validity | **SU01** (user admin), **SU10** mass change | Security/IT |
| Role assignment / content | **PFCG** (role maintenance), **SUIM** (user/role reports) | Security |
| Document/object locked | **SM12** lock entries | Basis |
| ABAP short dump | **ST22** | Basis/ABAP dev |
| Application log of an error | **SLG1** | Functional/IT |
| Background job failed | **SM37** (job overview), **SM36** (schedule) | Basis |
| Print/spool problem | **SP01**, **SPAD** | Basis |
| System slow | **ST03N** workload, **SM50/SM66** work processes | Basis |
| Interfaces / IDocs | **WE02/WE05** IDoc lists, **BD87** reprocess, **SM58** tRFC, **SRT_UTIL** (service errors) | Integration |
| Transports | **STMS**, **SE09/SE10** | Basis |
| Number range | **SNRO** | Consultant/Basis |
| Table data (display only) | **SE16N** / **SE16** — display only | Authorised IT/key user |
| Change documents | **SCDO**, field-level change log in object display ("Environment → Change documents") | Audit/Key user |

## Safe-handling rules (IT-specific)
- **Never** advise debugging-to-change data, direct table edits (SE16N edit mode, `&SAP_EDIT`), or sharing user IDs/passwords.
- Authorization fixes: give the **minimum** role/authorization object needed; request via change process; check **SoD** conflicts (GRC/SUIM) with the business owner; no `SAP_ALL`/`SAP_NEW` to solve a single error.
- Config (SPRO) and transports: DEV → QAS test → PRD via approved transport; document the change request.
- Mass changes (LSMW/migration tools/batch input): test in QAS with a copy of the data; keep rollback plan.
- Confidential data (HR/payroll, bank details): access only per role, don't copy into chat/tickets.

## Escalation template (give the user a ready ticket)
```
Hệ thống/Client: S/4HANA PRD 100      Người dùng: <ID>
Module/T-code/App: <…>                 Thời điểm: <dd/mm/yyyy hh:mm>
Mô tả: <hành động đang làm → kết quả mong đợi → kết quả thực tế>
Thông báo lỗi: <text + class/number>   Chứng từ liên quan: <số, không kèm số tiền/tên>
Đã thử: <SU53 / kiểm tra khóa / dữ liệu gốc …>   Thay đổi gần đây: <…>
Mức ảnh hưởng: <1 người / nhóm / toàn bộ>   Gửi: <Basis | Security | Functional consultant | ABAP>
```

## Typical decision tree
Error appears → authorization? (SU53) → data? (master/status/period/blocks) → config? (consultant) → technical? (ST22/SLG1/SM37/SM12/interfaces) → transport/change regression? (what changed last) → escalate with template.
