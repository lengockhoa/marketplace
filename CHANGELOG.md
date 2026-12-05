# Changelog

All notable changes to LeNK Marketplace are documented here.
This file follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the marketplace adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Planned
- v1.5.0: real crypto rewrite of `useSession` (httpOnly cookie + Web Crypto HMAC).
- v1.5.0: unify `unic-vue` + `examples/duraone-portal` into a single repo-level package.
- v1.6.0: split `unic-vue/SKILL.md` (~1700 lines) into `skills/unic-vue/SKILL.md` + `skills/unic-vue/reference/*.md`.

## [1.8.1] — 2026-12-05

### Fixed
- `unic-sap`: shortened SKILL.md description to satisfy the 500-char lint limit (v1.8.0 shipped with a lint failure).

## [1.8.0] — 2026-12-05

### Added
- `unic-sap`: IT-helpdesk mode — `reference/modules-overview.md` (all SAP modules, owners, triage table) and `reference/it-support.md` (triage questions, support T-codes, safe-handling rules, escalation ticket template).

## [1.7.2] — 2026-12-05

### Changed
- `unic-sap`: tailored to the company's landscape — S/4HANA default, focus on SD / MM / FI-CO; new `reference/s4hana-sd-mm-fico.md` (ECC→S/4 changes, troubleshooting patterns per module, integration points, questions to ask).

## [1.7.1] — 2026-12-05

### Added
- `unic-sap`: `reference/processes.md` (P2P, O2C, R2R, master-data flows) and `reference/resources.md` (official verification sources + reviewed external SAP skill/MCP ecosystem with licence and credential-risk notes); workflow steps for explaining T-codes/screenshots and recommending external tools.

## [1.7.0] — 2026-12-05

### Added
- **`unic-image`** skill: everyday image editing for office work (resize, fit, crop, rotate, enhance, convert, compress to KB limit, watermark, padding, white background). Ships `scripts/imgtool.py` (Pillow only, never overwrites the input). Bundle now ships 13 skills + 5 slash commands.

## [1.6.0] — 2026-12-05

### Added
- **`unic-sap`** skill: SAP advisor for office users — version-aware (ECC / S/4HANA / Business One), safety rules, answer templates for how-to / error / decision, quick reference of well-known T-codes and ECC→S/4 differences. Bundle now ships 12 skills + 5 slash commands.

## [1.5.1] — 2026-12-05

### Added
- `unic-office/templates/make_congvan.py`: stdlib-only generator for a Vietnamese official letter (công văn) `.docx` per NĐ 30/2020 header/footer layout; unfilled fields stay `[CẦN ĐIỀN]`. Referenced from `unic-office` SKILL.md.

## [1.5.0] — 2026-12-05

### Added
- **`unic-office`** skill: office improvement layer on top of the basic docx/xlsx/pptx/pdf skills — Vietnamese administrative documents (NĐ 30/2020 layout), Excel calculation/report model rules, slide design rules, clean UI visuals, output checklists.
- **`unic-research`** skill: business/office research workflow — sourced findings, consolidated statistics, weighted option comparison, clear recommendation with confidence level.
- Bundle now ships 11 skills + 5 slash commands.

## [1.4.3] — 2026-09-05

### Fixed (real Claude Desktop install fix — matches Anthropic's official plugin layout)
- **Restructured plugin to `plugins/unic/` subdirectory**, matching the [official Anthropic marketplace pattern](https://github.com/anthropics/claude-code/tree/main/plugins) where each plugin lives in its own subdirectory and the marketplace entry points to it via `"source": "./plugins/<name>"`. The previous flat layout (`source: "./"`, everything at repo root) is **not** a supported plugin shape — Desktop could discover the marketplace but could not install the plugin, hence the persistent `Plugin couldn't be installed. Try again. (×3)` toast across v1.4.0 / v1.4.1 / v1.4.2.
- **Moved**: `skills/` → `plugins/unic/skills/`, `commands/` → `plugins/unic/commands/`, `hooks/hooks.json` → `plugins/unic/hooks/hooks.json`, `.claude-plugin/plugin.json` → `plugins/unic/.claude-plugin/plugin.json`. (Examples, templates, mcp-servers, scripts, install-plugin-system.sh stay at repo root — they're reference tooling, not plugin content.)
- **marketplace.json**: `"source": "./plugins/unic"`, dropped the invalid `skills[]` / `commands[]` arrays entirely (auto-discovery scans the plugin root for `skills/` and `commands/` directories). Added `$schema` reference and `category: "productivity"`.
- **plugin.json**: simplified to auto-discovery only (no `skills` / `commands` / `hooks` overrides).

### Changed
- **All 5 validator scripts updated** (`validate-manifests.mjs`, `lint-skills.mjs`, `cross-check.mjs`, `sync-version.mjs`, `check-version-sync.mjs`) to look at the new `plugins/unic/` paths.
- **install-plugin-system.sh** (Claude Code CLI fallback) updated to symlink from `plugins/unic/skills/` and `plugins/unic/commands/`.

## [1.4.2] — 2026-09-05

### Fixed (real Claude Desktop install blocker)
- **`.claude-plugin/marketplace.json` schema was wrong.** Plugin entries used a `"components": { "skills": [...], "commands": [...] }` block, which is **not a valid field** in the Claude Code / Desktop marketplace schema. The plugin was discoverable in the Directory (marketplace.json parses) but every install attempt failed with the generic `Plugin couldn't be installed. Try again.` toast — Desktop silently dropped the unknown `components` block and found no skills/commands to install.
  - **Fix**: replaced `components` block with individual `skills: string[]` and `commands: string[]` arrays at the plugin-entry level (per the [official plugin-marketplaces spec](https://code.claude.com/docs/en/plugin-marketplaces#plugin-entry-schema-in-marketplacejson)). Each path is relative to the plugin root and uses `./` prefix as the spec requires.
- **Descriptions**: dropped "Claude Code" mention from `plugin.json` + `marketplace.json` + `registry.json` so Desktop doesn't filter the plugin as a Code-only artifact.

### Changed
- **`scripts/cross-check.mjs`**: rewritten to validate the new flat `skills[]` / `commands[]` schema (was iterating the removed `components` block). Now also checks command parity, not just skill parity.

## [1.4.1] — 2026-09-05

### Fixed (Claude Desktop install blocker)
- **`hooks/hooks.json`**: removed `SessionStart` hooks that referenced `scripts/inject-claude-md.sh` and `scripts/install-agents.sh` (these scripts no longer exist after the v1.2.0 agents→skills restructure). Empty `hooks` block keeps the file present without triggering Desktop's install-error path. Plugin.json no longer points to a hooks file at all.
- **Directory rename `slash-commands/` → `commands/`**: matches Claude Desktop / Claude Code plugin convention (the `commands/` folder at the plugin root is auto-discovered). Updated `.claude-plugin/marketplace.json`, `registry.json`, `scripts/validate-manifests.mjs`, `install-plugin-system.sh`, `README.md`, `CONTRIBUTING.md`.
- **Stale `commands/plugin.md` removed**: the orphan `/plugin` slash command conflicted with the built-in Claude Code `/plugin` command and confused Desktop discovery.

### Changed
- **README rewritten**: install section is now Claude Desktop-first (Add → GitHub URL → Install). Claude Code CLI install moved to a secondary "Option B" section. Added troubleshooting block for the `Plugin couldn't be installed. Try again.` error.

## [1.4.0] — 2026-09-05

## [1.4.0] — 2026-09-05

### Added
- **`skills/unic-api/`** (new skill): full backend HTTP API contract — endpoints (`/select`, `/insert`, `/save`, `/update`, `/hard_delete`, `/sync`, `/upload_more_data`, `/call`, `/user/login`, `/send_email`), conditions grammar (`(in)`, `(like)`, `(between)`, `(or)`), GZIP envelope, schema namespacing (`qas` vs `prd`), and auth flow.
- **`examples/duraone-portal/`** (new example folder): holds the DuraOne Portal-specific `state.duraone.js`, `masterApi.duraone.js`, `userObj.duraone.js` that were previously bundled inside `unic-vue/composables/`.

### Changed
- **unic-vue is now project-agnostic.** The generic stubs (`state.js`, `masterApi.js`, `userObj.js`) no longer hard-code DuraOne URLs, menu structure, or table names. The `baseurl()` function reads from `runtimeConfig.public.apiBase` instead.
- Marketplace, registry, and root plugin.json now list **9 skills** (was 8) — `unic-api` added.

## [1.2.1] — 2026-09-05

### Fixed
- `skills/unic-vue/components/View/Form.vue`: filled the empty 0-byte file with a minimal starter template; `SKILL.md` lines 93/974/1001 now clarify it's a starter.
- `README.md`: rewrote the `Structure` section for the v1.2 umbrella `unic` plugin; removed stale `Librarian` references and the broken `SETUP_LIBRARIAN.md` link.
- `skills/unic-vue/composables/useSession.js`: prepended a `SECURITY NOTES` block documenting the broken obfuscation, module-scope SSR risk, hard-coded `RANDOM_STRING` "salt", and the planned v1.3.0 fix.

## [1.2.0] — 2026-09-05

### Changed
- **Restructure**: converted 6 agents (`agents/{architect,coder,debugger,orchestrator,researcher,security}`) → skills under `skills/unic-{architect,coder,debugger,orchestrator,researcher,security-auditor}/`.
- **Umbrella plugin**: marketplace now ships a single `unic` plugin containing all 8 skills + 5 slash commands, instead of 8 separate plugin entries.
- Deleted the legacy `agents/` folder.
- Renamed root `.claude-plugin/plugin.json` from `lenk-marketplace` to `unic`.

### Added
- `skills/unic-architect/`, `skills/unic-coder/`, `skills/unic-debugger/`, `skills/unic-orchestrator/`, `skills/unic-researcher/`, `skills/unic-security-auditor/` — each with `SKILL.md` (frontmatter + workflow) and `.claude-plugin/plugin.json`.

### Fixed
- `skills/unic-vue/.claude-plugin/plugin.json`: added `keywords`, `homepage`, `repository`.
- Created the missing `skills/unic-sql/.claude-plugin/plugin.json` (root cause of "Skills: 0" in the Plugin Browser UI).
- `skills/unic-vue/composables/useRequest.js`: try/finally for `loading_count` (was stuck forever on error); SSR-safe `atob`/`btoa`; proper error logging; fixed multipart `Content-Type`.
- `skills/unic-vue/composables/indexDBStore.js`: hoisted `to_return` out of the closure (was undefined when `trans.oncomplete` fired); resolves with the full array (was `to_return[0]`); added `opts.replace` flag.
- `skills/unic-vue/composables/utils.js`: `check_is_null_or_blank` handles object/array/Date; `useRouter()` guarded for Vue 3; `t()` properly imported.

## [1.1.0] and earlier

See git history: `git log --oneline -- .claude-plugin/`.
