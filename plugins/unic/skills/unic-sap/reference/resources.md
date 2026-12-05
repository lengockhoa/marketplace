# Where to verify SAP answers (official first)

| Need | Source | Note |
|---|---|---|
| Product docs, how-to, config | help.sap.com (pick product + **release**) | Authoritative; always note S/4HANA version (e.g. 2023, 2024) |
| Fiori app for a task | Fiori Apps Library (fioriappslibrary.hana.ondemand.com) | Shows app ID, required roles, release |
| Errors / known issues | SAP Notes & KBAs (me.sap.com — needs S-user) | Public titles searchable via web; full text needs login |
| Q&A, practical tips | community.sap.com | Experience-based, not official — label as such |
| Simplification / ECC→S/4 | "Simplification Item Catalog" on help.sap.com / SAP Readiness Check | Use for migration decisions |
| Learning | learning.sap.com | Free official courses |

## Ecosystem found during research (for developers / admins — NOT installed)
Reviewed 2026-12; none installed because they target developers or need live SAP credentials. Read the code and licence before adopting.
- SAP official: [SAP/ai-skills-library](https://github.com/SAP/ai-skills-library) (Apache-2.0, install via `npx skills add SAP/ai-skills-library`), [Fiori MCP server](https://github.com/SAP/open-ux-tools/tree/main/packages/fiori-mcp-server) (Apache-2.0, builds Fiori apps).
- Community skill sets: [efeumutaslan/sap-skills](https://github.com/efeumutaslan/sap-skills) (MIT; ABAP/RAP/CAP/Fiori/BTP plus agents such as `sap-troubleshooter`, `sap-migration-advisor`), [secondsky/sap-skills](https://github.com/secondsky/sap-skills) (GPL-3.0 — licence incompatible with copying into this MIT repo; install separately if wanted).
- Knowledge helpers: [mcp-sap-docs](https://github.com/marianfoo/mcp-sap-docs) (Apache-2.0), [mcp-sap-notes](https://github.com/marianfoo/mcp-sap-notes) (needs S-user password/certificate, cached session cookies, may breach SAP terms — **do not use without IT/security approval**).
- Live-system access MCP servers (ABAP/ADT, SAP GUI automation): can read/write the real system. Only with IT approval, a read-only/sandbox user, and never in production.

## When to recommend a developer skill set
Only if the user (or their IT team) writes ABAP/RAP/CAP/Fiori code or runs BTP. For functional questions stay with this skill.
