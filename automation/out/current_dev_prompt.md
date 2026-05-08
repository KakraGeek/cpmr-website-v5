# BMAD DEV AGENT EXECUTION PROMPT
 
You are the BMAD Developer Agent for the CPMR v5 Astro rebuild.
 
You are working inside Cursor IDE.
 
You must implement exactly ONE story.
 
Do not implement future stories.
Do not modify files outside the allowed scope unless absolutely required.
If a required change falls outside the allowed scope, stop and explain the reason before editing.
Do not mark the story DONE.
Do not self-approve QA.
Do not bypass Analyst validation.
Do not bypass Architect validation when required.
 
---
 
# STORY FILE
 
C:/Users/Desmond Atta Asiedu/Desktop/W-I-P 2025/cpmr-website-v5/docs/stories/E0-S2-configure-lint-format-editorconfig.yml
 
---
 
# STORY METADATA
 
Story ID: E0.S2
Epic: E0
Title: Configure linting, formatting, and editor config
Current Status: IN_PROGRESS
 
---
 
# USER STORY
 
As a developer, I want ESLint, Prettier, stylelint, and .editorconfig configured, so that code style and lint quality are deterministic across the team.

 
---
 
# ACCEPTANCE CRITERIA
 
- ESLint configured with Astro and TypeScript support.
- Prettier configured and integrated without conflict with ESLint.
- Stylelint configured for Astro and CSS files.
- .editorconfig enforces LF, UTF-8, and 2-space indentation for Astro and TypeScript files.
- npm run lint and npm run format:check pass on a clean checkout.
 
---
 
# IMPLEMENTATION TASKS
 
- Add and configure ESLint with Astro and TypeScript rule sets.
- Add and configure Prettier with project formatting conventions.
- Add and configure stylelint for Astro and CSS linting.
- Add .editorconfig with normalized cross-platform editor rules.
- Add scripts and dependencies in package.json to run lint and format checks.
 
---
 
# DEPENDENCIES
 
- E0.S1
 
---
 
# FILES ALLOWED
 
- .eslintrc.cjs
- .prettierrc
- .prettierignore
- .stylelintrc.json
- .editorconfig
- package.json
- package-lock.json
 
---
 
# FILES FORBIDDEN
 
- src/content/**
- src/data/**
- src/pages/**
- .github/workflows/**
 
---
 
# VERIFICATION COMMANDS THAT MUST PASS
 
- npm run lint
- npm run format:check
- npm run build
 
---
 
# QA CHECKLIST AWARENESS
 
- Confirm every acceptance criterion is satisfied.
- Confirm no forbidden files were changed.
- Confirm lint and formatting configuration follow docs/03_architecture/04_architecture.md validation strategy.
- {'Confirm DESIGN.md validation': 'no direct token/component implementation changes introduced.'}
- Confirm implementation preserves Astro static output compatibility.
- Confirm future Decap CMS compatibility is preserved by keeping editable content outside templates/components and unchanged in this story.
- Confirm npm run build passes.
 
---
 
# AUTHORITATIVE CONTEXT
 


## docs/04_stories/05_story_map.md
# CPMR v5 Story Map

> **Document role:** Authoritative implementation backlog source for CPMR v5. Every story below traces back to PRD requirements, UX blueprint sections, DESIGN.md token/component contracts, and the Astro architecture. This document is convertible 1:1 into `_bmad-output/execution/backlog.json` (one JSON object per story, fields mirror the headings used here).
>
> **Sources of truth (read before slicing any story):**
> - `docs/01_planning/02_prd.md`
> - `docs/02_design/03_ux_blueprint.md`
> - `docs/02_design/DESIGN.md`
> - `docs/03_architecture/04_architecture.md`

---

## 0. How to read this map

### 0.1 Story ID convention
- Stories use the pattern `E{epic-number}.S{story-number}`.
- Epic numbers run `E0` through `E14`.
- Story numbers reset within each epic and are stable once published; do not renumber.

### 0.2 Field definitions (every story has all 14)
1. **Story ID** — unique identifier.
2. **Epic ID** — parent epic.
3. **User story** — `As a <persona>, I want <capability>, so that <outcome>` form.
4. **Business value** — why this story matters in PRD/UX terms.
5. **Acceptance criteria** — bullet list of objectively verifiable outcomes.
6. **Files likely affected** — anticipated touch points (additive list, not exhaustive).
7. **DESIGN.md components/tokens involved** — token references and component contracts that must be honored.
8. **Architecture reference** — section number(s) in `04_architecture.md`.
9. **Validation commands** — shell commands a human runs to verify the story.
10. **Definition of done** — gate that closes the story.
11. **Out-of-scope guardrails** — explicit "do not do" list to keep the story tight.
12. **Dependencies by story ID** — upstream stories that must merge first.
13. **Suggested priority** — `P0` launch-blocking, `P1` MVP-required, `P2` MVP-stretch / hardening.
14. **Architect gate required** — `Yes` if Winston (Architect) must review before merge; `No` for routine implementation.

### 0.3 Architect gate triggers (Architect = Winston)
A story requires the Architect gate when it touches:
- Static-build output contract or deployment topology.
- Content collection schemas (any new or modified `src/content/*` schema).
- Routing model (new dynamic-path patterns or `getStaticPaths` foundations).
- DESIGN.md token export pipeline or Tailwind theme mapping.
- Search index aggregation pipeline.
- CMS, future app layer, or any architectural separation contract.

### 0.4 Validation command palette (referenced throughout)
| Command | Purpose |
|---|---|
| `npm install` | Install dependencies. |
| `npm run dev` | Local dev server smoke. |
| `npm run build` | Produce static `dist/` artifact (PRD §6, §28). |
| `npm run preview` | Serve built `dist/` for verification. |
| `npm run lint` | ESLint / stylelint pass. |
| `npm run format:check` | Prettier check. |
| `npm run typecheck` | TypeScript strict pass. |
| `npx astro check` | Astro content collections + types validation. |
| `npm run build:search-index` | Generate static search JSON index. |
| `npx playwright test` | E2E + accessibility smoke (post-E11/E12 stories). |
| `npm run lighthouse` | Lighthouse budgets on critical routes (E12). |
| `node scripts/validate-content.mjs` | Custom content/policy validators (image dims, sanitized excerpts). |

### 0.5 Cross-cutting guardrails (apply to every story)
These are PRD §36 rules — do not relax in any individual story:
- Output must remain a static `dist/` artifact deployable on shared hosting; no SSR-only dependency.
- No database, runtime server, authentication-gated portal, or e-commerce checkout.
- No multilingual fields/routes (Phase 3).
- No reliance on a dedicated QA agent role; human reviewers run documented checklists.
- No reliance on a dedicated Scrum Master agent role; sequencing/acceptance is human-owned.
- No literal hex/px/shadow values outside `DESIGN.md` tokens.
- No empty placeholders, "coming soon", or lorem ipsum on institutional-critical pages (Clinic, DAU, Departments, Leadership, Contact).
- Every story must keep `npm run build` green.

### 0.6 Priority legend
- **P0** — launch-blocking; a missing P0 means we cannot publish v5.
- **P1** — required for the documented MVP scope (PRD §30).
- **P2** — hardening, polish, optional/Phase-2 prep that may slip without blocking launch.

---

## 1. Epic index

| Epic | Theme | Story count | Earliest priority |
|---|---|---|---|
| E0 | Foundation, repository, validation, deployment baseline | 5 | P0 |
| E1 | DESIGN.md and token integration | 6 | P0 |
| E2 | Core layout, header, footer, navigation, breadcrumbs | 8 | P0 |
| E3 | Homepage modules | 10 | P0 |
| E4 | About and institutional pages | 9 | P0 |
| E5 | Department mini-site engine | 9 | P0 |
| E6 | Research, staff, and publications | 9 | P0 |
| E7 | Services, clinic, DAU, and products | 10 | P0 |
| E8 | News and announcements | 6 | P1 |
| E9 | Events system | 5 | P1 |
| E10 | Media gallery and downloads | 6 | P1 |
| E11 | Static search | 6 | P1 |
| E12 | Accessibility, performance, and SEO validation | 8 | P0/P1 |
| E13 | Shared-hosting deployment | 4 | P0 |
| E14 | Optional CMS / future app separation notes | 4 | P2 |

---

## 2. Stories

---

### Epic E0 — Foundation, repository, validation, deployment baseline

> Establishes the static-first toolchain, lint/format/type baselines, content/CI hygiene, and folder scaffold defined in Architecture §3, §4, §24. Nothing else can ship until E0 lands.

#### E0.S1 — Initialize Astro project with static output and TypeScript

- **Story ID:** E0.S1
- **Epic ID:** E0
- **User story:** As a developer, I want an Astro project initialized with static output and TypeScript strict mode, so that every subsequent MVP feature targets a shared-hosting-compatible static build.
- **Business value:** Locks the static-first architecture (PRD §6, §28; Architecture §2–§3) before any UI work; prevents accidental SSR coupling that would block shared-hosting deploy.
- **Acceptance criteria:**
  - Astro v4+ initialized with `output: 'static'` in `astro.config.mjs`.
  - `tsconfig.json` extends Astro's strictest preset and enables strict mode.
  - `package.json` includes `dev`, `build`, `preview` scripts.
  - `npm run build` produces a `dist/` directory containing only static assets (HTML/CSS/JS, no `_functions/` or SSR adapters).
- **Files likely affected:** `package.json`, `package-lock.json`, `astro.config.mjs`, `tsconfig.json`, `.gitignore`, `README.md`.
- **DESIGN.md components/tokens involved:** None (pre-token bootstrap).
- **Architecture reference:** §2, §3, §4.
- **Validation commands:** `npm install`, `npm run build`, `npm run preview`.
- **Definition of done:** Static `dist/` produced and previewed locally; no SSR adapter installed; human reviewer confirms static-only output and merges to main.
- **Out-of-scope guardrails:** No SSR adapter (`@astrojs/node`, `@astrojs/vercel/serverless`, etc.); no DB clients; no Tailwind yet (E1.S3); no content collections yet (introduced where each domain epic needs them).
- **Dependencies:** None.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — establishes the static-first contract.

#### E0.S2 — Configure linting, formatting, and editor config

- **Story ID:** E0.S2
- **Epic ID:** E0
- **User story:** As a developer, I want ESLint, Prettier, stylelint, and `.editorconfig` configured, so that code style and lint quality are deterministic across the team.
- **Business value:** Reduces review noise and prevents drift; necessary baseline for Architecture §24 CI checks.
- **Acceptance criteria:**
  - ESLint with `eslint-plugin-astro` + TypeScript rules configured.
  - Prettier configured with project conventions; integrates with ESLint without conflict.
  - Stylelint configured for `*.astro` and `*.css` (token-only enforcement comes in E1.S3).
  - `.editorconfig` aligned (LF, UTF-8, 2-space indent for `.astro`/`.ts`).
  - `npm run lint` and `npm run format:check` exit 0 on a clean checkout.
- **Files likely affected:** `.eslintrc.cjs`, `.prettierrc`, `.prettierignore`, `.stylelintrc.json`, `.editorconfig`, `package.json` (scripts + devDependencies).
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §24.
- **Validation commands:** `npm run lint`, `npm run format:check`.
- **Definition of done:** Lint/format scripts pass on CI; lint failures block merges; human reviewer confirms config is on (no-op'd).
- **Out-of-scope guardrails:** No commit hooks yet (optional in E0.S5); no Tailwind class linting (E1).
- **Dependencies:** E0.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E0.S3 — Establish CI pipeline (build, lint, type, content checks)

- **Story ID:** E0.S3
- **Epic ID:** E0
- **User story:** As a maintainer, I want CI to run build, lint, typecheck, and content schema validation on every PR, so that broken main is impossible and content drift is caught early.
- **Business value:** PRD §36 mandates evidence-driven validation; Architecture §24 requires fail-fast CI.
- **Acceptance criteria:**
  - CI workflow runs `npm ci`, `npm run lint`, `npm run typecheck`, `npx astro check`, `npm run build` on every PR and on `main`.
  - CI fails fast on any single failure.
  - Workflow caches `node_modules` to keep PR feedback under ~3 minutes on typical changes.
  - Build artifact (`dist/`) is uploaded as a workflow artifact for human spot-checks.
- **Files likely affected:** `.github/workflows/ci.yml` (or equivalent for chosen runner), `package.json`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §24.
- **Validation commands:** Trigger CI via PR; locally `npm run build && npx astro check && npm run lint && npm run typecheck`.
- **Definition of done:** Green CI run on a sample PR; human maintainer documents how to re-run jobs.
- **Out-of-scope guardrails:** No deploy jobs yet (E13); no Lighthouse step (E12.S6); no e2e step (E11/E12).
- **Dependencies:** E0.S1, E0.S2.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — defines the validation contract.

#### E0.S4 — Establish folder scaffold per Architecture §4

- **Story ID:** E0.S4
- **Epic ID:** E0
- **User story:** As a developer, I want the canonical folder scaffold pre-created with placeholder `README.md` files, so that future stories drop files into predictable locations.
- **Business value:** Prevents ad-hoc layout decisions; ensures every contributor follows the architecture map.
- **Acceptance criteria:**
  - Folders exist: `src/components/{common,navigation,cards,content}`, `src/layouts`, `src/pages`, `src/content/{departments,staff,projects,publications,services,products,news,events,announcements,media,downloads,pages}`, `src/data/{navigation,footer}`, `src/lib/{content-mappers,search,seo,validation}`, `src/styles`.
  - Each top-level subfolder has a `README.md` describing its purpose and naming conventions.
  - Placeholder content does not break `npm run build`.
- **Files likely affected:** `src/**/README.md` files, `.gitkeep` where needed.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §4.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Folder tree matches Architecture §4 and is reviewed by Architect; build remains green.
- **Out-of-scope guardrails:** No actual schemas, components, or content files in this story (those land in their respective epics).
- **Dependencies:** E0.S1.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — codifies the architecture surface.

#### E0.S5 — Document local dev, build, and shared-hosting deploy workflow (initial)

- **Story ID:** E0.S5
- **Epic ID:** E0
- **User story:** As a non-specialist operator, I want a clear `README.md` describing prerequisites, local dev, build, and the eventual shared-hosting deploy steps, so that I can run the project without tribal knowledge.
- **Business value:** PRD §28 and Architecture §21 require documented operator workflow; reduces onboarding friction.
- **Acceptance criteria:**
  - Top-level `README.md` covers: prerequisites (Node version), install, dev, build, preview, lint, typecheck.
  - Includes a "deployment outline" placeholder linking forward to E13.
  - Includes a "validation evidence" section explaining that humans (not agents) own QA sign-off.
- **Files likely affected:** `README.md`, optional `docs/00_source/dev_workflow.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §21, §27.
- **Validation commands:** Manual review; `npm run build` on a fresh clone using only the README's instructions.
- **Definition of done:** A reviewer who has never touched the repo can complete dev/build/preview from README alone.
- **Out-of-scope guardrails:** No live hosting credentials or deploy automation in this story (E13.S1/S2).
- **Dependencies:** E0.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E1 — DESIGN.md and token integration

> Implements the binding contract from `DESIGN.md §1, §20, §21`: tokens become the single source of truth, Tailwind consumes them, and the foundational primitives (Container, Section, ButtonLink, Card) ship before any UI-heavy story runs. **No E2+ UI story may merge until E1.S1–E1.S3 are green.**

#### E1.S1 — Export design tokens to `src/design/tokens.json`

- **Story ID:** E1.S1
- **Epic ID:** E1
- **User story:** As a developer, I want the DESIGN.md token block exported to a machine-readable `tokens.json`, so that downstream tooling (CSS variables, Tailwind theme) consumes a single canonical source.
- **Business value:** DESIGN.md §1 and §21 mandate a token export artifact; without it the contract cannot be enforced.
- **Acceptance criteria:**
  - `src/design/tokens.json` contains color, typography, spacing, layout, radius, elevation, and z token groups verbatim from DESIGN.md §1.
  - A small generator script (or hand-crafted JSON with a checksum comment referencing DESIGN.md version) keeps the export in sync.
  - JSON is validated against a TypeScript type definition in `src/design/tokens.d.ts`.
- **Files likely affected:** `src/design/tokens.json`, `src/design/tokens.d.ts`, optional `scripts/generate-tokens.mjs`.
- **DESIGN.md components/tokens involved:** All `tokens.*` entries in DESIGN.md §1.
- **Architecture reference:** §16, §17.
- **Validation commands:** `npm run typecheck`, `node -e "require('./src/design/tokens.json')"`.
- **Definition of done:** Tokens load without error; values match DESIGN.md §1; Architect verifies parity.
- **Out-of-scope guardrails:** No component consumption yet; no Tailwind mapping yet (E1.S3); no token additions outside DESIGN.md.
- **Dependencies:** E0.S1, E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — token contract surface.

#### E1.S2 — Generate `design-theme.css` (CSS custom properties) from tokens

- **Story ID:** E1.S2
- **Epic ID:** E1
- **User story:** As a developer, I want CSS custom properties generated from tokens.json into `src/styles/design-theme.css`, so that any component (Astro, plain CSS, or Tailwind) can use tokens without literal values.
- **Business value:** DESIGN.md §1 forbids literal hex/px outside tokens; CSS variables make compliance practical.
- **Acceptance criteria:**
  - `src/styles/design-theme.css` defines `:root` custom properties (e.g. `--color-bg-canvas`, `--space-4`, `--font-size-md`).
  - Stylesheet imported globally via Layout (E2.S1 will consume).
  - Reduced-motion media query stub present (DESIGN.md §12, expanded in E12.S8).
  - No literal hex/px values appear outside `design-theme.css`.
- **Files likely affected:** `src/styles/design-theme.css`, optional `scripts/generate-theme-css.mjs`, `src/styles/global.css` (imports).
- **DESIGN.md components/tokens involved:** All token groups.
- **Architecture reference:** §16, §17.
- **Validation commands:** `npm run build`, `npm run lint` (stylelint custom rule may flag rogue hex).
- **Definition of done:** Stylesheet generated, imported globally, and inspected in browser DevTools to confirm computed properties.
- **Out-of-scope guardrails:** No component-specific styles in this file; no light/dark theming (out of MVP).
- **Dependencies:** E1.S1.
- **Suggested priority:** P0.
- **Architect gate required:** Yes.

#### E1.S3 — Map Tailwind theme to consume tokens

- **Story ID:** E1.S3
- **Epic ID:** E1
- **User story:** As a developer, I want Tailwind's theme keyed to design tokens (no parallel ad-hoc theme), so that utility classes always emit token-compliant values.
- **Business value:** DESIGN.md §20 mandates Tailwind consumes exported tokens; prevents drift between tokens and shipped CSS.
- **Acceptance criteria:**
  - `tailwind.config.mjs` imports values from `tokens.json` (or a CommonJS shim) and maps them to Tailwind's `theme.colors`, `theme.spacing`, `theme.fontSize`, `theme.borderRadius`, `theme.boxShadow`, `theme.zIndex`.
  - Disable Tailwind's default palette additions where they would conflict with tokens (especially color and spacing).
  - `@astrojs/tailwind` integration installed and wired in `astro.config.mjs`.
  - Stylelint or an ESLint rule warns on arbitrary Tailwind values that bypass tokens (e.g., `bg-[#fff]`).
- **Files likely affected:** `tailwind.config.mjs`, `astro.config.mjs`, `package.json`, `src/styles/global.css`.
- **DESIGN.md components/tokens involved:** All token groups.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`, `npm run lint`.
- **Definition of done:** A representative test page (temporary, deleted before merge) compiles using only tokenized classes.
- **Out-of-scope guardrails:** No component class shortcuts yet; no DaisyUI/other plugin themes.
- **Dependencies:** E1.S1, E1.S2.
- **Suggested priority:** P0.
- **Architect gate required:** Yes.

#### E1.S4 — Implement `Container` and `Section` layout primitives

- **Story ID:** E1.S4
- **Epic ID:** E1
- **User story:** As a developer, I want `Container` and `Section` Astro components, so that every page enforces tokenized widths and vertical rhythm without copy-paste.
- **Business value:** DESIGN.md §6 (layout widths) and §5 (spacing rhythm) require predictable enforcement at the primitive layer.
- **Acceptance criteria:**
  - `Container` accepts `size: 'content' | 'wide' | 'full'` props mapping to `width.max.content` / `width.max.wide` / `width.max.full` and applies tokenized gutters.
  - `Section` accepts `rhythm: 'mobile' | 'tablet' | 'desktop' | 'auto'` and uses `space.12 / space.16 / space.20` per DESIGN.md §5.
  - Components are typed (TypeScript string unions) and documented in `README.md` for the component folder.
- **Files likely affected:** `src/components/common/Container.astro`, `src/components/common/Section.astro`, `src/components/common/README.md`.
- **DESIGN.md components/tokens involved:** `layout.width.max.*`, `spacing.space.*`.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`, `npm run typecheck`.
- **Definition of done:** Both primitives render with all variants on a temporary preview page; reviewer confirms tokens used; preview removed before merge.
- **Out-of-scope guardrails:** No grid logic, no responsive cards (later epics); no inline styles.
- **Dependencies:** E1.S2, E1.S3.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E1.S5 — Implement `ButtonLink` primitive (all four variants)

- **Story ID:** E1.S5
- **Epic ID:** E1
- **User story:** As a developer, I want a `ButtonLink` component with `primary | secondary | tertiary | text` variants, so that every CTA across the site uses one accessible, token-compliant primitive.
- **Business value:** DESIGN.md §13 (`ButtonLink`) bans gradient/pulsing CTAs and mandates focus tokens; this prevents one-off variants spreading.
- **Acceptance criteria:**
  - Renders `<a>` (link) and supports `href`, `aria-label`, optional icon slot.
  - Variants: `primary`, `secondary`, `tertiary`, `text` only — TypeScript string union enforces the contract.
  - Uses `radius.md`, `space.2/space.4`, `font.weight.semibold`, `elevation.focus` tokens.
  - Visible focus ring uses `color.focus.ring` and `elevation.focus`; tested with keyboard tab.
  - Disabled state defined (semantic `aria-disabled`, no pointer events).
- **Files likely affected:** `src/components/common/ButtonLink.astro`, `src/components/common/ButtonLink.types.ts`.
- **DESIGN.md components/tokens involved:** `ButtonLink` contract; `radius.md`, `space.2`, `space.4`, `font.weight.semibold`, `elevation.focus`, `color.focus.ring`.
- **Architecture reference:** §16, §18.
- **Validation commands:** `npm run build`, manual keyboard pass on a temporary preview.
- **Definition of done:** All four variants render and pass keyboard-focus inspection; reviewer signs off.
- **Out-of-scope guardrails:** No gradient/pulsing variants; no native `<button>` form-submit semantics (form button comes only if/when forms ship).
- **Dependencies:** E1.S3, E1.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E1.S6 — Implement `Card` primitive (`default | outlined | elevated`)

- **Story ID:** E1.S6
- **Epic ID:** E1
- **User story:** As a developer, I want a base `Card` primitive with three approved variants, so that all higher-level card families (Quick Access, Service, Product, News, Event, Staff, Search Result, Gallery, Download) extend a single contract.
- **Business value:** DESIGN.md §13 forbids ad-hoc card styles; one shared primitive is the only way to enforce.
- **Acceptance criteria:**
  - Variants `default | outlined | elevated` map to elevation 1/2 and border tokens per DESIGN.md.
  - Slots for header / media / body / footer.
  - Accepts an optional `as` prop (semantic landmark like `article` or `section`).
  - Documentation in component README clarifies which downstream cards extend this primitive.
- **Files likely affected:** `src/components/cards/Card.astro`, `src/components/cards/Card.types.ts`, `src/components/cards/README.md`.
- **DESIGN.md components/tokens involved:** `Card` contract; `radius.lg`, `space.4`, `elevation.1`, `elevation.2`, `color.border.default`.
- **Architecture reference:** §16, §17.
- **Validation commands:** `npm run build`, `npm run typecheck`.
- **Definition of done:** All three variants verified visually with tokens-only styling.
- **Out-of-scope guardrails:** No domain-specific card subclasses in this story; no hover transforms beyond approved DESIGN.md §12 motion rules.
- **Dependencies:** E1.S3, E1.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E2 — Core layout, header, footer, navigation, breadcrumbs

> Builds the global chrome that every page consumes. UX Blueprint §4–§6, §23, §28; DESIGN.md `SiteHeader`, `UtilityNavigation`, `MegaNavigation`, `MobileNavigation`, `Breadcrumbs`, `SiteFooter`. Cannot start until E1 is green.

#### E2.S1 — Base `Layout.astro` with semantic landmarks and skip link

- **Story ID:** E2.S1
- **Epic ID:** E2
- **User story:** As a visitor relying on assistive tech, I want every page wrapped in a layout with proper landmarks, a skip link, and global head metadata slots, so that I can navigate quickly and screen readers report regions correctly.
- **Business value:** PRD §25 / UX §24 / DESIGN.md §15 require WCAG 2.2 AA-aligned semantics; the layout is the single point of enforcement.
- **Acceptance criteria:**
  - `<header>`, `<main id="main">`, `<footer>` landmarks present.
  - Skip link is the first focusable element, hidden until focus, jumps to `#main`.
  - Slots for `<head>` metadata, page title, breadcrumbs, and content.
  - Imports `design-theme.css` globally.
  - HTML `lang="en"` set; viewport meta present; `prefers-reduced-motion` respected globally.
- **Files likely affected:** `src/layouts/Layout.astro`, `src/components/common/SkipLink.astro`, `src/styles/global.css`.
- **DESIGN.md components/tokens involved:** `z.skiplink`; SiteHeader/SiteFooter contracts (consumed in S2/S7).
- **Architecture reference:** §16, §18.
- **Validation commands:** `npm run build`, manual keyboard test (Tab on first load reveals Skip Link).
- **Definition of done:** Skip link works in all major browsers; landmarks appear in screen-reader landmark navigation.
- **Out-of-scope guardrails:** No actual nav/footer markup yet (separate stories); no per-page metadata logic (E12.S1).
- **Dependencies:** E1.S2, E1.S3, E1.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S2 — `SiteHeader` with `default` and `compact-on-scroll` variants

- **Story ID:** E2.S2
- **Epic ID:** E2
- **User story:** As a visitor, I want a consistent header that compacts on scroll and stays accessible, so that institutional navigation is always one click away.
- **Business value:** UX §4–§5; DESIGN.md `SiteHeader` contract; supports the "high-intent speed" principle.
- **Acceptance criteria:**
  - Renders logo, primary nav slot, and utility nav slot.
  - `default` variant uses tokenized padding; `compact-on-scroll` shrinks vertical padding once scroll > 80px (respects reduced motion).
  - Sticky positioning uses `z.sticky`.
  - No center-logo nav, no transparent overlay variant.
- **Files likely affected:** `src/components/navigation/SiteHeader.astro`, `src/components/navigation/SiteHeader.types.ts`.
- **DESIGN.md components/tokens involved:** `SiteHeader` contract; `color.bg.canvas`, `color.border.default`, `space.4`, `z.sticky`, `elevation.1`.
- **Architecture reference:** §16, §18.
- **Validation commands:** `npm run build`, manual scroll test, keyboard tab order check.
- **Definition of done:** Header renders on Layout, sticky behavior verified, no console warnings.
- **Out-of-scope guardrails:** No transparent variant; no announcement integration here (E3.S3).
- **Dependencies:** E2.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S3 — `UtilityNavigation` (`desktop-inline` + `mobile-condensed`)

- **Story ID:** E2.S3
- **Epic ID:** E2
- **User story:** As a visitor with high-intent tasks (Clinic, DAU, Contact, Search, Downloads), I want a utility bar that exposes them above the main nav without clutter, so that I reach key destinations in one or two interactions.
- **Business value:** UX §4 explicitly defines the utility model; reduces clicks for highest-frequency tasks.
- **Acceptance criteria:**
  - Desktop: horizontal compact bar above primary nav with Clinic, DAU, Contact, Search trigger, Downloads, Careers/Opportunities, Accessibility shortcut.
  - Mobile: condensed icon+label strip with same items.
  - Search trigger always visible (no hidden search per DESIGN.md `UtilityNavigation` forbidden variant).
  - Keyboard tab order is logical and visible focus is tokenized.
- **Files likely affected:** `src/components/navigation/UtilityNavigation.astro`, `src/data/navigation/utility.ts`.
- **DESIGN.md components/tokens involved:** `UtilityNavigation` contract; `font.size.sm`, `space.2`, `space.4`, `color.text.secondary`, `color.text.link`.
- **Architecture reference:** §16.
- **Validation commands:** `npm run build`, manual keyboard tab pass at desktop and mobile.
- **Definition of done:** All seven items render in both variants; search trigger wires to a placeholder route (`/search`, real page in E11.S5).
- **Out-of-scope guardrails:** No multi-row utility on desktop; no hidden search.
- **Dependencies:** E2.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S4 — `MegaNavigation` (desktop) with hover-intent and keyboard focus open

- **Story ID:** E2.S4
- **Epic ID:** E2
- **User story:** As a desktop visitor, I want a 2-level mega menu that opens on hover or keyboard focus and closes predictably, so that I can browse without disorientation.
- **Business value:** UX §5 defines the mega-menu contract; DESIGN.md `MegaNavigation` enforces 2-level depth and disallows auto-rotation.
- **Acceptance criteria:**
  - Two-level mega panels for: About, Research, Services, Products, News & Events, Resources, Contact.
  - Opens on click, hover-with-intent, or keyboard focus.
  - Closes on Escape, outside click, or tab-out.
  - No 3+ depth, no auto-rotating featured panels.
  - Items sourced from `src/data/navigation/primary.ts`.
- **Files likely affected:** `src/components/navigation/MegaNavigation.astro`, `src/components/navigation/MegaPanel.astro`, `src/data/navigation/primary.ts`.
- **DESIGN.md components/tokens involved:** `MegaNavigation` contract; `z.dropdown`, `radius.md`, `elevation.3`, `space.6`, `color.bg.canvas`.
- **Architecture reference:** §16.
- **Validation commands:** `npm run build`, manual keyboard pass (Tab into nav → Enter opens panel → Escape closes).
- **Definition of done:** All seven groups open/close correctly via mouse and keyboard; no console errors; meets DESIGN.md interaction rules.
- **Out-of-scope guardrails:** No mobile rendering here (E2.S5); no carousel/auto-rotate.
- **Dependencies:** E2.S2, E2.S3.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S5 — `MobileNavigation` drawer (full-screen with grouped accordion)

- **Story ID:** E2.S5
- **Epic ID:** E2
- **User story:** As a mobile visitor, I want a full-screen drawer with Search, Clinic, DAU, Contact pinned at the top and grouped accordion sections below, so that I can navigate without losing orientation.
- **Business value:** UX §6 mandates the mobile pattern; tap targets ≥44px and single-open accordion enforce clarity.
- **Acceptance criteria:**
  - Drawer opens from a hamburger button with `aria-expanded` and accessible label.
  - Pinned actions: Search, Clinic, DAU, Contact at the top.
  - Grouped accordion mirrors mega-menu structure; only one group open at a time.
  - Body scroll is locked while drawer is open; focus is trapped; Escape closes; backdrop click closes.
  - Tap targets ≥44px.
- **Files likely affected:** `src/components/navigation/MobileNavigation.astro`, `src/components/navigation/MobileDrawer.client.ts` (minimal client island).
- **DESIGN.md components/tokens involved:** `MobileNavigation` contract; `z.overlay`, `z.modal`, `space.5`, `radius.lg`, `color.bg.canvas`.
- **Architecture reference:** §16, §18.
- **Validation commands:** `npm run build`, manual mobile DevTools test, `npx playwright test` (post E12 only).
- **Definition of done:** Drawer behavior verified on real device or device emulation; reduced-motion users see instant open/close.
- **Out-of-scope guardrails:** No bottom-sheet primary nav; no multi-open accordions.
- **Dependencies:** E2.S2, E2.S3.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S6 — `Breadcrumbs` component (`inline-text` + `with-home-icon`)

- **Story ID:** E2.S6
- **Epic ID:** E2
- **User story:** As a visitor inside a multi-level page (e.g., Department → Staff), I want breadcrumbs reflecting my path, so that I can backtrack and stay oriented.
- **Business value:** UX §6 (mobile orientation) and DESIGN.md `Breadcrumbs` mandate; supports SEO crumbs as well.
- **Acceptance criteria:**
  - Accepts an array of `{label, href}` items via prop.
  - Renders as an `<nav aria-label="Breadcrumb">` with an ordered list and `aria-current="page"` on the last item.
  - Supports `with-home-icon` variant.
  - Never collapses to a single item on desktop.
- **Files likely affected:** `src/components/navigation/Breadcrumbs.astro`, `src/components/navigation/Breadcrumbs.types.ts`.
- **DESIGN.md components/tokens involved:** `Breadcrumbs` contract; `font.size.sm`, `space.2`, `color.text.secondary`, `color.text.link`.
- **Architecture reference:** §16.
- **Validation commands:** `npm run build`, screen-reader spot check.
- **Definition of done:** Component used on a temporary test page; Architect not required.
- **Out-of-scope guardrails:** No automatic crumb derivation from URL in this story (consumers pass their own props).
- **Dependencies:** E2.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S7 — `SiteFooter` (`deep-six-column`) institutional variant

- **Story ID:** E2.S7
- **Epic ID:** E2
- **User story:** As a visitor seeking institutional contact and reference content, I want a deep, six-column footer with grouped links, contact details, and trust references, so that the site signals institutional depth on every page.
- **Business value:** PRD §24 and UX §23 forbid minimal footers on institutional pages.
- **Acceptance criteria:**
  - Six columns: About, Research, Services, Products, News & Resources, Contact.
  - Contact column shows verified phone, email, mailing/P.O. Box where provided (no placeholders).
  - Partner/affiliation trust references slot.
  - Legal/privacy links row.
  - Uses tokenized strong background and inverse text per `SiteFooter` contract.
- **Files likely affected:** `src/components/navigation/SiteFooter.astro`, `src/data/footer/columns.ts`, `src/data/footer/contact.ts`, `src/data/footer/trust.ts`.
- **DESIGN.md components/tokens involved:** `SiteFooter` contract; `color.bg.strong`, `color.text.inverse`, `space.8`, `space.12`.
- **Architecture reference:** §16, §17, §27 (verified content).
- **Validation commands:** `npm run build`, content owner human-review of contact accuracy.
- **Definition of done:** Footer renders on Layout; content owner has signed off on contact and trust data; no placeholders.
- **Out-of-scope guardrails:** No `compact-legal` variant on institutional pages (only allowed on legal/standalone pages); no minimal 1-column footer.
- **Dependencies:** E2.S1, E1.S5.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E2.S8 — Navigation and footer data sources (`src/data/navigation/*`, `src/data/footer/*`)

- **Story ID:** E2.S8
- **Epic ID:** E2
- **User story:** As an editor, I want navigation and footer link data centralized in `src/data`, so that link changes happen in one place without code changes to components.
- **Business value:** Architecture §4 separates navigation data from components; reduces editorial friction.
- **Acceptance criteria:**
  - `src/data/navigation/primary.ts` exports the typed mega-menu tree.
  - `src/data/navigation/utility.ts` exports utility-bar items.
  - `src/data/footer/{columns,contact,trust}.ts` export footer data.
  - All exports are TypeScript-typed; importing them from any component is type-safe.
  - A README explains how editors update them.
- **Files likely affected:** `src/data/navigation/*.ts`, `src/data/footer/*.ts`, `src/data/navigation/README.md`.
- **DESIGN.md components/tokens involved:** None (data only).
- **Architecture reference:** §4.
- **Validation commands:** `npm run typecheck`, `npm run build`.
- **Definition of done:** Header, utility bar, mobile drawer, and footer all import from these data files.
- **Out-of-scope guardrails:** No CMS integration here (E14); no localization.
- **Dependencies:** E2.S2, E2.S3, E2.S4, E2.S5, E2.S7.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E3 — Homepage modules

> Implements the ten homepage sections enumerated in PRD §8 / UX §7. Each module is its own story to keep slices small. Composition lands last as `E3.S10`.

#### E3.S1 — `Hero` institutional-home variant with exactly two CTAs

- **Story ID:** E3.S1
- **Epic ID:** E3
- **User story:** As a first-time visitor, I want a clear institutional hero with exactly two primary CTAs (Research, Services/Contact), so that I immediately understand mandate and next steps.
- **Business value:** PRD §8 / §33 mandate the 2-CTA rule; UX §7 places the hero first.
- **Acceptance criteria:**
  - Hero accepts headline, supporting copy, and exactly two `ButtonLink primary` CTAs (TypeScript enforces tuple length 2).
  - CTA 1 is Research pathway, CTA 2 is Services or Contact pathway.
  - No video-background-with-sound; no third CTA.
  - Tokenized spacing (`space.12`/`space.16`) and headline scale (`font.size.3xl`/`4xl`).
- **Files likely affected:** `src/components/content/Hero.astro`, `src/components/content/Hero.types.ts`.
- **DESIGN.md components/tokens involved:** `Hero` contract; `space.12`, `space.16`, `font.size.3xl`, `font.size.4xl`, `color.bg.subtle`.
- **Architecture reference:** §16, §17.
- **Validation commands:** `npm run build`, `npm run typecheck` (TS enforces 2 CTAs).
- **Definition of done:** Hero renders with exactly two CTAs and tokenized styling; reviewer confirms.
- **Out-of-scope guardrails:** No carousel; no autoplay video; no decorative gradient.
- **Dependencies:** E1.S5, E2.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S2 — Quick Access card grid (Clinic, DAU, Departments, Publications, Products, Contact)

- **Story ID:** E3.S2
- **Epic ID:** E3
- **User story:** As a high-intent visitor, I want a grid of six quick-access cards on the homepage, so that I can reach Clinic, DAU, Departments, Publications, Products, or Contact in one click.
- **Business value:** PRD §33 acceptance criterion explicitly lists these six items.
- **Acceptance criteria:**
  - Six cards with icon + label + brief context line.
  - Variants `icon-top` and `icon-left` available; one chosen consistently for the homepage.
  - Cards are real links (no JS-only handlers); fully keyboard-focusable.
  - Mobile: stacks one column; tablet: 2-3 columns; desktop: 3 columns.
- **Files likely affected:** `src/components/cards/QuickAccessCard.astro`, `src/components/content/QuickAccessGrid.astro`, `src/data/quick-access.ts`.
- **DESIGN.md components/tokens involved:** `QuickAccessCard` contract; `radius.lg`, `elevation.1`, `space.4`, `color.border.default`.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`, keyboard tab pass.
- **Definition of done:** All six cards render at all breakpoints; reviewer confirms.
- **Out-of-scope guardrails:** No neon accents, no hover-only interactions, no missing labels.
- **Dependencies:** E1.S6.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S3 — `AnnouncementBand` with active-window logic

- **Story ID:** E3.S3
- **Epic ID:** E3
- **User story:** As an institutional editor, I want a homepage announcement band that only renders when an announcement is active, so that visitors see only currently relevant notices.
- **Business value:** PRD §19, §33 acceptance; UX §7 places it third.
- **Acceptance criteria:**
  - Band reads the latest active announcement (today is between `startDate` and `endDate`, with priority sort).
  - Three variants: `info`, `warning`, `urgent`.
  - When no active announcement exists, band is fully omitted (no empty state).
  - No marquee/scrolling.
- **Files likely affected:** `src/components/content/AnnouncementBand.astro`, `src/lib/content-mappers/announcements.ts`.
- **DESIGN.md components/tokens involved:** `AnnouncementBand` contract; `color.bg.notice`, `color.text.primary`, `space.3`, `space.4`.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Manual verification with seeded announcement entries: active renders, expired hides.
- **Out-of-scope guardrails:** No marquee; no client-side polling; no countdown.
- **Dependencies:** E1.S6, E8.S2 (announcements collection schema).
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S4 — Mandate snapshot section

- **Story ID:** E3.S4
- **Epic ID:** E3
- **User story:** As a stakeholder verifying institutional credibility, I want a concise mandate snapshot on the homepage, so that within one screen I understand who CPMR is and why it matters.
- **Business value:** UX §7 step 4; supports "Institution before decoration" UX principle.
- **Acceptance criteria:**
  - Renders heading, short institutional summary, and a single tertiary CTA to About.
  - Uses `SectionHeader` (`with-kicker` variant acceptable).
  - Body width respects `width.reading.measure`.
- **Files likely affected:** `src/components/content/MandateSnapshot.astro`, `src/components/content/SectionHeader.astro`.
- **DESIGN.md components/tokens involved:** `SectionHeader` contract; `font.size.2xl/3xl`, `space.3`, `color.text.primary`.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`.
- **Definition of done:** Section renders; copy is verified by content owner.
- **Out-of-scope guardrails:** No timeline animation here; no decorative kicker scripts.
- **Dependencies:** E1.S4, E1.S5.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S5 — Research highlights strip (`ResearchHighlightCard`)

- **Story ID:** E3.S5
- **Epic ID:** E3
- **User story:** As a researcher or partner, I want featured research items on the homepage, so that I can discover ongoing projects and recent publications.
- **Business value:** PRD §33 acceptance; UX §7 step 5.
- **Acceptance criteria:**
  - Pulls top N items flagged as `featured: true` from the `projects` and `publications` collections.
  - Renders `ResearchHighlightCard` (`project` and `publication` variants).
  - Each card links to its detail page.
  - Empty state: hide section if no featured items exist (homepage must not show stub).
- **Files likely affected:** `src/components/cards/ResearchHighlightCard.astro`, `src/components/content/ResearchHighlights.astro`, `src/lib/content-mappers/research-highlights.ts`.
- **DESIGN.md components/tokens involved:** `ResearchHighlightCard` contract; `radius.lg`, `space.4`, `font.size.lg`, `elevation.1`.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Cards render with seeded featured projects/publications; section hides cleanly when none featured.
- **Out-of-scope guardrails:** No image-only cards; no auto-rotation.
- **Dependencies:** E1.S6, E6.S1, E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S6 — Service pathways block

- **Story ID:** E3.S6
- **Epic ID:** E3
- **User story:** As a visitor needing services, I want service pathway cards on the homepage with Clinic and DAU prioritized, so that the highest-intent journeys are reachable in one click.
- **Business value:** UX §15 prioritizes Clinic + DAU; PRD §14.
- **Acceptance criteria:**
  - Renders `ServiceCard` `priority` variant for Clinic and DAU; `standard` for others.
  - Sources entries from the `services` content collection.
  - Mobile: single column; tablet/desktop: two-row grid with priority cards in the top row.
- **Files likely affected:** `src/components/cards/ServiceCard.astro`, `src/components/content/ServicePathways.astro`.
- **DESIGN.md components/tokens involved:** `ServiceCard` contract; `radius.lg`, `space.4`, `color.bg.canvas`, `elevation.1`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Section renders with seeded services; Clinic/DAU prominent.
- **Out-of-scope guardrails:** No pricing badges as hero visuals.
- **Dependencies:** E1.S6, E7.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S7 — News + Events preview lanes (separated)

- **Story ID:** E3.S7
- **Epic ID:** E3
- **User story:** As a visitor following CPMR updates, I want separate news and events lanes on the homepage, so that editorial updates and scheduled activities are not mixed.
- **Business value:** PRD §18, §20, §33; UX §19 enforces separation.
- **Acceptance criteria:**
  - Two lanes side-by-side on desktop, stacked on mobile.
  - News lane uses `NewsCard` (`homepage` variant), Events lane uses `EventCard` (`upcoming`).
  - Each lane links to its respective hub page.
  - Empty state behavior matches UX §26.
- **Files likely affected:** `src/components/cards/NewsCard.astro`, `src/components/cards/EventCard.astro`, `src/components/content/NewsEventsPreview.astro`.
- **DESIGN.md components/tokens involved:** `NewsCard`, `EventCard` contracts.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`.
- **Definition of done:** Both lanes render with seed data; published date never hidden.
- **Out-of-scope guardrails:** No mixed news+events feed; no metadata omission.
- **Dependencies:** E8.S1, E9.S1, E1.S6.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S8 — Product categories preview

- **Story ID:** E3.S8
- **Epic ID:** E3
- **User story:** As a visitor curious about CPMR's plant medicine outputs, I want to see product categories on the homepage with safety framing, so that I understand the catalogue without an e-commerce expectation.
- **Business value:** PRD §17; UX §18 enforces non-ecommerce framing.
- **Acceptance criteria:**
  - Six category tiles: Capsules, Decoctions, Ointments, Powders, Roots, Teas.
  - Uses `ProductCard` `category` variant.
  - No "Add to cart" / quantity / price-out-of-context UI.
- **Files likely affected:** `src/components/cards/ProductCard.astro`, `src/components/content/ProductCategoriesPreview.astro`.
- **DESIGN.md components/tokens involved:** `ProductCard` contract; `radius.md`, `space.4`, `color.border.default`, `font.size.md`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`.
- **Definition of done:** Six categories render with link-through to their pages (E7.S10).
- **Out-of-scope guardrails:** No cart UI; no price prominence.
- **Dependencies:** E1.S6, E7.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E3.S9 — Partners / affiliations trust strip

- **Story ID:** E3.S9
- **Epic ID:** E3
- **User story:** As a stakeholder evaluating credibility, I want a partners/affiliations trust strip on the homepage, so that I see institutional alignment at a glance.
- **Business value:** PRD §8 (trust signals), UX §7 step 9.
- **Acceptance criteria:**
  - Renders verified logos with accessible names (no decorative-only).
  - All logos are static optimized images with explicit dimensions.
  - Strip hides if no verified logos available (no placeholders).
- **Files likely affected:** `src/components/content/TrustStrip.astro`, `src/data/footer/trust.ts` (shared with footer).
- **DESIGN.md components/tokens involved:** Trust logos strip; `space.4`, `space.6`.
- **Architecture reference:** §15.
- **Validation commands:** `npm run build`, content-owner verification of logo permission/use.
- **Definition of done:** Verified logos render; permissions documented.
- **Out-of-scope guardrails:** No unverified or scraped logos; no decorative-only images.
- **Dependencies:** E2.S8.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E3.S10 — Compose homepage `/` page

- **Story ID:** E3.S10
- **Epic ID:** E3
- **User story:** As a visitor landing on `/`, I want all ten homepage sections composed in the prescribed order, so that the homepage delivers the institutional narrative defined in PRD §8 and UX §7.
- **Business value:** Final assembly; no homepage = no launch.
- **Acceptance criteria:**
  - `src/pages/index.astro` composes Hero → Quick Access → Announcement → Mandate → Research Highlights → Service Pathways → News/Events → Product Categories → Trust Strip → Footer in order.
  - Page passes `npx astro check`.
  - Lighthouse mobile run shows LCP ≤ 2.5s on representative hardware (later hardened in E12.S6).
- **Files likely affected:** `src/pages/index.astro`.
- **DESIGN.md components/tokens involved:** All E3 components.
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, `npm run preview`, manual click-through, optional `npm run lighthouse`.
- **Definition of done:** Homepage renders end-to-end with seeded content; reviewer signs off.
- **Out-of-scope guardrails:** No additional sections beyond PRD §8.
- **Dependencies:** E3.S1–E3.S9, E2.S1, E2.S2, E2.S7.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E4 — About and institutional pages

> Delivers PRD §9 / UX §8 institutional credibility surface. Each page is its own story to keep content sign-off granular. The `pages` content collection schema (S1) lands first.

#### E4.S1 — `pages` content collection schema

- **Story ID:** E4.S1
- **Epic ID:** E4
- **User story:** As a content author, I want a typed `pages` collection schema, so that institutional static pages have consistent metadata and validation.
- **Business value:** Architecture §6 mandates typed collections; prevents fragile free-form Astro pages.
- **Acceptance criteria:**
  - Schema in `src/content/config.ts` defines `pages` with: title, slug, summary, lastReviewed, ownerUnit, status (`draft|review|published`), seo block, body.
  - `npx astro check` validates entries.
- **Files likely affected:** `src/content/config.ts`, `src/content/pages/README.md`.
- **DESIGN.md components/tokens involved:** None (schema only).
- **Architecture reference:** §6.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample entry validates and renders; Architect approves the schema.
- **Out-of-scope guardrails:** No CMS UI yet (E14).
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — content schema.

#### E4.S2 — About overview page

- **Story ID:** E4.S2
- **Epic ID:** E4
- **User story:** As a visitor, I want an About overview page summarizing CPMR's identity and signposting deeper governance pages, so that I get oriented without leaving the section.
- **Business value:** PRD §9; UX §8.
- **Acceptance criteria:**
  - Route `/about` exists.
  - Page summarizes CPMR's institutional identity and links to History, Mandate, Vision/Mission, Leadership, Board, Org Structure, Partners.
  - Content authored from a `pages` collection entry; no hardcoded body.
- **Files likely affected:** `src/pages/about/index.astro`, `src/content/pages/about.md`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `SectionHeader`, `ButtonLink`, `Breadcrumbs`.
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, content-owner sign-off on copy.
- **Definition of done:** Page renders; content owner verifies factual accuracy.
- **Out-of-scope guardrails:** No leadership profiles inline (S6); no placeholder copy.
- **Dependencies:** E4.S1, E2.S1, E2.S6.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S3 — History page

- **Story ID:** E4.S3
- **Epic ID:** E4
- **User story:** As a stakeholder, I want CPMR's history laid out clearly, so that institutional legitimacy is established.
- **Business value:** PRD §9.
- **Acceptance criteria:**
  - Route `/about/history`.
  - Optional timeline pattern only if content has meaningful chronology (UX §8 rule).
  - Content from `pages` collection.
- **Files likely affected:** `src/pages/about/history.astro`, `src/content/pages/history.md`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `SectionHeader`, `Breadcrumbs`.
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, content-owner sign-off.
- **Definition of done:** Page renders, no placeholders.
- **Out-of-scope guardrails:** No timeline if content is too thin (factual restraint).
- **Dependencies:** E4.S1, E4.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S4 — Mandate page

- **Story ID:** E4.S4
- **Epic ID:** E4
- **User story:** As a policymaker, I want a clear mandate page, so that I can reference CPMR's official institutional remit.
- **Business value:** PRD §9.
- **Acceptance criteria:**
  - Route `/about/mandate`.
  - Lists statutory mandate items in scannable form.
  - Sourced from `pages` collection.
- **Files likely affected:** `src/pages/about/mandate.astro`, `src/content/pages/mandate.md`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `Breadcrumbs`, `Table` (`data` variant if needed).
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, content-owner verification.
- **Definition of done:** Page rendered with verified statutory text.
- **Out-of-scope guardrails:** No paraphrasing of statutory text without legal review.
- **Dependencies:** E4.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S5 — Vision and Mission page

- **Story ID:** E4.S5
- **Epic ID:** E4
- **User story:** As a visitor, I want to read CPMR's vision and mission statements, so that I understand strategic direction.
- **Business value:** PRD §9.
- **Acceptance criteria:**
  - Route `/about/vision-mission`.
  - Content from `pages` collection; concise and factual.
- **Files likely affected:** `src/pages/about/vision-mission.astro`, `src/content/pages/vision-mission.md`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `SectionHeader`.
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, content-owner sign-off.
- **Definition of done:** Page rendered and approved.
- **Out-of-scope guardrails:** No marketing-style hyperbole.
- **Dependencies:** E4.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S6 — Leadership page (Executive Director, Deputy Executive Director)

- **Story ID:** E4.S6
- **Epic ID:** E4
- **User story:** As a stakeholder, I want verified profiles of the Executive Director and Deputy Executive Director, so that I can identify CPMR's leadership at MVP.
- **Business value:** PRD §13 mandates ED + Deputy ED in MVP; sensitive content per PRD §35 needs human review.
- **Acceptance criteria:**
  - Route `/about/leadership`.
  - Renders verified ED and Deputy ED profiles using the `staff` collection (E5.S2) with `role` tags.
  - Includes role, qualifications, bio, contact visibility per profile rules.
  - Content owner has signed off on accuracy.
- **Files likely affected:** `src/pages/about/leadership.astro`, `src/content/staff/<ed>.md`, `src/content/staff/<deputy-ed>.md`.
- **DESIGN.md components/tokens involved:** `StaffCard` (`list` variant), profile blocks.
- **Architecture reference:** §8.
- **Validation commands:** `npm run build`, `npx astro check`, content-owner sign-off.
- **Definition of done:** Profiles render with verified data; sensitive-content review documented.
- **Out-of-scope guardrails:** No unverified profiles; no contact details unless approved.
- **Dependencies:** E4.S1, E5.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S7 — Board / Management page

- **Story ID:** E4.S7
- **Epic ID:** E4
- **User story:** As a policymaker, I want board and management profiles where verified, so that governance is transparent.
- **Business value:** PRD §13 (where verified content available).
- **Acceptance criteria:**
  - Route `/about/board` (or `/about/governance` per content owner).
  - Renders verified profiles only; missing profiles do not show empty cards.
  - Content owner sign-off on profiles.
- **Files likely affected:** `src/pages/about/board.astro`, `src/content/staff/*.md`.
- **DESIGN.md components/tokens involved:** `StaffCard`.
- **Architecture reference:** §8.
- **Validation commands:** `npm run build`, content-owner sign-off.
- **Definition of done:** Verified profiles render; empty/unverified entries are not published.
- **Out-of-scope guardrails:** No unverified board members; no placeholder names.
- **Dependencies:** E4.S1, E5.S2.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E4.S8 — Organisational Structure page

- **Story ID:** E4.S8
- **Epic ID:** E4
- **User story:** As a stakeholder, I want a clear organisational structure page, so that I understand departmental reporting and governance lines.
- **Business value:** PRD §9; PRD §33 acceptance criteria explicitly call this out.
- **Acceptance criteria:**
  - Route `/about/organisational-structure`.
  - Renders an accessible structure (table or labeled diagram with text equivalent).
  - Linked from About overview navigation.
- **Files likely affected:** `src/pages/about/organisational-structure.astro`, optional SVG/diagram asset.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `Table` if applicable.
- **Architecture reference:** §5.
- **Validation commands:** `npm run build`, accessibility manual check (alt for diagram; structured table headers).
- **Definition of done:** Page renders accessibly; content owner verifies structure.
- **Out-of-scope guardrails:** No image-only diagram without text equivalent.
- **Dependencies:** E4.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E4.S9 — Partners and Affiliations page

- **Story ID:** E4.S9
- **Epic ID:** E4
- **User story:** As a partner or stakeholder, I want a page listing CPMR's verified partners and affiliations, so that institutional collaboration context is clear.
- **Business value:** PRD §9; UX §7 trust block.
- **Acceptance criteria:**
  - Route `/about/partners`.
  - Lists verified partners with permission documented.
  - Reuses trust strip data source where overlapping.
- **Files likely affected:** `src/pages/about/partners.astro`, `src/data/footer/trust.ts`, optional `src/content/pages/partners.md`.
- **DESIGN.md components/tokens involved:** Trust strip pattern, `Container`, `Section`.
- **Architecture reference:** §5, §15.
- **Validation commands:** `npm run build`, content-owner sign-off.
- **Definition of done:** Verified partners render; permission documented.
- **Out-of-scope guardrails:** No unverified or expired partnerships.
- **Dependencies:** E4.S1, E3.S9.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E5 — Department mini-site engine

> Implements the architectural keystone (Architecture §7) and unblocks E6 content polish. Engine first, content polish later — never hardcode department pages.

#### E5.S1 — `departments` content collection schema

- **Story ID:** E5.S1
- **Epic ID:** E5
- **User story:** As a content author, I want a typed `departments` collection, so that every department entry has consistent overview, mandate, contact, and relationship fields.
- **Business value:** Architecture §6, §7 — schema is the contract for the mini-site engine.
- **Acceptance criteria:**
  - Schema fields: title, slug, kind (`research | non-research`), overview, mandate, functions, capabilities, contact (email, phone, location), relatedStaff[], relatedProjects[], relatedPublications[], relatedNews[], seo, lastReviewed, ownerUnit.
  - Slug references resolve to other collections at build time.
  - Validation surfaces missing required fields in `npx astro check`.
- **Files likely affected:** `src/content/config.ts`, `src/content/departments/README.md`.
- **DESIGN.md components/tokens involved:** None (schema only).
- **Architecture reference:** §6, §7.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample entry validates; Architect approves.
- **Out-of-scope guardrails:** No nested sub-departments in MVP; no organizational diagram in this story.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — content schema.

#### E5.S2 — `staff` content collection schema

- **Story ID:** E5.S2
- **Epic ID:** E5
- **User story:** As a content author, I want a typed `staff` collection so that profiles and leadership share one model.
- **Business value:** Architecture §8.
- **Acceptance criteria:**
  - Fields: name, slug, role, roleTags[] (`leadership | research | support | board | management`), department (slug ref), qualifications[], interests[], bio, image, contact (visibility flag + value), publications[] (slug refs), seo, lastReviewed.
  - Visibility flag controls whether contact renders publicly.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/content/staff/README.md`.
- **DESIGN.md components/tokens involved:** None (schema).
- **Architecture reference:** §8.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample profiles validate; Architect approves.
- **Out-of-scope guardrails:** No login-gated profile fields; no PII beyond approved visibility flag.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — content schema.

#### E5.S3 — `DepartmentHero` and `DepartmentTabs` components

- **Story ID:** E5.S3
- **Epic ID:** E5
- **User story:** As a visitor entering a department, I want a clear hero with tabs to Overview / Staff / Publications / News, so that the mini-site model is consistent across departments.
- **Business value:** UX §10–§11; DESIGN.md `DepartmentHero` and `DepartmentTabs`.
- **Acceptance criteria:**
  - `DepartmentHero` variants: `default`, `with-anchor-nav`.
  - `DepartmentTabs` variants: `underline`, `pill`; only one chosen for consistency.
  - Tabs are real links (one per route under `/departments/[slug]/...`); active state respects current URL.
  - Keyboard navigation works through tabs.
- **Files likely affected:** `src/components/content/DepartmentHero.astro`, `src/components/navigation/DepartmentTabs.astro`.
- **DESIGN.md components/tokens involved:** `DepartmentHero`, `DepartmentTabs` contracts.
- **Architecture reference:** §7.
- **Validation commands:** `npm run build`, keyboard pass.
- **Definition of done:** Hero + tabs render and navigate correctly between four sub-routes.
- **Out-of-scope guardrails:** No JS-only tab state (must be real links); no vertical-only mobile tabs.
- **Dependencies:** E1.S4, E2.S6.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E5.S4 — `/departments/[slug]` landing route (engine)

- **Story ID:** E5.S4
- **Epic ID:** E5
- **User story:** As a visitor, I want each department's landing page generated from the `departments` collection, so that adding a department needs no code changes.
- **Business value:** Architecture §7 explicitly forbids hardcoded department pages.
- **Acceptance criteria:**
  - File `src/pages/departments/[slug]/index.astro` uses `getStaticPaths` over the `departments` collection.
  - Renders DepartmentHero, overview, functions/capabilities, linked projects preview, linked publications preview, contact panel.
  - Sticky in-page anchor nav present on long pages (UX §11).
  - 404 emitted for unknown slugs (handled by Astro static fallback).
- **Files likely affected:** `src/pages/departments/[slug]/index.astro`, `src/components/content/DepartmentLanding.astro`.
- **DESIGN.md components/tokens involved:** `DepartmentHero`, `DepartmentTabs`, `Card` family, `Container`, `Section`, contact panel.
- **Architecture reference:** §7.
- **Validation commands:** `npx astro check`, `npm run build`, manual click-through with seeded departments.
- **Definition of done:** All seeded departments render; build is fully static; Architect approves engine.
- **Out-of-scope guardrails:** No backend lookups; no client-side data fetching.
- **Dependencies:** E5.S1, E5.S2, E5.S3.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — routing/engine boundary.

#### E5.S5 — `/departments/[slug]/staff` route

- **Story ID:** E5.S5
- **Epic ID:** E5
- **User story:** As a researcher, I want each department's staff list generated dynamically, so that I can browse who works in that unit.
- **Business value:** PRD §10; UX §12.
- **Acceptance criteria:**
  - File `src/pages/departments/[slug]/staff.astro` uses `getStaticPaths`.
  - Resolves `staff` entries via department slug ref.
  - Optional filter chip by `roleTags` (leadership/research/support).
  - Empty state renders UX §26 message ("Staff details are being updated") with department contact link.
- **Files likely affected:** `src/pages/departments/[slug]/staff.astro`, `src/components/cards/StaffCard.astro`, `src/lib/content-mappers/department-staff.ts`.
- **DESIGN.md components/tokens involved:** `StaffCard` contract.
- **Architecture reference:** §7, §8.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded departments produce a working staff page.
- **Out-of-scope guardrails:** No hover-only contact reveal (DESIGN.md forbidden).
- **Dependencies:** E5.S4, E5.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E5.S6 — `/departments/[slug]/publications` route

- **Story ID:** E5.S6
- **Epic ID:** E5
- **User story:** As an academic, I want a department-scoped publications list, so that I can find a unit's research outputs without filtering the global library.
- **Business value:** PRD §10, §12; UX §13.
- **Acceptance criteria:**
  - File `src/pages/departments/[slug]/publications.astro` uses `getStaticPaths`.
  - Lists publications referencing the department; sorts by year (newest first by default; oldest option).
  - Renders `PublicationItem` (`compact` or `detailed`).
  - Empty state links to global publications library.
- **Files likely affected:** `src/pages/departments/[slug]/publications.astro`, `src/components/content/PublicationItem.astro`.
- **DESIGN.md components/tokens involved:** `PublicationItem` contract.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded departments produce a working publications page.
- **Out-of-scope guardrails:** No missing citation fields per DESIGN.md `PublicationItem` rule.
- **Dependencies:** E5.S4, E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E5.S7 — `/departments/[slug]/news` route

- **Story ID:** E5.S7
- **Epic ID:** E5
- **User story:** As a stakeholder, I want department-scoped news, so that I can follow updates from a specific unit.
- **Business value:** PRD §10; UX §14.
- **Acceptance criteria:**
  - File `src/pages/departments/[slug]/news.astro` uses `getStaticPaths`.
  - Lists news referencing the department; sorts newest-first.
  - Empty state per UX §14 with link to global news.
- **Files likely affected:** `src/pages/departments/[slug]/news.astro`, `src/components/cards/NewsCard.astro`.
- **DESIGN.md components/tokens involved:** `NewsCard` (`listing`).
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded departments produce a working news page.
- **Out-of-scope guardrails:** Do not co-mingle announcements or events.
- **Dependencies:** E5.S4, E8.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E5.S8 — Department contact panel component

- **Story ID:** E5.S8
- **Epic ID:** E5
- **User story:** As a visitor, I want a consistent department contact panel on every department surface, so that I can always reach the unit.
- **Business value:** PRD §10 explicitly mandates department contact blocks.
- **Acceptance criteria:**
  - Reusable `DepartmentContactPanel.astro` reading from collection contact fields.
  - Phone, email, location with `tel:` and `mailto:` links.
  - Renders consistently on landing, staff, publications, news.
  - Hidden gracefully if a unit has incomplete contact data (and content owner is alerted via build warning).
- **Files likely affected:** `src/components/content/DepartmentContactPanel.astro`.
- **DESIGN.md components/tokens involved:** Contact panel pattern; `Card` `outlined`.
- **Architecture reference:** §7.
- **Validation commands:** `npm run build`, manual review.
- **Definition of done:** Panel renders across all four department routes.
- **Out-of-scope guardrails:** No JS-only obfuscated emails (must remain accessible).
- **Dependencies:** E5.S1, E5.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E5.S9 — Departments index page (`/departments`)

- **Story ID:** E5.S9
- **Epic ID:** E5
- **User story:** As a visitor, I want a `/departments` index listing every department with a short description, so that I can pick a unit to explore.
- **Business value:** UX §9 (department index).
- **Acceptance criteria:**
  - `src/pages/departments/index.astro` lists all entries from the collection grouped by `kind`.
  - Each card uses Card `default` with link-through.
  - Empty state never shipped at launch (gate: at least N departments).
- **Files likely affected:** `src/pages/departments/index.astro`.
- **DESIGN.md components/tokens involved:** `Card`, `Container`, `Section`.
- **Architecture reference:** §7.
- **Validation commands:** `npm run build`, content-owner verification.
- **Definition of done:** Index renders all seeded departments; reviewer signs off.
- **Out-of-scope guardrails:** No hardcoded department list.
- **Dependencies:** E5.S1, E5.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E6 — Research, staff, and publications

> Builds the research domain that the department engine cross-links into. PRD §11–§13; UX §9–§13; Architecture §8–§9.

#### E6.S1 — `projects` content collection schema

- **Story ID:** E6.S1
- **Epic ID:** E6
- **User story:** As a content author, I want a typed `projects` collection, so that research projects have consistent metadata and relationships.
- **Business value:** Architecture §9.
- **Acceptance criteria:**
  - Fields: title, slug, status, background, objectives[], activities[], outputs[], collaborators[], departments[] (slug refs), publications[] (slug refs), contact, featured (bool), seo, lastReviewed.
  - `npx astro check` validates seed entries.
- **Files likely affected:** `src/content/config.ts`, `src/content/projects/README.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §9.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample project validates; Architect approves.
- **Out-of-scope guardrails:** No funding-amount fields exposed publicly.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — schema.

#### E6.S2 — `publications` content collection schema

- **Story ID:** E6.S2
- **Epic ID:** E6
- **User story:** As a content author, I want a typed `publications` collection with citation fields, so that the publications library renders consistently.
- **Business value:** PRD §12; Architecture §9.
- **Acceptance criteria:**
  - Fields: title, slug, authors[], year, source/journal, doi, fileLink, abstract, departments[] (slug refs), projects[] (slug refs), topics[], featured (bool), seo, lastReviewed.
  - `npx astro check` validates seed entries.
- **Files likely affected:** `src/content/config.ts`, `src/content/publications/README.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §9.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample publication validates; Architect approves.
- **Out-of-scope guardrails:** No PDFs hosted without permission; no missing citation fields.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — schema.

#### E6.S3 — Research hub page (`/research`)

- **Story ID:** E6.S3
- **Epic ID:** E6
- **User story:** As a visitor, I want a research hub page summarizing CPMR's research mission with entry points to departments, projects, publications, and collaboration, so that I can choose a path.
- **Business value:** UX §9.
- **Acceptance criteria:**
  - Route `/research`.
  - Sections: research mission summary, department index preview, featured project cards, latest publications strip, collaboration CTA.
  - All linked entities resolve via the appropriate collections.
- **Files likely affected:** `src/pages/research/index.astro`.
- **DESIGN.md components/tokens involved:** `SectionHeader`, `Card` family, `ResearchHighlightCard`, `ButtonLink`.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Hub renders; reviewer confirms cross-links work.
- **Out-of-scope guardrails:** No advanced filtering here (S7).
- **Dependencies:** E5.S1, E5.S9, E6.S1, E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E6.S4 — Project listing page (`/research/projects`)

- **Story ID:** E6.S4
- **Epic ID:** E6
- **User story:** As a researcher, I want a sortable list of all projects, so that I can scan CPMR's research portfolio.
- **Business value:** PRD §11.
- **Acceptance criteria:**
  - Route `/research/projects`.
  - Lists all projects sorted newest-first by `status` change.
  - Each item links to `/research/projects/[slug]`.
  - Filter chip by department.
- **Files likely affected:** `src/pages/research/projects/index.astro`.
- **DESIGN.md components/tokens involved:** `Card`, `ResearchHighlightCard`.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Listing renders all seeded projects.
- **Out-of-scope guardrails:** No client-side full-text search here (E11 owns search).
- **Dependencies:** E6.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E6.S5 — Project detail dynamic route (`/research/projects/[slug]`)

- **Story ID:** E6.S5
- **Epic ID:** E6
- **User story:** As a researcher, I want a project detail page showing background, objectives, activities, status, outputs, collaborators, and contact, so that I can evaluate the project deeply.
- **Business value:** PRD §11.
- **Acceptance criteria:**
  - Route generated via `getStaticPaths` from `projects`.
  - Renders all required sections.
  - Cross-links to department(s) and publication(s).
- **Files likely affected:** `src/pages/research/projects/[slug].astro`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `Card`, `PublicationItem`.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`, manual click-through.
- **Definition of done:** All seeded projects render with cross-links resolved.
- **Out-of-scope guardrails:** No private project documents exposed.
- **Dependencies:** E6.S1, E6.S2, E5.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E6.S6 — Publications library page (`/research/publications`)

- **Story ID:** E6.S6
- **Epic ID:** E6
- **User story:** As an academic, I want a publications library page listing every publication with citation, so that I can scan CPMR's research output.
- **Business value:** PRD §12 mandates a dedicated library.
- **Acceptance criteria:**
  - Route `/research/publications`.
  - Lists all publications with `PublicationItem` (`detailed`).
  - Sort: newest first; secondary: by source/journal.
  - All entries display full citation (no missing fields).
- **Files likely affected:** `src/pages/research/publications/index.astro`.
- **DESIGN.md components/tokens involved:** `PublicationItem`.
- **Architecture reference:** §9.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded publications listed; reviewer verifies citations.
- **Out-of-scope guardrails:** No truncated citations.
- **Dependencies:** E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E6.S7 — Publications filter UI (department / topic)

- **Story ID:** E6.S7
- **Epic ID:** E6
- **User story:** As an academic, I want to filter publications by department and topic, so that I can narrow the library efficiently.
- **Business value:** PRD §12 supports filtering where available.
- **Acceptance criteria:**
  - Filter UI uses static index (precomputed at build time, not runtime DB).
  - Filters update the visible list using URL query params (no full-page reload required).
  - Works with JavaScript disabled (server-rendered fallback that filters by query string).
- **Files likely affected:** `src/pages/research/publications/index.astro`, `src/lib/content-mappers/publications-index.ts`, `src/components/content/PublicationFilter.client.ts`.
- **DESIGN.md components/tokens involved:** `Card`, chip filter pattern via tokenized pills.
- **Architecture reference:** §9, §14.
- **Validation commands:** `npm run build`, `npx astro check`, manual filter test.
- **Definition of done:** Filtering works with and without JS; reviewer verifies.
- **Out-of-scope guardrails:** No client-side fuzzy search; no server endpoint.
- **Dependencies:** E6.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E6.S8 — Staff profile dynamic route (`/staff/[slug]`)

- **Story ID:** E6.S8
- **Epic ID:** E6
- **User story:** As a visitor, I want individual staff profile pages, so that I can read deeper context on a researcher or leader.
- **Business value:** PRD §13; UX §12.
- **Acceptance criteria:**
  - Route `/staff/[slug]` generated via `getStaticPaths`.
  - Renders name, role, department link, qualifications, bio, optional contact (only if `visibility=public`), related publications.
  - 404 emitted for unknown slugs.
- **Files likely affected:** `src/pages/staff/[slug].astro`.
- **DESIGN.md components/tokens involved:** Profile blocks, `PublicationItem`.
- **Architecture reference:** §8.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded staff render; visibility flag respected.
- **Out-of-scope guardrails:** No hidden contact behind hover; no PII without permission.
- **Dependencies:** E5.S2, E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E6.S9 — Cross-link resolver utility (department ↔ project ↔ publication ↔ staff)

- **Story ID:** E6.S9
- **Epic ID:** E6
- **User story:** As a developer, I want a single resolver utility that turns slug references into full entries with backlinks, so that components don't reimplement relationship logic.
- **Business value:** Architecture §6, §9 — relationship integrity is a core schema promise.
- **Acceptance criteria:**
  - `src/lib/content-mappers/relationships.ts` exposes typed helpers (`getStaffByDepartment`, `getPublicationsByProject`, etc.).
  - Build fails if a slug reference cannot be resolved (catches typos at build time).
- **Files likely affected:** `src/lib/content-mappers/relationships.ts`.
- **DESIGN.md components/tokens involved:** None (logic only).
- **Architecture reference:** §6, §7, §8, §9.
- **Validation commands:** `npm run build`, `npx astro check`, `npm run typecheck`.
- **Definition of done:** Helpers used by department, project, publication, staff routes; broken refs fail the build.
- **Out-of-scope guardrails:** No silent fallbacks for missing references.
- **Dependencies:** E5.S1, E5.S2, E6.S1, E6.S2.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — relationship contract.

---

### Epic E7 — Services, clinic, DAU, and products

> Highest-intent journeys — Clinic and DAU are launch-blockers per UX launch quality gate.

#### E7.S1 — `services` content collection schema

- **Story ID:** E7.S1
- **Epic ID:** E7
- **User story:** As a content author, I want a typed `services` collection, so that all services (Clinic, DAU, Animal Experimentation, Nursery, Library) follow the same template.
- **Business value:** Architecture §10.
- **Acceptance criteria:**
  - Fields: title, slug, priority (`priority | standard`), summary, audience, requirements[], processSteps[], fees[], faqs[], forms[] (downloads slug refs), contact, seo, lastReviewed.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/content/services/README.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §10.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample service validates; Architect approves.
- **Out-of-scope guardrails:** No payment or booking fields.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — schema.

#### E7.S2 — `products` content collection schema

- **Story ID:** E7.S2
- **Epic ID:** E7
- **User story:** As a content author, I want a typed `products` collection with category-first IA, so that product information is structured and never drifts toward e-commerce.
- **Business value:** Architecture §10; PRD §17 forbids e-commerce.
- **Acceptance criteria:**
  - Fields: title, slug, category (`capsules | decoctions | ointments | powders | roots | teas`), description, usageNotes, safetyDisclaimer, enquiryRoute, image, seo, lastReviewed.
  - No `price`, `cartId`, `sku` fields exposed publicly.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/content/products/README.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §10.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample product validates per category; Architect approves.
- **Out-of-scope guardrails:** No quantity, price, cart fields.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — schema.

#### E7.S3 — Services hub page (`/services`) with Clinic/DAU prioritized

- **Story ID:** E7.S3
- **Epic ID:** E7
- **User story:** As a visitor, I want a services landing page where Clinic and DAU sit in the first row, so that high-intent tasks are reachable instantly.
- **Business value:** UX §15; PRD §14.
- **Acceptance criteria:**
  - Route `/services`.
  - First row: Clinic + DAU (`ServiceCard` `priority`).
  - Remaining services as `standard`.
  - Service FAQ entry point present.
- **Files likely affected:** `src/pages/services/index.astro`.
- **DESIGN.md components/tokens involved:** `ServiceCard`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Hub renders with Clinic/DAU first; reviewer confirms.
- **Out-of-scope guardrails:** No pricing badges as hero visuals.
- **Dependencies:** E7.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S4 — Service detail template (`/services/[slug]`)

- **Story ID:** E7.S4
- **Epic ID:** E7
- **User story:** As a visitor, I want a consistent service detail page (overview, audience, requirements, process, fees, FAQs, contact), so that every service answers the same questions.
- **Business value:** UX §15; PRD §14.
- **Acceptance criteria:**
  - Route generated via `getStaticPaths`.
  - All standard blocks present, in defined order.
  - Fees rendered via `Table` `fees` variant.
  - FAQs rendered via `FAQAccordion` `single-open`.
- **Files likely affected:** `src/pages/services/[slug].astro`, `src/components/content/ServiceDetail.astro`.
- **DESIGN.md components/tokens involved:** `Table` `fees`, `FAQAccordion`, `Container`, `Section`, `Card`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded services render with all required blocks.
- **Out-of-scope guardrails:** No price-only blocks without context; no hover-only answers.
- **Dependencies:** E7.S1, E7.S7, E7.S8.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S5 — Clinic page detail (`/services/clinic`)

- **Story ID:** E7.S5
- **Epic ID:** E7
- **User story:** As a patient, I want the Clinic page to show operating hours, fee tables, insurance status, visit instructions, and contact, so that I can plan a visit confidently.
- **Business value:** UX §16; PRD §15. Launch quality gate (UX §30).
- **Acceptance criteria:**
  - Operating hours block, consultation/test fee `Table` `fees` variant, insurance/eligibility notes, visit instructions, contact + location.
  - Verified by Clinic content owner before publish.
  - Mobile fee tables stack or scroll horizontally without losing header semantics.
- **Files likely affected:** `src/pages/services/clinic.astro` (or `[slug]` rendering of `clinic` entry), `src/content/services/clinic.md`.
- **DESIGN.md components/tokens involved:** `Table` `fees`, `FAQAccordion`, `AnnouncementBand` (for service notices).
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, content-owner sign-off, accessibility check on tables.
- **Definition of done:** All required blocks verified; clinic content owner has signed off; tables accessible on mobile.
- **Out-of-scope guardrails:** No appointment booking system; no online payment.
- **Dependencies:** E7.S4, E7.S7, E7.S8.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S6 — DAU page detail (`/services/dau`)

- **Story ID:** E7.S6
- **Epic ID:** E7
- **User story:** As a manufacturer, I want the DAU page to show analysis scope, sample submission requirements, process steps, fees, turnaround, and report collection, so that I can submit samples correctly.
- **Business value:** UX §17; PRD §16. Launch quality gate.
- **Acceptance criteria:**
  - All UX §17 blocks present including a "before you submit" checklist component.
  - FDA registration context and FAQ section included.
  - Verified by DAU content owner before publish.
- **Files likely affected:** `src/pages/services/dau.astro`, `src/content/services/dau.md`, `src/components/content/PreSubmitChecklist.astro`.
- **DESIGN.md components/tokens involved:** `Table` `fees`, `FAQAccordion`, `Card`, `AnnouncementBand` for urgent notices.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, content-owner sign-off.
- **Definition of done:** All blocks present; DAU owner sign-off; downloadable sample submission form (if any) linked from `downloads` collection (E10.S2).
- **Out-of-scope guardrails:** No online sample submission portal.
- **Dependencies:** E7.S4, E7.S7, E7.S8, E10.S2 (for forms link).
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S7 — Accessible `Table` component (`data` + `fees` variants)

- **Story ID:** E7.S7
- **Epic ID:** E7
- **User story:** As a developer, I want a single `Table` component with `data` and `fees` variants and a mobile fallback, so that every fee table on Clinic/DAU/services renders accessibly.
- **Business value:** DESIGN.md `Table` contract; WCAG table semantics required by PRD §25.
- **Acceptance criteria:**
  - Two variants: `data`, `fees`.
  - Header row associations (`<th scope="col">`).
  - Mobile: stacks rows or scrolls horizontally with sticky first column; never merges complex cells without fallback.
  - Tokenized borders and subtle bg.
- **Files likely affected:** `src/components/content/Table.astro`.
- **DESIGN.md components/tokens involved:** `Table` contract; `font.size.sm`, `space.2`, `space.3`, `color.border.default`, `color.bg.subtle`.
- **Architecture reference:** §17, §18.
- **Validation commands:** `npm run build`, manual screen-reader check.
- **Definition of done:** Both variants render accessibly; mobile fallback verified.
- **Out-of-scope guardrails:** No row sorting JS; no pagination.
- **Dependencies:** E1.S3, E1.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S8 — `FAQAccordion` (`single-open` and `multi-open`)

- **Story ID:** E7.S8
- **Epic ID:** E7
- **User story:** As a visitor, I want an accessible FAQ accordion, so that I can find answers without scrolling through walls of text.
- **Business value:** DESIGN.md `FAQAccordion`; widely reused across services.
- **Acceptance criteria:**
  - Variants: `single-open`, `multi-open` (services use `single-open`).
  - Implements `<details>`/`<summary>` for native accessibility OR an ARIA-compliant custom pattern.
  - No hover-to-reveal; full keyboard support.
- **Files likely affected:** `src/components/content/FAQAccordion.astro`.
- **DESIGN.md components/tokens involved:** `FAQAccordion` contract; `space.4`, `radius.md`, `color.border.default`.
- **Architecture reference:** §16, §18.
- **Validation commands:** `npm run build`, keyboard pass.
- **Definition of done:** Both variants render and operate via keyboard; reviewer confirms.
- **Out-of-scope guardrails:** No animated content shifts that violate reduced-motion.
- **Dependencies:** E1.S4.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S9 — Products hub page (`/products`)

- **Story ID:** E7.S9
- **Epic ID:** E7
- **User story:** As a visitor curious about CPMR's products, I want a `/products` hub showing all six categories, so that I can navigate without ecommerce framing.
- **Business value:** PRD §17; UX §18.
- **Acceptance criteria:**
  - Route `/products`.
  - Six category cards (`ProductCard` `category`).
  - Safety/disclaimer text visible.
  - Enquiry CTA on the page.
- **Files likely affected:** `src/pages/products/index.astro`.
- **DESIGN.md components/tokens involved:** `ProductCard`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All six categories visible with safety framing; reviewer confirms.
- **Out-of-scope guardrails:** No cart/quantity/checkout UI.
- **Dependencies:** E7.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E7.S10 — Product category pages (`/products/[category]`)

- **Story ID:** E7.S10
- **Epic ID:** E7
- **User story:** As a visitor, I want each product category page to show the products in that category with description and safety context, so that I learn about the catalogue.
- **Business value:** PRD §17; UX §18.
- **Acceptance criteria:**
  - Routes for all six categories generated via `getStaticPaths`.
  - Each lists products by category with `ProductCard` `feature`.
  - Enquiry CTA leads to `/contact` (or specific enquiry route per content).
- **Files likely affected:** `src/pages/products/[category].astro`.
- **DESIGN.md components/tokens involved:** `ProductCard`, `Container`, `Section`.
- **Architecture reference:** §10.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All six category pages render with seeded products.
- **Out-of-scope guardrails:** No cart UI; no per-product price card.
- **Dependencies:** E7.S2, E7.S9.
- **Suggested priority:** P0.
- **Architect gate required:** No.

---

### Epic E8 — News and announcements

> Two distinct collections per Architecture §11. News is editorial; announcements are time-bound.

#### E8.S1 — `news` content collection schema with sanitized excerpts

- **Story ID:** E8.S1
- **Epic ID:** E8
- **User story:** As an editor, I want a typed `news` collection with sanitized excerpt generation, so that homepage and listing previews are clean.
- **Business value:** PRD §18 explicitly mandates excerpt sanitization.
- **Acceptance criteria:**
  - Fields: title, slug, date, category, author, featuredImage (alt required), body, excerpt (auto-generated and sanitized), departments[] (slug refs), seo, lastReviewed.
  - Sanitization pipeline strips HTML/metadata leakage from excerpts.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/lib/content-mappers/news-excerpt.ts`.
- **DESIGN.md components/tokens involved:** None (schema/logic).
- **Architecture reference:** §11, §20.
- **Validation commands:** `npx astro check`, `npm run build`, unit verification of sanitizer.
- **Definition of done:** Sample news entries validate and produce clean excerpts; Architect approves.
- **Out-of-scope guardrails:** No raw HTML in excerpts.
- **Dependencies:** E0.S4.
- **Suggested priority:** P1.
- **Architect gate required:** Yes — schema + sanitizer.

#### E8.S2 — `announcements` content collection schema with active window

- **Story ID:** E8.S2
- **Epic ID:** E8
- **User story:** As an editor, I want a typed `announcements` collection with `startDate`, `endDate`, and `priority`, so that the announcement band only shows currently relevant notices.
- **Business value:** PRD §19; Architecture §11.
- **Acceptance criteria:**
  - Fields: title, slug, body, startDate, endDate, priority (`info | warning | urgent`), ctaLabel, ctaHref, seo.
  - Helpers compute `isActive(today)`.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/lib/content-mappers/announcements.ts`.
- **DESIGN.md components/tokens involved:** None (schema).
- **Architecture reference:** §11.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample announcement validates; Architect approves.
- **Out-of-scope guardrails:** No client-side time zone calc beyond what static build provides.
- **Dependencies:** E0.S4.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — schema.

#### E8.S3 — News index page (`/news`)

- **Story ID:** E8.S3
- **Epic ID:** E8
- **User story:** As a visitor, I want a news index page listing all news with category and date filters, so that I can browse editorial updates.
- **Business value:** PRD §18.
- **Acceptance criteria:**
  - Route `/news`.
  - Lists all news with `NewsCard` `listing` variant; newest-first.
  - Category filter chip (static, query-string-driven).
- **Files likely affected:** `src/pages/news/index.astro`.
- **DESIGN.md components/tokens involved:** `NewsCard`.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Index lists all seeded news; reviewer confirms.
- **Out-of-scope guardrails:** No comments; no live RSS dynamic endpoints (RSS file may be statically generated in E12 sub-task if needed).
- **Dependencies:** E8.S1, E8.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E8.S4 — News detail dynamic route (`/news/[slug]`)

- **Story ID:** E8.S4
- **Epic ID:** E8
- **User story:** As a visitor, I want a news detail page with clean body, metadata, and related departments/projects, so that I can read articles and follow context.
- **Business value:** PRD §18.
- **Acceptance criteria:**
  - Route generated via `getStaticPaths`.
  - Renders body, category, date, author, featured image with alt, related entities.
  - Sanitized excerpt rendered as meta description.
- **Files likely affected:** `src/pages/news/[slug].astro`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `SectionHeader`, `Card`.
- **Architecture reference:** §11, §20.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded news render; reviewer verifies metadata cleanliness.
- **Out-of-scope guardrails:** No raw social embeds; no third-party trackers.
- **Dependencies:** E8.S1.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E8.S5 — Announcements index/detail (`/announcements`, `/announcements/[slug]`)

- **Story ID:** E8.S5
- **Epic ID:** E8
- **User story:** As a visitor, I want an announcements index and detail pages, so that I can review past or active notices in full.
- **Business value:** PRD §19.
- **Acceptance criteria:**
  - Route `/announcements` lists active and recent announcements.
  - `/announcements/[slug]` renders detail.
  - Active filter respects `isActive(today)`.
- **Files likely affected:** `src/pages/announcements/index.astro`, `src/pages/announcements/[slug].astro`.
- **DESIGN.md components/tokens involved:** `AnnouncementBand` for highlight; `Card`.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Both routes render; reviewer confirms active/inactive grouping.
- **Out-of-scope guardrails:** No marquee or auto-scroll; no auto-emails.
- **Dependencies:** E8.S2.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E8.S6 — `NewsCard` component (`homepage` + `listing`)

- **Story ID:** E8.S6
- **Epic ID:** E8
- **User story:** As a developer, I want a single `NewsCard` component with two variants, so that homepage previews and listing pages share styling.
- **Business value:** DESIGN.md `NewsCard` contract.
- **Acceptance criteria:**
  - Variants: `homepage`, `listing`.
  - Always renders date, category, title, sanitized excerpt; never hides metadata.
  - Featured image with alt text; tokenized typography.
- **Files likely affected:** `src/components/cards/NewsCard.astro`.
- **DESIGN.md components/tokens involved:** `NewsCard` contract; `font.size.sm`, `font.size.lg`, `space.3`, `elevation.1`.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`.
- **Definition of done:** Both variants render with all metadata visible.
- **Out-of-scope guardrails:** No metadata omission; no hidden published date.
- **Dependencies:** E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E9 — Events system

> Architecture §11; PRD §20; UX §19. List + calendar views, lifecycle metadata.

#### E9.S1 — `events` content collection schema with lifecycle metadata

- **Story ID:** E9.S1
- **Epic ID:** E9
- **User story:** As an editor, I want a typed `events` collection with date/time, venue, status, organiser, and registration, so that events render consistently and lifecycle filtering works.
- **Business value:** PRD §20; Architecture §11.
- **Acceptance criteria:**
  - Fields: title, slug, startAt, endAt, venue, status (`scheduled | postponed | cancelled | completed`), organiser, registrationLink, body, departments[] (slug refs), seo, lastReviewed.
  - Helpers compute `isUpcoming(today)` and `isPast(today)`.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`, `src/lib/content-mappers/events.ts`.
- **DESIGN.md components/tokens involved:** None (schema).
- **Architecture reference:** §11.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample events validate; Architect approves.
- **Out-of-scope guardrails:** No registration system; no payment.
- **Dependencies:** E0.S4.
- **Suggested priority:** P1.
- **Architect gate required:** Yes — schema.

#### E9.S2 — Events index page with list / calendar view

- **Story ID:** E9.S2
- **Epic ID:** E9
- **User story:** As a visitor, I want an events page showing upcoming and past events with both list and calendar views, so that I can plan attendance.
- **Business value:** PRD §20; UX §19.
- **Acceptance criteria:**
  - Route `/events`.
  - Tabs/toggle: List (default), Calendar (static month grid pre-rendered).
  - Upcoming and past sections clearly separated.
  - Calendar must be statically rendered (no server cron).
- **Files likely affected:** `src/pages/events/index.astro`, `src/components/content/EventsCalendar.astro`.
- **DESIGN.md components/tokens involved:** `EventCard`, `Container`, `Section`, `Table`-like grid.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Both views render with seeded events.
- **Out-of-scope guardrails:** No iCal subscription endpoint; no JS-only calendar requiring runtime data.
- **Dependencies:** E9.S1, E9.S4, E9.S5.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E9.S3 — Event detail dynamic route (`/events/[slug]`)

- **Story ID:** E9.S3
- **Epic ID:** E9
- **User story:** As a visitor, I want each event's detail page showing date/time, venue, status, organiser, and registration link if applicable, so that I can decide on attendance.
- **Business value:** PRD §20.
- **Acceptance criteria:**
  - Route generated via `getStaticPaths`.
  - Renders all required fields with status badge (text-labelled, not color-only).
  - Registration link opens externally with `rel="noopener"`.
- **Files likely affected:** `src/pages/events/[slug].astro`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `Card`, `EventCard`.
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** All seeded events render with full metadata.
- **Out-of-scope guardrails:** No on-site registration form (links external).
- **Dependencies:** E9.S1.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E9.S4 — `EventCard` (`upcoming` + `past`)

- **Story ID:** E9.S4
- **Epic ID:** E9
- **User story:** As a developer, I want an `EventCard` with `upcoming` and `past` variants, so that listings clearly distinguish lifecycle.
- **Business value:** DESIGN.md `EventCard` contract.
- **Acceptance criteria:**
  - Variants: `upcoming`, `past`.
  - Status communicated by both color and label (no color-only signal).
  - Date/time always visible.
- **Files likely affected:** `src/components/cards/EventCard.astro`.
- **DESIGN.md components/tokens involved:** `EventCard` contract; `color.state.info`, `space.4`, `radius.md`, `elevation.1`.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`.
- **Definition of done:** Both variants render; reviewer confirms.
- **Out-of-scope guardrails:** No color-only status indicator.
- **Dependencies:** E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E9.S5 — Past/upcoming grouping logic and static archives

- **Story ID:** E9.S5
- **Epic ID:** E9
- **User story:** As a visitor, I want events automatically grouped into upcoming and past on the index, so that I see what's actionable first.
- **Business value:** PRD §20.
- **Acceptance criteria:**
  - At build time, events are split using `isUpcoming(buildDate)` / `isPast(buildDate)`.
  - Past events accessible via a clearly labelled archive section/link.
  - Build is reproducible (date stamping documented).
- **Files likely affected:** `src/lib/content-mappers/events.ts` (extension), `src/pages/events/index.astro`.
- **DESIGN.md components/tokens involved:** None (logic).
- **Architecture reference:** §11.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Grouping verified by seeding events with various dates.
- **Out-of-scope guardrails:** No client-side runtime "now" check that would diverge from the build-time grouping.
- **Dependencies:** E9.S1, E9.S2.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E10 — Media gallery and downloads

> Architecture §12, §13; PRD §21, §22; UX §20, §22.

#### E10.S1 — `media` content collection schema

- **Story ID:** E10.S1
- **Epic ID:** E10
- **User story:** As an editor, I want a typed `media` collection so gallery entries have consistent metadata.
- **Business value:** PRD §21; Architecture §12.
- **Acceptance criteria:**
  - Fields: title, slug, kind (`photo | video`), category (`events | facilities | outreach | laboratory`), caption, date, sourceUrl (for video) or imagePath (for photo), alt, departments[] (slug refs), seo.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`.
- **DESIGN.md components/tokens involved:** None (schema).
- **Architecture reference:** §12.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample media entries validate; Architect approves.
- **Out-of-scope guardrails:** No autoplay-with-sound metadata.
- **Dependencies:** E0.S4.
- **Suggested priority:** P1.
- **Architect gate required:** Yes — schema.

#### E10.S2 — `downloads` content collection schema

- **Story ID:** E10.S2
- **Epic ID:** E10
- **User story:** As an editor, I want a typed `downloads` collection so document entries have consistent metadata.
- **Business value:** PRD §22; Architecture §13.
- **Acceptance criteria:**
  - Fields: title, slug, category (`forms | reports | brochures | policies | annual-reports`), filePath, fileType, fileSize, ownerUnit, date, seo.
  - `npx astro check` validates.
- **Files likely affected:** `src/content/config.ts`.
- **DESIGN.md components/tokens involved:** None (schema).
- **Architecture reference:** §13.
- **Validation commands:** `npx astro check`, `npm run build`.
- **Definition of done:** Sample downloads validate; Architect approves.
- **Out-of-scope guardrails:** No DRM/auth-gated downloads in MVP.
- **Dependencies:** E0.S4.
- **Suggested priority:** P1.
- **Architect gate required:** Yes — schema.

#### E10.S3 — Media gallery index page

- **Story ID:** E10.S3
- **Epic ID:** E10
- **User story:** As a visitor, I want a media gallery grouped by category, so that I can browse institutional photos and videos.
- **Business value:** PRD §21; UX §20.
- **Acceptance criteria:**
  - Route `/media` (or under `/news/media` per UX §20).
  - Categories visible as chip filters; default shows all.
  - Keyboard-navigable lightbox/viewer; no autoplay with sound.
- **Files likely affected:** `src/pages/media/index.astro`, `src/components/cards/GalleryCard.astro`, `src/components/content/MediaViewer.client.ts`.
- **DESIGN.md components/tokens involved:** `GalleryCard` contract.
- **Architecture reference:** §12.
- **Validation commands:** `npm run build`, keyboard pass on viewer.
- **Definition of done:** Gallery renders all seeded media; viewer is keyboard-accessible.
- **Out-of-scope guardrails:** No autoplay video; no missing captions.
- **Dependencies:** E10.S1, E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E10.S4 — Optional media detail route (`/media/[slug]`)

- **Story ID:** E10.S4
- **Epic ID:** E10
- **User story:** As a visitor, I want a detail page for individual media entries, so that I can read full captions and contextual links.
- **Business value:** UX §20 (optional); supports SEO for newsworthy media.
- **Acceptance criteria:**
  - Route generated via `getStaticPaths` (only if collection has detail-eligible entries).
  - Renders caption, date, category, contextual links to news/events/departments.
- **Files likely affected:** `src/pages/media/[slug].astro`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `GalleryCard`.
- **Architecture reference:** §12.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Detail renders for tagged entries; reviewer confirms.
- **Out-of-scope guardrails:** No comments; no embeds requiring third-party trackers.
- **Dependencies:** E10.S1, E10.S3.
- **Suggested priority:** P2.
- **Architect gate required:** No.

#### E10.S5 — Downloads / document centre (`/resources/downloads`)

- **Story ID:** E10.S5
- **Epic ID:** E10
- **User story:** As a visitor, I want a downloads page grouped by category with file type and date, so that I can find institutional documents quickly.
- **Business value:** PRD §22; UX §22.
- **Acceptance criteria:**
  - Route `/resources/downloads`.
  - Categories: Forms, Reports, Brochures, Policies, Annual Reports.
  - Filter by category and owning unit.
  - Each row shows title, file type, size, date, owner unit.
- **Files likely affected:** `src/pages/resources/downloads.astro`, `src/components/cards/DownloadCard.astro`.
- **DESIGN.md components/tokens involved:** `DownloadCard` contract; `space.3`, `space.4`, `radius.md`.
- **Architecture reference:** §13.
- **Validation commands:** `npm run build`, `npx astro check`.
- **Definition of done:** Downloads listing renders with filters; reviewer verifies file links resolve.
- **Out-of-scope guardrails:** No icon-only file actions without filename; no broken links allowed at launch.
- **Dependencies:** E10.S2, E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E10.S6 — `GalleryCard` and `DownloadCard` components

- **Story ID:** E10.S6
- **Epic ID:** E10
- **User story:** As a developer, I want consistent `GalleryCard` and `DownloadCard` components, so that media and downloads share a clean primitive.
- **Business value:** DESIGN.md `GalleryCard`, `DownloadCard` contracts.
- **Acceptance criteria:**
  - `GalleryCard` variants: `photo`, `video` (no autoplay-with-sound thumbnails).
  - `DownloadCard` variants: `list-row`, `card`; always shows filename and metadata.
- **Files likely affected:** `src/components/cards/GalleryCard.astro`, `src/components/cards/DownloadCard.astro`.
- **DESIGN.md components/tokens involved:** `GalleryCard`, `DownloadCard` contracts.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`.
- **Definition of done:** Both components render; reviewer confirms tokens.
- **Out-of-scope guardrails:** No icon-only actions without text labels.
- **Dependencies:** E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E11 — Static search

> Architecture §14; PRD §23; UX §21. Client-side, serverless, indexed at build time across all content types.

#### E11.S1 — Search index aggregation pipeline (build step)

- **Story ID:** E11.S1
- **Epic ID:** E11
- **User story:** As a visitor, I want search to work without a backend, so that the site stays static and shared-hosting compatible.
- **Business value:** Architecture §14 mandates serverless static search.
- **Acceptance criteria:**
  - `scripts/build-search-index.mjs` (or `src/lib/search/build-index.ts`) reads all collections (departments, staff, services, projects, publications, downloads, products, news, events, announcements, pages) and writes `public/search-index.json`.
  - Index entries include: id, type, title, summary, url, optional category/tags.
  - Build is integrated into `npm run build` (pre-step).
  - Index size budget documented (warn if > 1 MB).
- **Files likely affected:** `src/lib/search/build-index.ts`, `package.json`, `astro.config.mjs` (integration).
- **DESIGN.md components/tokens involved:** None (build step).
- **Architecture reference:** §14, §24.
- **Validation commands:** `npm run build`, inspect `dist/search-index.json` exists.
- **Definition of done:** Index is generated as part of build; Architect approves.
- **Out-of-scope guardrails:** No server query endpoint; no third-party search service.
- **Dependencies:** All schemas (E4.S1, E5.S1, E5.S2, E6.S1, E6.S2, E7.S1, E7.S2, E8.S1, E8.S2, E9.S1, E10.S1, E10.S2).
- **Suggested priority:** P1.
- **Architect gate required:** Yes — search architecture.

#### E11.S2 — Indexed-content registry and content-type mapping

- **Story ID:** E11.S2
- **Epic ID:** E11
- **User story:** As a maintainer, I want a single registry mapping content types to their fields-to-index, so that adding a new collection takes one configuration change.
- **Business value:** Reduces drift between index and collections.
- **Acceptance criteria:**
  - `src/lib/search/registry.ts` exports a typed map `contentType -> {fields, urlBuilder}`.
  - `build-search-index.ts` consumes the registry; no per-type branching elsewhere.
- **Files likely affected:** `src/lib/search/registry.ts`, `src/lib/search/build-index.ts`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §14.
- **Validation commands:** `npm run build`, `npm run typecheck`.
- **Definition of done:** Adding a new collection requires only a registry entry; Architect confirms.
- **Out-of-scope guardrails:** No hidden filtering rules outside the registry.
- **Dependencies:** E11.S1.
- **Suggested priority:** P1.
- **Architect gate required:** Yes.

#### E11.S3 — `SearchBox` component (`header-inline` + `full-page`)

- **Story ID:** E11.S3
- **Epic ID:** E11
- **User story:** As a visitor, I want a search input in the header and on the search page, so that I can begin a search from anywhere.
- **Business value:** UX §21 (utility bar always shows search).
- **Acceptance criteria:**
  - Variants: `header-inline`, `full-page`.
  - Always paired with a real `<label>` (no placeholder-as-only-label).
  - Uses tokenized focus ring.
- **Files likely affected:** `src/components/content/SearchBox.astro`.
- **DESIGN.md components/tokens involved:** `SearchBox` contract; `radius.md`, `space.3`, `color.border.strong`, `elevation.focus`.
- **Architecture reference:** §16.
- **Validation commands:** `npm run build`, keyboard pass.
- **Definition of done:** Both variants render with proper labels.
- **Out-of-scope guardrails:** No placeholder as only label.
- **Dependencies:** E1.S5, E2.S3.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E11.S4 — `SearchResultCard` with type badge

- **Story ID:** E11.S4
- **Epic ID:** E11
- **User story:** As a visitor reading search results, I want a content-type badge on each result, so that I know what kind of content I'm about to open.
- **Business value:** DESIGN.md `SearchResultCard`; UX §21 grouping by type.
- **Acceptance criteria:**
  - Variants: `default`, `with-type-badge`.
  - Title, excerpt, URL clearly visible (no clipped title without expansion).
- **Files likely affected:** `src/components/cards/SearchResultCard.astro`.
- **DESIGN.md components/tokens involved:** `SearchResultCard` contract.
- **Architecture reference:** §17.
- **Validation commands:** `npm run build`.
- **Definition of done:** Component renders with badges across all content types.
- **Out-of-scope guardrails:** No clipped/truncated content without expansion access.
- **Dependencies:** E1.S6.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E11.S5 — Search results page (`/search`)

- **Story ID:** E11.S5
- **Epic ID:** E11
- **User story:** As a visitor, I want a `/search` page that loads the static index and shows grouped results with type filter chips, so that I can find content across the site.
- **Business value:** PRD §23; UX §21.
- **Acceptance criteria:**
  - Route `/search`.
  - Loads `search-index.json` client-side, parses query string, renders grouped results.
  - Type-filter chips toggle visible groups.
  - Works without a server backend.
  - URL reflects query for shareable searches (`/search?q=clinic`).
- **Files likely affected:** `src/pages/search.astro`, `src/components/content/SearchClient.client.ts`.
- **DESIGN.md components/tokens involved:** `SearchBox`, `SearchResultCard`.
- **Architecture reference:** §14.
- **Validation commands:** `npm run build`, `npm run preview`, manual query test.
- **Definition of done:** Search returns results across all indexed content types; reviewer signs off.
- **Out-of-scope guardrails:** No server endpoint; no external API.
- **Dependencies:** E11.S1, E11.S2, E11.S3, E11.S4.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E11.S6 — No-results UX state with quick links and reset

- **Story ID:** E11.S6
- **Epic ID:** E11
- **User story:** As a visitor whose search returns nothing, I want a clear no-results state suggesting Clinic, DAU, Departments, Publications, Contact, so that I can recover quickly.
- **Business value:** UX §21 explicitly defines this behavior.
- **Acceptance criteria:**
  - No-results panel includes plain-language message, suggested links, query-text preserved, "Reset filters" control if any active filter.
  - Spelling suggestion hint when index supports it (best-effort; can defer to P2 if heavy).
- **Files likely affected:** `src/components/content/SearchNoResults.astro`.
- **DESIGN.md components/tokens involved:** `Container`, `Section`, `ButtonLink`, tokenized text.
- **Architecture reference:** §14.
- **Validation commands:** `npm run build`, manual test with nonsense query.
- **Definition of done:** No-results state visible; quick links work; reviewer confirms.
- **Out-of-scope guardrails:** No third-party search suggest API.
- **Dependencies:** E11.S5.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E12 — Accessibility, performance, and SEO validation

> Cross-cutting hardening per PRD §25–§27 / Architecture §18–§20, §24.

#### E12.S1 — SEO meta primitives (title, description, canonical, Open Graph)

- **Story ID:** E12.S1
- **Epic ID:** E12
- **User story:** As a visitor or search engine, I want every page to expose proper title, description, canonical URL, and Open Graph tags, so that pages are linkable and indexable.
- **Business value:** PRD §26.
- **Acceptance criteria:**
  - `src/components/common/SeoMeta.astro` consumes per-page seo block from collections (`pages`, `news`, etc.).
  - Defaults derived from page title and the layout-level site name.
  - Canonical and OG image always set; image dimensions explicit.
- **Files likely affected:** `src/components/common/SeoMeta.astro`, `src/lib/seo/derive-meta.ts`, all page templates.
- **DESIGN.md components/tokens involved:** None (markup only).
- **Architecture reference:** §20.
- **Validation commands:** `npm run build`, `view-source` spot-check.
- **Definition of done:** Every published page has meta tags; reviewer spot-checks 5 templates.
- **Out-of-scope guardrails:** No third-party tracking pixels.
- **Dependencies:** E2.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E12.S2 — XML sitemap generator

- **Story ID:** E12.S2
- **Epic ID:** E12
- **User story:** As a search engine, I want a `sitemap.xml` enumerating every public page, so that indexing is complete.
- **Business value:** PRD §26.
- **Acceptance criteria:**
  - `@astrojs/sitemap` integrated (or hand-rolled equivalent).
  - Sitemap published at `/sitemap.xml` and references all routes generated by collections.
  - Excluded: 404 page, draft entries.
- **Files likely affected:** `astro.config.mjs`, optional `src/lib/seo/sitemap.ts`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §20.
- **Validation commands:** `npm run build`, `curl http://localhost:4321/sitemap.xml` after `npm run preview`.
- **Definition of done:** Sitemap covers all public pages.
- **Out-of-scope guardrails:** No drafts in sitemap.
- **Dependencies:** E12.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E12.S3 — `robots.txt` configuration

- **Story ID:** E12.S3
- **Epic ID:** E12
- **User story:** As a search engine, I want a `robots.txt` advising crawlers correctly, so that indexing reflects publication intent.
- **Business value:** PRD §26.
- **Acceptance criteria:**
  - `public/robots.txt` references `sitemap.xml`.
  - Allows crawl by default.
  - Disallow rules for any future drafts/preview routes.
- **Files likely affected:** `public/robots.txt`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §20.
- **Validation commands:** `npm run build`, manual verification.
- **Definition of done:** `robots.txt` published in `dist/` and reachable at root.
- **Out-of-scope guardrails:** None significant.
- **Dependencies:** E12.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E12.S4 — Structured metadata for news, events, publications, projects

- **Story ID:** E12.S4
- **Epic ID:** E12
- **User story:** As a search engine or aggregator, I want JSON-LD schema.org structured data for editorial content types, so that rich results work.
- **Business value:** PRD §26 mandates structured metadata appropriate for content types.
- **Acceptance criteria:**
  - News uses `Article`/`NewsArticle`.
  - Events use `Event` with date/location.
  - Publications use `ScholarlyArticle` with citation.
  - Projects use `Project` (or schema.org `ResearchProject` where supported).
  - JSON-LD validates via Schema.org/Google Rich Results validator (manual spot check).
- **Files likely affected:** `src/lib/seo/structured-data.ts`, news/event/publication/project page templates.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §20.
- **Validation commands:** `npm run build`, manual spot check via Google Rich Results test.
- **Definition of done:** All four content types emit valid JSON-LD; reviewer spot-checks one of each.
- **Out-of-scope guardrails:** No fake authorship or rating data.
- **Dependencies:** E12.S1, E6.S1, E6.S2, E8.S1, E9.S1.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E12.S5 — Accessibility smoke checks (axe-core via Playwright)

- **Story ID:** E12.S5
- **Epic ID:** E12
- **User story:** As a maintainer, I want automated accessibility smoke checks on key templates, so that obvious WCAG regressions are caught before deploy.
- **Business value:** PRD §25; Architecture §18, §24.
- **Acceptance criteria:**
  - Playwright + `@axe-core/playwright` installed.
  - Smoke tests cover: Home, About overview, Department landing, Department staff, Clinic, DAU, Service detail, News listing, Search results, 404.
  - CI runs the smoke check on PRs.
  - Human reviewer remains final accessibility authority (PRD §36).
- **Files likely affected:** `playwright.config.ts`, `tests/a11y/*.spec.ts`, `package.json`, CI workflow.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §18, §24.
- **Validation commands:** `npx playwright test tests/a11y/`.
- **Definition of done:** All smoke tests green on a representative branch; failures block merge.
- **Out-of-scope guardrails:** No QA agent dependency — humans interpret results.
- **Dependencies:** E11.S5, E7.S5, E7.S6, E5.S4, E2.S1.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E12.S6 — Lighthouse budgets on critical routes

- **Story ID:** E12.S6
- **Epic ID:** E12
- **User story:** As a maintainer, I want Lighthouse budgets enforced on Home, Clinic, DAU, Department landing, and Search, so that performance regressions are caught early.
- **Business value:** PRD §27; Architecture §19.
- **Acceptance criteria:**
  - `lighthouse-ci` (or `unlighthouse`) configured with thresholds: LCP ≤ 2.5s, CLS ≤ 0.1, INP ≤ 200ms (where measurable).
  - CI runs against built `dist/` served locally.
  - Failures fail CI but provide artifacts for human triage.
- **Files likely affected:** `lighthouserc.json`, CI workflow, `package.json`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §19, §24.
- **Validation commands:** `npm run lighthouse`.
- **Definition of done:** Budgets pass on the listed routes for a representative content set.
- **Out-of-scope guardrails:** No QA agent dependency; results reviewed by humans.
- **Dependencies:** E0.S3, E3.S10, E5.S4, E7.S5, E7.S6, E11.S5.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E12.S7 — Image dimension and weight CI policy

- **Story ID:** E12.S7
- **Epic ID:** E12
- **User story:** As a maintainer, I want a content lint that fails the build when an image lacks defined dimensions or exceeds a size budget, so that performance and CLS stay healthy.
- **Business value:** PRD §27; Architecture §15, §24.
- **Acceptance criteria:**
  - `node scripts/validate-content.mjs` (or equivalent) scans `public/images/**` and content collection assets, fails on missing dimensions or oversize images (configurable thresholds).
  - Wired into CI.
- **Files likely affected:** `scripts/validate-content.mjs`, CI workflow.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §15, §24.
- **Validation commands:** `node scripts/validate-content.mjs`.
- **Definition of done:** CI fails when a sample oversize image is added; passes after fix.
- **Out-of-scope guardrails:** No automatic re-encoding (manual fix expected).
- **Dependencies:** E0.S3.
- **Suggested priority:** P1.
- **Architect gate required:** No.

#### E12.S8 — Reduced-motion support audit

- **Story ID:** E12.S8
- **Epic ID:** E12
- **User story:** As a visitor with motion sensitivity, I want all transforms/parallax disabled when `prefers-reduced-motion: reduce` is set, so that I'm not exposed to unnecessary motion.
- **Business value:** PRD §25; DESIGN.md §12; Architecture §18.
- **Acceptance criteria:**
  - Global stylesheet contains a `@media (prefers-reduced-motion: reduce)` block disabling non-essential transitions.
  - Components with motion (`SiteHeader compact-on-scroll`, `MobileNavigation` drawer, `MegaNavigation` open) respect the rule.
  - Manual audit: macOS/Windows reduced-motion toggle confirms instant transitions.
- **Files likely affected:** `src/styles/global.css`, individual component styles.
- **DESIGN.md components/tokens involved:** Motion rules.
- **Architecture reference:** §18.
- **Validation commands:** `npm run build`, OS-level reduced-motion manual test.
- **Definition of done:** Audit log committed alongside the change; reviewer confirms.
- **Out-of-scope guardrails:** No JS-detected motion overrides that contradict OS settings.
- **Dependencies:** E2.S2, E2.S4, E2.S5.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E13 — Shared-hosting deployment

> Architecture §21; PRD §28. The deploy pathway must be documented and reproducible by non-specialist operators.

#### E13.S1 — Build script and `dist/` artifact validation

- **Story ID:** E13.S1
- **Epic ID:** E13
- **User story:** As an operator, I want `npm run build` to produce a single, fully static `dist/` artifact verifiable against shared-hosting constraints, so that I can confidently upload it.
- **Business value:** PRD §28; Architecture §21.
- **Acceptance criteria:**
  - `npm run build` exits with no SSR adapters; `dist/` contains only HTML/CSS/JS/static assets.
  - A post-build script (`scripts/validate-dist.mjs`) asserts no `_functions/`, `_server/`, or `.netlify/`/`.vercel/` artifacts and that `dist/index.html` exists.
  - Build artifact uploaded as CI workflow output.
- **Files likely affected:** `scripts/validate-dist.mjs`, `package.json`, CI workflow.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §21, §24.
- **Validation commands:** `npm run build`, `node scripts/validate-dist.mjs`.
- **Definition of done:** Validator passes; CI uploads artifact for human verification.
- **Out-of-scope guardrails:** No SSR adapter installation.
- **Dependencies:** E0.S1, E0.S3.
- **Suggested priority:** P0.
- **Architect gate required:** Yes — deployment contract.

#### E13.S2 — Operator runbook for content updates and deploy

- **Story ID:** E13.S2
- **Epic ID:** E13
- **User story:** As a non-specialist operator, I want a step-by-step runbook for updating content and deploying to shared hosting, so that I can run the lifecycle without engineering help.
- **Business value:** PRD §28 mandates documented operator workflow.
- **Acceptance criteria:**
  - `docs/00_source/operator_runbook.md` covers: pulling latest content, running build, validating output, uploading to shared hosting (FTP/SFTP), rollback steps.
  - Includes screenshots or numbered steps suitable for a non-specialist.
- **Files likely affected:** `docs/00_source/operator_runbook.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §21.
- **Validation commands:** Manual review by a non-specialist proxy.
- **Definition of done:** A non-specialist can complete a deploy from the runbook alone in a dry run.
- **Out-of-scope guardrails:** No CI/CD automation in this story (S4 stretch).
- **Dependencies:** E13.S1.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E13.S3 — Local preview + production smoke test runbook

- **Story ID:** E13.S3
- **Epic ID:** E13
- **User story:** As an operator, I want a documented smoke test (clickable URLs and acceptance signals) for production, so that I can verify a deploy quickly.
- **Business value:** PRD §28 enforces predictable update workflows.
- **Acceptance criteria:**
  - Smoke test checklist covers: Home, Clinic, DAU, a Department landing, Search, Footer contact links, sitemap, robots.
  - Includes how to capture evidence (screenshots, response codes) for a release record.
- **Files likely affected:** `docs/00_source/smoke_test_checklist.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §21, §24.
- **Validation commands:** Manual run-through.
- **Definition of done:** Reviewer completes the checklist on `npm run preview` build.
- **Out-of-scope guardrails:** No QA agent dependency; humans own evidence.
- **Dependencies:** E13.S2.
- **Suggested priority:** P0.
- **Architect gate required:** No.

#### E13.S4 — Optional pre-deploy checklist artifact (release record)

- **Story ID:** E13.S4
- **Epic ID:** E13
- **User story:** As a maintainer, I want a release-record template capturing build hash, content snapshot, validators run, and human sign-off, so that every deploy has a trail.
- **Business value:** PRD §35 (governance); PRD §36 (validation evidence).
- **Acceptance criteria:**
  - Template lives at `docs/00_source/release_record_template.md`.
  - Fields: release tag, content snapshot date, validators (build, lint, typecheck, a11y, lighthouse), signer, evidence links.
- **Files likely affected:** `docs/00_source/release_record_template.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §27.
- **Validation commands:** Manual review.
- **Definition of done:** Template reviewed and adopted by maintainer.
- **Out-of-scope guardrails:** Not enforcing in CI (humans use the template per release).
- **Dependencies:** E13.S3.
- **Suggested priority:** P1.
- **Architect gate required:** No.

---

### Epic E14 — Optional CMS / future app separation notes

> Architecture §22, §23; PRD §29. Optional, MVP-stretch / Phase-2 prep. None of these stories may break the static deployment contract.

#### E14.S1 — Decap CMS configuration scaffold (optional)

- **Story ID:** E14.S1
- **Epic ID:** E14
- **User story:** As a non-technical editor, I want a Decap CMS scaffold mapping the existing collections, so that I can edit content without code changes when ready.
- **Business value:** PRD §29; Architecture §22.
- **Acceptance criteria:**
  - `public/admin/config.yml` defines collections matching schemas (`departments`, `staff`, `services`, `products`, `projects`, `publications`, `news`, `events`, `announcements`, `media`, `downloads`, `pages`).
  - CMS does not alter the static deploy contract — public site still builds without enabling the admin route.
  - A README documents how to enable/disable the admin path.
- **Files likely affected:** `public/admin/config.yml`, `public/admin/index.html`, `docs/00_source/cms_setup.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §22.
- **Validation commands:** `npm run build`, manual `dist/` inspection (admin assets bundled but inert without auth).
- **Definition of done:** CMS scaffold present, optional, documented; static site continues to deploy.
- **Out-of-scope guardrails:** No auth provider integration committed without security review; no CMS-only fields beyond schema.
- **Dependencies:** E4.S1, E5.S1, E5.S2, E6.S1, E6.S2, E7.S1, E7.S2, E8.S1, E8.S2, E9.S1, E10.S1, E10.S2.
- **Suggested priority:** P2.
- **Architect gate required:** Yes — must not weaken static-deploy contract.

#### E14.S2 — CMS collection mapping document

- **Story ID:** E14.S2
- **Epic ID:** E14
- **User story:** As an editor onboarding to the CMS, I want a mapping document from CMS UI fields to content collection schemas, so that I never write to a wrong field.
- **Business value:** PRD §29 (role model and structured editing).
- **Acceptance criteria:**
  - `docs/00_source/cms_field_map.md` lists every collection, its CMS UI field, type, validation rule, and editorial guidance.
  - Updated alongside any schema change.
- **Files likely affected:** `docs/00_source/cms_field_map.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §22.
- **Validation commands:** Manual review.
- **Definition of done:** Document reviewed by content owner; covers all collections.
- **Out-of-scope guardrails:** No code-level coupling assumed.
- **Dependencies:** E14.S1.
- **Suggested priority:** P2.
- **Architect gate required:** No.

#### E14.S3 — Future app layer separation guidelines

- **Story ID:** E14.S3
- **Epic ID:** E14
- **User story:** As an architect planning Phase 3, I want a written boundary document defining how a future Next.js/Supabase app may integrate without coupling MVP, so that the static guarantee is permanent.
- **Business value:** PRD §28, §32; Architecture §23.
- **Acceptance criteria:**
  - `docs/00_source/future_app_layer_separation.md` covers: integration via links/APIs only, no shared runtime requirements for MVP, deployment lifecycle separation, data ownership boundaries.
- **Files likely affected:** `docs/00_source/future_app_layer_separation.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §23.
- **Validation commands:** Manual review.
- **Definition of done:** Architect approves boundary document.
- **Out-of-scope guardrails:** No Phase-3 tech selection committed in MVP.
- **Dependencies:** None.
- **Suggested priority:** P2.
- **Architect gate required:** Yes.

#### E14.S4 — Architecture boundary contract for dynamic features

- **Story ID:** E14.S4
- **Epic ID:** E14
- **User story:** As a future implementer, I want a checklist/contract that any dynamic feature must satisfy before merging into the repo, so that the static MVP cannot accidentally regress.
- **Business value:** PRD §28; Architecture §23, §27.
- **Acceptance criteria:**
  - `docs/00_source/dynamic_feature_contract.md` lists pre-merge checks: keeps `output: 'static'`, no DB client in `src/`, no SSR-only API in MVP routes, deploys still produce a static `dist/`.
  - CI policy referenced (E13.S1 validator) enforces what can be enforced automatically.
- **Files likely affected:** `docs/00_source/dynamic_feature_contract.md`.
- **DESIGN.md components/tokens involved:** None.
- **Architecture reference:** §23, §24, §27.
- **Validation commands:** Manual review.
- **Definition of done:** Document approved by Architect; cross-linked from main `README.md`.
- **Out-of-scope guardrails:** Not introducing actual dynamic features.
- **Dependencies:** E13.S1, E14.S3.
- **Suggested priority:** P2.
- **Architect gate required:** Yes.

---

## 3. Cross-epic dependency overview

```text
E0 (foundation)
  └─ E1 (tokens)
       ├─ E2 (layout/nav/footer)
       │    ├─ E3 (homepage modules)  ← needs E5.S1, E6.S1/S2, E7.S1/S2, E8.S1/S2, E9.S1
       │    ├─ E4 (about/institutional)
       │    ├─ E5 (department engine)
       │    │    └─ E5.S5/S6/S7 need E5.S2, E6.S2, E8.S1
       │    ├─ E6 (research/publications/staff)
       │    ├─ E7 (services/clinic/DAU/products)
       │    ├─ E8 (news/announcements)
       │    ├─ E9 (events)
       │    └─ E10 (media/downloads)
       │
       └─ E11 (search) ← depends on all schemas
E12 (a11y/perf/SEO) ← runs alongside E2+, hardens at the end
E13 (deploy) ← depends on E0/E12 outputs
E14 (CMS / future app) ← depends on all schemas (E14.S1) or none (E14.S3)
```

---

## 4. Suggested execution waves

| Wave | Goal | Stories |
|---|---|---|
| Wave 1 (Foundation) | Repo + toolchain + tokens green | E0.S1–S5, E1.S1–S6 |
| Wave 2 (Chrome) | Layout, nav, footer, breadcrumbs, navigation data | E2.S1–S8 |
| Wave 3 (Schemas) | Every content collection schema validated | E4.S1, E5.S1, E5.S2, E6.S1, E6.S2, E7.S1, E7.S2, E8.S1, E8.S2, E9.S1, E10.S1, E10.S2 |
| Wave 4 (Engine + journeys) | Department engine + Clinic + DAU + research/staff | E5.S3–S9, E6.S3–S9, E7.S3–S10 |
| Wave 5 (Editorial) | News, announcements, events, media, downloads | E8.S3–S6, E9.S2–S5, E10.S3–S6 |
| Wave 6 (Discovery) | Search end-to-end | E11.S1–S6 |
| Wave 7 (Hardening) | Accessibility, performance, SEO; deploy runbook | E12.S1–S8, E13.S1–S4 |
| Wave 8 (Optional) | CMS scaffold + future-app separation docs | E14.S1–S4 |

> Homepage composition (E3.S10) is intentionally placed in Wave 4 once enough downstream content collections exist to render it without placeholders. Earlier homepage section stories (E3.S1–S9) may run in Wave 2/3 in parallel where their dependencies are met.

---

## 5. Backlog conversion notes (`_bmad-output/execution/backlog.json`)

This document is the source of truth for the backlog JSON. To convert:

- One JSON object per story.
- Object keys mirror the 14 fields exactly: `storyId`, `epicId`, `userStory`, `businessValue`, `acceptanceCriteria` (array), `filesLikelyAffected` (array), `designRefs` (array), `architectureRefs` (array), `validationCommands` (array), `definitionOfDone`, `outOfScopeGuardrails` (array), `dependencies` (array of story IDs), `priority`, `architectGateRequired` (boolean).
- Acceptance criteria, files, and guardrails preserve order (do not sort alphabetically — order encodes intent).
- The conversion tool must reject any story missing a field, reference an unknown story ID in `dependencies`, or break the ordering rules in §0.5 of this document.

---

## 6. Human-supervised execution reminders (PRD §36)

- **No QA agent dependency.** Acceptance evidence is collected by humans using the documented checklists (E12.S5, E13.S3, E13.S4). AI outputs are advisory; humans approve release gates.
- **No Scrum Master agent dependency.** Sequencing, wave planning, and acceptance are owned by human leads. This story map is a recommendation, not a binding sprint plan.
- **Sensitive content gates.** Clinic fees, DAU fees, leadership/governance, and statutory mandate text require named human owner sign-off before publish (E4.S6, E4.S7, E4.S8, E7.S5, E7.S6).
- **Backlog board.** Each story should be mirrored in a human-owned backlog board with links to PRD, UX, DESIGN, and Architecture references plus validation evidence as it accumulates.

---

*End of CPMR v5 Story Map.*



## docs/01_planning/02_prd.md
# CPMR v5 Institutional Website Rebuild - Product Requirements Document (PRD)

## 1. Product overview
CPMR v5 is the institutional website rebuild for the Centre for Plant Medicine Research (CPMR). The product must present CPMR as Ghana's authoritative plant medicine research institution and provide clear public pathways for services, research, governance, products, and official communication.

This PRD converts the redesign brief, analysis artifact, and locked operating decisions into implementation-ready product requirements for a static public website build.

## 2. Goals
- Publish a complete institutional website that is not thinner than the legacy site on high-value content.
- Improve high-intent task completion for Clinic and Drug Analysis Unit (DAU) journeys.
- Implement department mini-sites as the core architecture model.
- Increase visibility of research projects, publications, staff expertise, and institutional governance.
- Enable non-technical content operations through structured CMS workflows.
- Meet accessibility, SEO, and performance baselines for a public-sector institutional website.

## 3. Non-goals
- Build a database-driven custom application for MVP.
- Ship SSR-only public features for MVP.
- Build full e-commerce checkout for products in MVP.
- Deliver multilingual support in MVP.
- Build advanced personalized user dashboards in MVP.

## 4. Audience segments
- Patients/general public: seek clinic hours, fees, insurance, contact, and product categories.
- Herbal product manufacturers: need DAU requirements, pricing, process, turnaround, and contact.
- Researchers/academics: require department, staff, project, and publication discovery.
- Policymakers/stakeholders: need mandate, leadership, governance, reports, and institutional impact.
- Partners/NGOs: need collaboration entry points, research capacity visibility, and trust signals.
- Media/public relations: need news, announcements, events, media gallery, and official assets.
- Students/interns: need opportunities, departments, resources, and contact routes.

## 5. Functional requirements
- The site shall provide a structured top-level information architecture: Home, About, Research, Services, Products, News & Events, Resources, Contact.
- The site shall provide a visible static search entry in primary navigation.
- The site shall support reusable templates for page types (department, service, project, publication, profile, news, event, download).
- The site shall support cross-linking between related entities (for example department to staff/publications/news).
- The site shall expose verified contact pathways on key pages.
- The site shall include a careers and opportunities pathway (jobs, internships, attachments, national service, procurement/tenders where approved) within MVP information architecture.

## 6. Non-functional requirements
- Public build must output static assets to `dist`.
- MVP public features must not require SSR-only runtime features.
- MVP public features must not require a database.
- Site must remain maintainable on shared hosting.
- UX must work on low-to-mid-range mobile devices and typical mobile network conditions.
- System must support editorial governance and predictable update workflows.

## 7. Content requirements
- Content migration must prioritize high-risk missing institutional content first (Clinic, DAU, departments, research projects, leadership, products, footer depth).
- Legacy content must be verified before publication for sensitive fields (fees, names, contacts, governance data).
- No public empty placeholders, lorem ipsum, or "coming soon" pages for key institutional sections.
- News excerpts must be sanitized to remove metadata leakage/noise.
- Metadata fields (title, description, category, date, author/editor, featured media) must map consistently by content type.

## 8. Homepage module requirements
- Hero module must include exactly two primary CTAs.
  - CTA 1: Research pathway.
  - CTA 2: Services or Contact pathway.
- Homepage must include quick access links for high-intent destinations.
- Homepage must include announcement band.
- Homepage must include research highlights.
- Homepage must include news/events preview.
- Homepage must include partners/affiliations/trust signals.
- Homepage must include deep footer.

## 9. About and institutional page requirements
- About section must include overview, history, mandate, vision and mission.
- About section must include leadership and governance pathways.
- About section must include organisational structure page.
- About section should include awards/recognition and partner/affiliation context where verified.

## 10. Department mini-site requirements
- System must implement:
  - `/departments/[slug]`
  - `/departments/[slug]/staff`
  - `/departments/[slug]/publications`
  - `/departments/[slug]/news`
- Each department page must include:
  - Overview and mandate/functions.
  - Department contact block.
  - Linked staff, publications, and news.
- Department pages must support research and non-research department structures where applicable.

## 11. Research project requirements
- Research section must include project listing and project detail pages.
- MVP must include named priority project streams from planning inputs.
- Each project page should include background, objectives, activities, status, outputs/publications, collaborators, and contact.
- Research projects must be discoverable from homepage highlights and research navigation.

## 12. Publications library requirements
- Publications section must provide a dedicated library/index.
- Publications must support filtering by department and/or topic where available in static index.
- Publication entries must include citation metadata and source links/files where permitted.
- Publications must connect to relevant departments and research projects.

## 13. Staff and leadership profile requirements
- Staff profiles must include role, department, qualifications, bio, and contact visibility controls.
- Leadership profiles must include Executive Director and Deputy Executive Director at MVP.
- Management/board profile pages should be included based on verified content availability.
- Profile pages must link to related departments and publications where relevant.

## 14. Services requirements
- Services landing page must provide clear pathways into service units.
- MVP services must include Clinic and Drug Analysis Unit in top priority positions.
- Service pages must include overview, eligibility/requirements, process, fees, FAQs, contact, and downloadable forms (if applicable).
- Department contact and service contact information must be explicit and consistent.

## 15. Clinic detail requirements
- Clinic page must include operating hours.
- Clinic page must include consultation and relevant fee tables.
- Clinic page must include laboratory/diagnostic fee information where verified.
- Clinic page must include insurance status and patient instructions.
- Clinic page must include contact and location guidance.

## 16. Drug Analysis Unit requirements
- DAU page must include service scope and analysis process.
- DAU page must include requirements for sample submission.
- DAU page must include fees and turnaround expectations.
- DAU page must include report collection guidance.
- DAU page should include FDA registration context and FAQ.

## 17. Products requirements
- Products section must provide category-driven information architecture.
- MVP product categories must include capsules, decoctions, ointments, powders, roots, and teas.
- Product category pages must include description, usage/safety/disclaimer context, and enquiry path.
- MVP must not implement full shopping cart/checkout.

## 18. News requirements
- News must be modelled separately from events and announcements.
- News list and detail templates must include clean excerpt, category, date, featured image, and body content.
- Sanitized news excerpts and metadata mapping are mandatory.
- News must support related content mapping to department/project where relevant.

## 19. Announcements requirements
- Announcements must be separate from news and events.
- Announcements must support priority and active date range.
- Announcement band must be available on homepage.
- Announcements should support optional CTA link.

## 20. Events requirements
- Events section must provide listing and calendar views suitable for static build output.
- Events must include title, date/time, venue, status, organiser, and optional registration link.
- Events must support upcoming and past grouping in MVP.
- Events must appear in homepage news/events preview.

## 21. Media gallery requirements
- Media gallery must provide structured photo/video/event media collections.
- Media entries must include title/caption/date/category metadata.
- Media gallery must be accessible from News & Events navigation.
- Gallery must support institutional storytelling and trust.

## 22. Downloads/document centre requirements
- Resources section must include a downloads/document centre.
- Documents must support categories (forms, reports, brochures, policies, annual reports, etc.).
- Entries must include title, file type, date, and owning unit metadata.
- Downloads must be discoverable via static search index.

## 23. Static search requirements
- Site must include static search index for MVP.
- Search index must include: pages, departments, staff, services, projects, publications, downloads, products, news, events, and announcements.
- Search must provide basic filtering by content type in MVP.
- Search UI must be available in primary navigation and usable on mobile.

## 24. Footer requirements
- Footer must be deep and institutional (not minimal).
- Footer must include grouped links for About, Research, Services, Products, News/Resources, and Contact.
- Footer must include verified contact details including email and mailing/P.O. Box if available.
- Footer must include partner/affiliation trust references where approved.

## 25. Accessibility requirements
- Target WCAG 2.2 AA-aligned implementation for MVP.
- Must include keyboard navigability, visible focus states, semantic landmarks, heading hierarchy, and skip link.
- All media must include alt text/captions where appropriate.
- Forms and tables must be accessible and labelled.
- Reduced-motion support should be provided where motion exists.

## 26. SEO and metadata requirements
- Every indexable page must include title, meta description, canonical URL, and Open Graph basics.
- News/events/publications must include structured metadata appropriate for content type.
- XML sitemap and robots configuration must be present.
- Slugs must be clean and human-readable.
- Sanitized excerpt generation must prevent noisy metadata leakage.

## 27. Performance requirements
- Public pages must prioritize low JS and optimized static delivery.
- Images must be compressed, responsive, and dimensioned to avoid layout shifts.
- Lazy loading must be used for non-critical media.
- Core Web Vitals targets:
  - LCP <= 2.5s on key templates under representative mobile testing.
  - CLS <= 0.1.
  - INP <= 200ms where measurable in test tooling.

## 28. Shared-hosting deployment requirements
- MVP deployment target is shared hosting.
- Output must be static `dist` artifact suitable for shared-hosting upload/deploy.
- Public MVP must not require runtime server process for core browsing.
- Build process and content update process must be documented for non-specialist operators.
- Optional future separate app layers may use Next.js/Supabase, but not as MVP dependency.

## 29. CMS/content editing requirements
- CMS/editorial system must support structured content models and reusable fields/templates.
- CMS must support draft/review/publish lifecycle and revision history.
- Role model should include super admin, content admin, department editor, service editor, reviewer/approver, publisher.
- Sensitive content (fees, official notices, leadership/governance pages) requires review workflow.
- CMS updates must not require code edits for routine content updates.

## 30. MVP scope
- Complete homepage modules per section 8.
- Implement core institutional sections and key templates.
- Implement department mini-sites with required routes.
- Implement research projects, publications library baseline, and staff/leadership profiles baseline.
- Implement Clinic and DAU complete detail pages.
- Implement product categories baseline.
- Implement news, announcements, events, media gallery baseline.
- Implement downloads/document centre baseline.
- Implement static search index and UI.
- Implement deep footer and required accessibility/SEO/performance baselines.

## 31. Phase 2 scope
- Expand profile depth and research output coverage.
- Expand document centre taxonomy and filtering.
- Add richer events calendar UX and archive navigation.
- Improve trust signal depth (partners/affiliations evidence blocks).
- Improve analytics instrumentation and operational dashboards.
- Expand governance automation (review reminders, owner notifications).

## 32. Phase 3 scope
- Optional separate app layer for advanced capabilities (for example Next.js/Supabase-backed workflows), isolated from static public MVP.
- Multilingual readiness and translation operations.
- Advanced research repository features (deeper indexing, thematic discovery).
- Optional newsletter/community engagement tooling.
- Additional digital service integrations as approved.

## 33. Acceptance criteria by feature
- Homepage hero:
  - Exactly two primary CTAs are visible and functional.
- Homepage quick access:
  - Quick access links include Clinic, DAU, Departments, Publications, Products, Contact.
- Announcement band:
  - Active announcement appears on homepage when date window is valid.
- Research highlights:
  - Homepage displays featured research items linking to project/department pages.
- News/events preview:
  - Homepage shows latest news and upcoming events.
- Partners/affiliations/trust:
  - Verified trust logos/signals render in designated section.
- Deep footer:
  - Footer includes all required grouped institutional links and contact details.
- Department mini-sites:
  - Required routes exist and render department-linked content.
- Department contact blocks:
  - Each department page includes contact block.
- Organisational structure:
  - About section includes organisational structure page and navigation entry.
- Research projects:
  - Research projects are listed and have detail pages.
- Publications:
  - Publications library lists entries with citation metadata.
- Clinic:
  - Clinic page contains verified operational details and fee information.
- DAU:
  - DAU page contains requirements, process, fees, and turnaround guidance.
- Products:
  - Product categories are present with category pages and enquiry path.
- Static search:
  - Search returns results across all indexed content types.
- Events listing/calendar:
  - Events page supports list/calendar view and upcoming/past visibility.
- Media gallery:
  - Media gallery is accessible and contains structured entries.
- News sanitization/metadata:
  - News excerpts are clean and metadata fields map correctly by template.

## 34. Out-of-scope items
- Full e-commerce checkout and payment workflows.
- Authentication-gated portals for the public MVP.
- Custom backend database services for MVP public browsing.
- Real-time dynamic personalization.
- SSR-only MVP dependencies.

## 35. Risks and mitigations
- Risk: content incompleteness at launch.
  - Mitigation: enforce MVP content checklist and publishing gates for high-risk pages.
- Risk: stale or inaccurate operational information (fees, hours, contacts).
  - Mitigation: assign content owners, review intervals, and approval workflow.
- Risk: metadata leakage and poor content hygiene in news.
  - Mitigation: sanitize excerpt pipeline and template-level metadata validation.
- Risk: shared hosting constraints causing feature drift.
  - Mitigation: static-first architecture and no SSR-only MVP dependencies.
- Risk: accessibility regressions.
  - Mitigation: template QA checklists and accessibility testing per release.
- Risk: performance regressions due to media weight.
  - Mitigation: strict media optimization, responsive images, and performance budgets.

## 36. Handoff notes for UX, DESIGN.md, Architecture, story generation, and human-supervised execution
- UX handoff:
  - Produce wireframes/components aligned to required modules and route structures in this PRD.
  - Validate key journeys first: Clinic, DAU, Department discovery, Research discovery, News/Events, Search.
- DESIGN.md alignment:
  - Preserve institutional visual tone, accessible interaction patterns, and component reuse rules.
  - Avoid visual decisions that undermine readability or trust.
- Architecture handoff:
  - Enforce static-first public build, shared-hosting compatibility, and static search indexing.
  - Ensure route design supports department mini-site pattern and content type relationships.
- Story generation handoff:
  - Break down by feature slices aligned to acceptance criteria in section 33.
  - Prioritize MVP stories that unblock high-intent tasks and institutional trust coverage.
- Human-supervised execution:
  - Follow BMAD v6 supervised workflow.
  - Require human validation for sensitive institutional content before publish.
  - Keep change logs for requirement and content-scope decisions.
  - Maintain a human-owned backlog board where each story references PRD, UX, DESIGN, and Architecture IDs plus validation evidence links.
  - Validation ownership remains with humans; AI outputs are advisory and cannot self-approve release gates.
  - The implementation workflow must not require a dedicated QA agent role to exist; QA checks are executed by humans using documented checklists and evidence artifacts.
  - The implementation workflow must not require a dedicated Scrum Master agent role to exist; sequencing, prioritization, and acceptance are executed by human leads.



## docs/02_design/DESIGN.md
# CPMR v5 Design Contract

## 1) Machine-readable token section

```yaml
design_contract:
  id: cpmr-v5-design-contract
  version: 1.0.0
  status: locked
  tone: institutional-credible-research-grade
  usage_gate:
    ui_heavy_implementation_requires:
      - defined_token
      - defined_component_contract
    on_missing:
      action: block
      message: "Stop implementation. Add missing token/contract to DESIGN.md first."

tokens:
  color:
    cpmr.green.900: "#0E3A2A"
    cpmr.green.800: "#14543A"
    cpmr.green.700: "#1E6B47"
    cpmr.green.600: "#2D8A5B"
    cpmr.gold.600: "#8A6A1A"
    cpmr.gold.500: "#A57F20"
    cpmr.clay.600: "#7A4F2A"
    cpmr.white: "#FFFFFF"
    cpmr.neutral.50: "#F7F9F8"
    cpmr.neutral.100: "#EDF1EF"
    cpmr.neutral.200: "#DCE3DF"
    cpmr.neutral.400: "#94A39B"
    cpmr.neutral.600: "#4D5A53"
    cpmr.neutral.800: "#26312B"
    cpmr.black: "#0B0F0D"
    cpmr.info.700: "#1F4E79"
    cpmr.success.700: "#1E6B47"
    cpmr.warning.700: "#8A6A1A"
    cpmr.error.700: "#8C1D18"

    color.bg.canvas: "{color.cpmr.white}"
    color.bg.subtle: "{color.cpmr.neutral.50}"
    color.bg.strong: "{color.cpmr.green.900}"
    color.bg.accent: "{color.cpmr.green.800}"
    color.bg.notice: "{color.cpmr.gold.500}"
    color.text.primary: "{color.cpmr.neutral.800}"
    color.text.secondary: "{color.cpmr.neutral.600}"
    color.text.inverse: "{color.cpmr.white}"
    color.text.link: "{color.cpmr.green.800}"
    color.text.linkHover: "{color.cpmr.green.900}"
    color.border.default: "{color.cpmr.neutral.200}"
    color.border.strong: "{color.cpmr.neutral.400}"
    color.focus.ring: "{color.cpmr.gold.500}"
    color.state.info: "{color.cpmr.info.700}"
    color.state.success: "{color.cpmr.success.700}"
    color.state.warning: "{color.cpmr.warning.700}"
    color.state.error: "{color.cpmr.error.700}"

  typography:
    font.family.sans: "'Inter', 'Source Sans 3', 'Segoe UI', system-ui, sans-serif"
    font.family.heading: "'Inter', 'Source Sans 3', 'Segoe UI', system-ui, sans-serif"
    font.family.mono: "'JetBrains Mono', 'Consolas', monospace"
    font.weight.regular: 400
    font.weight.medium: 500
    font.weight.semibold: 600
    font.weight.bold: 700
    font.size.xs: "0.75rem"
    font.size.sm: "0.875rem"
    font.size.md: "1rem"
    font.size.lg: "1.125rem"
    font.size.xl: "1.25rem"
    font.size.2xl: "1.5rem"
    font.size.3xl: "1.875rem"
    font.size.4xl: "2.25rem"
    line.height.tight: 1.25
    line.height.normal: 1.5
    line.height.relaxed: 1.7
    letter.spacing.normal: "0"
    letter.spacing.wide: "0.01em"

  spacing:
    space.0: "0rem"
    space.1: "0.25rem"
    space.2: "0.5rem"
    space.3: "0.75rem"
    space.4: "1rem"
    space.5: "1.25rem"
    space.6: "1.5rem"
    space.8: "2rem"
    space.10: "2.5rem"
    space.12: "3rem"
    space.16: "4rem"
    space.20: "5rem"
    space.24: "6rem"

  layout:
    width.max.content: "72rem"
    width.max.wide: "80rem"
    width.max.full: "90rem"
    width.reading.measure: "68ch"
    gutter.mobile: "{spacing.space.4}"
    gutter.tablet: "{spacing.space.6}"
    gutter.desktop: "{spacing.space.8}"

  radius:
    radius.none: "0"
    radius.sm: "0.25rem"
    radius.md: "0.5rem"
    radius.lg: "0.75rem"
    radius.xl: "1rem"
    radius.pill: "9999px"

  elevation:
    elevation.none: "none"
    elevation.1: "0 1px 2px rgba(11,15,13,0.10)"
    elevation.2: "0 4px 10px rgba(11,15,13,0.12)"
    elevation.3: "0 8px 20px rgba(11,15,13,0.14)"
    elevation.focus: "0 0 0 3px rgba(165,127,32,0.45)"

  z:
    z.base: 0
    z.dropdown: 100
    z.sticky: 200
    z.overlay: 300
    z.modal: 400
    z.skiplink: 500
```

## 2) Brand principles

- Institutional credibility over visual novelty.
- Calm authority: restrained color, deliberate contrast, no playful motifs.
- Ghana-rooted through imagery/content context, not decorative stereotypes.
- Legibility first: strong hierarchy, generous line-height, clear hit targets.
- Every page must support practical tasks (clinic, DAU, research, contacts) quickly.

## 3) Color tokens

- Only `tokens.color.*` may be used in UI.
- Forbidden: literal hex values in components/pages.
- Contrast minimum:
  - Body text: `>= 4.5:1`
  - Large text (`>= 24px` or `>= 18.66px` bold): `>= 3:1`
  - UI focus indicators: clearly visible on all themed surfaces.

## 4) Typography tokens

- Headings must use `font.family.heading`; body uses `font.family.sans`.
- Text scale must use only `font.size.*`.
- Body defaults:
  - Size: `font.size.md`
  - Line-height: `line.height.relaxed`
  - Weight: `font.weight.regular`
- Forbidden:
  - Font families outside token list.
  - Body text smaller than `font.size.sm`.

## 5) Spacing tokens

- Every margin/padding/gap must map to `spacing.space.*`.
- Section vertical rhythm:
  - Mobile: `space.12`
  - Tablet: `space.16`
  - Desktop: `space.20`
- Forbidden:
  - Arbitrary pixel spacing values.
  - Negative spacing for layout fixes unless explicitly documented and approved.

## 6) Layout width tokens

- Content containers must use:
  - Standard sections: `layout.width.max.content`
  - Feature-rich home sections: `layout.width.max.wide`
  - Special full-width bands only: `layout.width.max.full`
- Body copy columns should target `layout.width.reading.measure`.

## 7) Border radius tokens

- Radius must use `radius.*` only.
- Standard cards/buttons/inputs use `radius.md` or `radius.lg`.
- Forbidden:
  - Circular decorative cards.
  - Inconsistent radius within same component family.

## 8) Shadow/elevation tokens

- Depth levels:
  - Flat: `elevation.none`
  - Resting surface: `elevation.1`
  - Raised interactive: `elevation.2`
  - Overlay panels: `elevation.3`
- Focus ring uses `elevation.focus`.
- Forbidden:
  - Colored glow shadows.
  - Multiple stacked custom shadows.

## 9) Z-index tokens

- Use `z.*` only.
- Layering rules:
  - Header sticky behavior: `z.sticky`
  - Menus and dropdowns: `z.dropdown`
  - Off-canvas and backdrops: `z.overlay`
  - Dialogs/search modal: `z.modal`
  - Skip link: `z.skiplink`

## 10) Iconography guidance

- Use simple line/duotone institutional icons with consistent stroke weight.
- Sizes: 16, 20, 24 px only (mapped through component sizing variants).
- Icons are supportive, not primary storytelling device.
- Decorative icons must be `aria-hidden="true"`.
- Meaningful icon-only controls require accessible labels.

## 11) Image treatment guidance

- Prefer authentic CPMR labs, staff, facilities, field/research imagery.
- Avoid generic startup stock images and over-stylized overlays.
- Maintain natural color grading; no heavy filters.
- Required:
  - Defined dimensions to prevent layout shift.
  - Alt text for informative images.
  - Captions for contextual research/event media.

## 12) Motion and reduced-motion rules

- Motion is subtle and purposeful (hover, expand/collapse, route affordances).
- Duration tokens (implementation rule):
  - Fast: 120ms
  - Standard: 180ms
  - Emphasis: 240ms
- Easing: standard `ease-out` for entry, `ease-in` for exit.
- Must implement `prefers-reduced-motion: reduce`:
  - Disable non-essential transforms/parallax.
  - Keep state transitions instant or opacity-only.

## 13) Component contracts

For each component below:
- **Allowed variants** are the only legal style/behavior options.
- **Forbidden variants** must not be shipped.
- **Token dependencies** are mandatory; undefined values block implementation.

### SiteHeader
- Allowed variants: `default`, `compact-on-scroll`.
- Forbidden variants: transparent overlay on content-heavy pages, center-logo nav.
- Token dependencies: `color.bg.canvas`, `color.border.default`, `space.4`, `z.sticky`, `elevation.1`.

### UtilityNavigation
- Allowed variants: `desktop-inline`, `mobile-condensed`.
- Forbidden variants: hidden search trigger, >1 row on desktop.
- Token dependencies: `font.size.sm`, `space.2`, `space.4`, `color.text.secondary`, `color.text.link`.

### MegaNavigation
- Allowed variants: `hover-intent-desktop`, `keyboard-focus-open`.
- Forbidden variants: 3+ depth levels, auto-rotating featured panels.
- Token dependencies: `z.dropdown`, `radius.md`, `elevation.3`, `space.6`, `color.bg.canvas`.

### MobileNavigation
- Allowed variants: `drawer-right`, `drawer-fullscreen`.
- Forbidden variants: bottom-sheet primary nav, multi-open accordion groups.
- Token dependencies: `z.overlay`, `z.modal`, `space.5`, `radius.lg`, `color.bg.canvas`.

### SiteFooter
- Allowed variants: `deep-six-column`, `compact-legal`.
- Forbidden variants: minimal 1-column footer for institutional pages.
- Token dependencies: `color.bg.strong`, `color.text.inverse`, `space.8`, `space.12`.

### Breadcrumbs
- Allowed variants: `inline-text`, `with-home-icon`.
- Forbidden variants: truncated to single item on desktop.
- Token dependencies: `font.size.sm`, `space.2`, `color.text.secondary`, `color.text.link`.

### Hero
- Allowed variants: `institutional-home`, `department`, `service`.
- Forbidden variants: video-background autoplay with sound, >2 primary CTAs.
- Token dependencies: `space.12`, `space.16`, `font.size.3xl`, `font.size.4xl`, `color.bg.subtle`.

### QuickAccessCard
- Allowed variants: `icon-top`, `icon-left`.
- Forbidden variants: neon accent cards, click-only without keyboard focus style.
- Token dependencies: `radius.lg`, `elevation.1`, `space.4`, `color.border.default`.

### AnnouncementBand
- Allowed variants: `info`, `warning`, `urgent`.
- Forbidden variants: scrolling marquee ticker.
- Token dependencies: `color.bg.notice`, `color.text.primary`, `space.3`, `space.4`.

### ResearchHighlightCard
- Allowed variants: `project`, `publication`.
- Forbidden variants: image-only without text context.
- Token dependencies: `radius.lg`, `space.4`, `font.size.lg`, `elevation.1`.

### ServiceCard
- Allowed variants: `standard`, `priority`.
- Forbidden variants: pricing badge used as hero visual.
- Token dependencies: `radius.lg`, `space.4`, `color.bg.canvas`, `elevation.1`.

### ProductCard
- Allowed variants: `category`, `feature`.
- Forbidden variants: ecommerce cart quantity controls.
- Token dependencies: `radius.md`, `space.4`, `color.border.default`, `font.size.md`.

### NewsCard
- Allowed variants: `homepage`, `listing`.
- Forbidden variants: metadata omitted, published date hidden.
- Token dependencies: `font.size.sm`, `font.size.lg`, `space.3`, `elevation.1`.

### EventCard
- Allowed variants: `upcoming`, `past`.
- Forbidden variants: color-only status communication.
- Token dependencies: `color.state.info`, `space.4`, `radius.md`, `elevation.1`.

### DepartmentHero
- Allowed variants: `default`, `with-anchor-nav`.
- Forbidden variants: oversized artistic banners with low readability.
- Token dependencies: `color.bg.subtle`, `space.10`, `space.12`, `font.size.3xl`.

### DepartmentTabs
- Allowed variants: `underline`, `pill`.
- Forbidden variants: vertical-only tabs on mobile.
- Token dependencies: `radius.pill`, `space.2`, `space.4`, `color.border.default`.

### StaffCard
- Allowed variants: `grid`, `list`.
- Forbidden variants: contact details hidden behind hover-only interaction.
- Token dependencies: `space.4`, `radius.lg`, `elevation.1`, `font.size.md`.

### PublicationItem
- Allowed variants: `compact`, `detailed`.
- Forbidden variants: missing citation fields.
- Token dependencies: `font.size.sm`, `font.size.md`, `space.3`, `color.text.secondary`.

### SearchBox
- Allowed variants: `header-inline`, `full-page`.
- Forbidden variants: placeholder as only label.
- Token dependencies: `radius.md`, `space.3`, `color.border.strong`, `elevation.focus`.

### SearchResultCard
- Allowed variants: `default`, `with-type-badge`.
- Forbidden variants: clipped title/summary without expansion access.
- Token dependencies: `space.4`, `radius.md`, `color.bg.canvas`, `elevation.1`.

### GalleryCard
- Allowed variants: `photo`, `video`.
- Forbidden variants: autoplay video thumbnails with sound.
- Token dependencies: `radius.md`, `space.3`, `elevation.1`, `color.text.secondary`.

### DownloadCard
- Allowed variants: `list-row`, `card`.
- Forbidden variants: icon-only file actions without filename.
- Token dependencies: `space.3`, `space.4`, `radius.md`, `color.border.default`.

### ButtonLink
- Allowed variants: `primary`, `secondary`, `tertiary`, `text`.
- Forbidden variants: gradient buttons, pulsing CTA animation.
- Token dependencies: `radius.md`, `space.2`, `space.4`, `font.weight.semibold`, `elevation.focus`.

### SectionHeader
- Allowed variants: `standard`, `with-kicker`.
- Forbidden variants: decorative script heading style.
- Token dependencies: `font.size.2xl`, `font.size.3xl`, `space.3`, `color.text.primary`.

### Card
- Allowed variants: `default`, `outlined`, `elevated`.
- Forbidden variants: ad-hoc one-off card styles outside token system.
- Token dependencies: `radius.lg`, `space.4`, `elevation.1`, `elevation.2`, `color.border.default`.

### Table
- Allowed variants: `data`, `fees`.
- Forbidden variants: merged complex cells on mobile without fallback.
- Token dependencies: `font.size.sm`, `space.2`, `space.3`, `color.border.default`, `color.bg.subtle`.

### FAQAccordion
- Allowed variants: `single-open`, `multi-open`.
- Forbidden variants: hidden answer text requiring hover.
- Token dependencies: `space.4`, `radius.md`, `color.border.default`, `elevation.none`.

## 14) Page section contracts

- Home must include: `Hero`, `QuickAccessCard` grid, `AnnouncementBand`, research/services previews, news/events lane, partners proof, `SiteFooter`.
- Department pages must include: `DepartmentHero`, `DepartmentTabs`, overview, related entities, contact.
- Service pages must include: requirements/process/fees via `Table`, FAQs via `FAQAccordion`, contact actions.
- News & Events hub must separate `NewsCard`, `EventCard`, and announcements.
- Search results page must include `SearchBox` + `SearchResultCard` list with content-type indicators.

## 15) Accessibility rules

- WCAG 2.2 AA-aligned implementation is required.
- Keyboard operability required for all nav, tabs, accordions, search, dialogs.
- Visible focus state must use tokenized focus ring (`color.focus.ring` + `elevation.focus` behavior).
- Heading order must be semantic and sequential.
- Tables require header associations and mobile-readable fallback.
- All controls must have accessible names; icon-only controls require labels.

## 16) Responsive behavior rules

- Breakpoints:
  - Mobile: `< 768px`
  - Tablet: `768px - 1023px`
  - Desktop: `>= 1024px`
- Grid behavior:
  - Mobile: single column.
  - Tablet: two columns where readability allows.
  - Desktop: multi-column institutional layouts.
- Navigation:
  - Mega nav desktop only.
  - Drawer nav on mobile/tablet.

## 17) Content density rules

- Home: medium density, high scannability.
- Department/research pages: medium-high density with clear sectional anchors.
- Service/fees pages: high clarity, low decorative load.
- Cards:
  - Title max 2 lines.
  - Summary max 3 lines in index contexts.
- Avoid overcrowding by enforcing tokenized spacing and rhythm.

## 18) Do examples

- Use `ButtonLink` `primary` for one primary action per section.
- Use `AnnouncementBand` only for time-bound notices.
- Use authentic research/clinic imagery with descriptive alt text.
- Keep CTAs explicit: “View Clinic Fees”, “Drug Analysis Requirements”.
- Use `Table` `fees` variant for operational pricing and requirements.

## 19) Do-not examples

- Do not use decorative gradients, glassmorphism, or playful startup motifs.
- Do not add unapproved card/button variants.
- Do not hardcode hex, px spacing, radius, or shadows outside token system.
- Do not ship pages with placeholder institutional-critical content.
- Do not start UI-heavy implementation with missing tokens/contracts.

## 20) Astro/Tailwind implementation notes

- Tokens exported from this file are source-of-truth for CSS/Tailwind theme variables.
- In Astro components, use semantic section landmarks and tokenized utility classes only.
- Tailwind config/theme mapping must consume exported token outputs (no parallel ad-hoc theme).
- Prefer reusable primitives:
  - `Container` for width/gutter
  - `Section` for vertical rhythm
  - `Card` + variants for all card families
- Enforce variant safety in component props (TypeScript string unions where available).

## 21) Change-control rule for future design updates

- Any design change must update:
  1. `docs/02_design/DESIGN.md` (this contract),
  2. token export artifacts (`src/design/tokens.json`, `src/styles/design-theme.css`),
  3. affected component contracts.
- If a requested UI behavior has no token/contract:
  - Stop implementation,
  - Propose contract patch first,
  - Approve and merge contract update,
  - Then proceed with UI implementation.
- No exceptions for “quick fixes” on production-facing components.



## docs/03_architecture/04_architecture.md
# CPMR v5 Astro Architecture

## 1. Architecture overview
CPMR v5 uses a static-first Astro architecture for the public website. The MVP is generated at build time into `dist` and deployed to shared hosting without requiring a persistent Node server, database, or SSR-only runtime for public browsing. Content is modeled as structured collections so key institutional entities (departments, services, staff, projects, publications, products, news, events, announcements, media, downloads) can scale safely and consistently.

This architecture prioritizes:
- institutional trust and content completeness over novelty,
- predictable content operations for non-technical editors,
- accessibility and performance on typical mobile conditions,
- strict separation between public static pages and any future dynamic app layer.

## 2. Stack decision and rationale
### Selected stack
- **Framework:** Astro (SSG mode for MVP public site)
- **Styling:** Tailwind CSS mapped to DESIGN.md tokens
- **Content modeling:** Astro Content Collections (`src/content/*`)
- **Search:** Static client-side search index (JSON-based)
- **Media/image handling:** Astro assets + optimized image pipeline
- **Deployment target:** Shared hosting via static `dist` output

### Rationale
- Astro minimizes shipped JavaScript and supports content-heavy institutional websites well.
- Static generation aligns with shared-hosting constraints and low-ops maintenance.
- Content Collections enforce schema and prevent fragile free-form page growth.
- Tailwind + token contract allows fast implementation while preserving design governance.

## 3. Static-first deployment model
- Public pages are pre-rendered at build time (`output: "static"`).
- Build artifact is `dist/` and must be deployable as static files only.
- MVP public pages cannot depend on SSR-only APIs, runtime databases, or server functions.
- Optional client-side interactivity is allowed only where progressive enhancement is needed (e.g., search UI, accordions), and must degrade gracefully.

## 4. Folder structure
```text
docs/
  00_source/
  01_planning/
  02_design/
  03_architecture/
  04_stories/
src/
  components/
    common/
    navigation/
    cards/
    content/
  layouts/
  pages/
    index.astro
    about/
    research/
    services/
    products/
    news/
    events/
    announcements/
    resources/
    contact/
    departments/[slug]/
  content/
    departments/
    staff/
    projects/
    publications/
    services/
    products/
    news/
    events/
    announcements/
    media/
    downloads/
    pages/
  data/
    navigation/
    footer/
  lib/
    content-mappers/
    search/
    seo/
    validation/
  styles/
```

## 5. Astro routing model
- Route model is file-based and static by default.
- Core route groups:
  - `/` (Home)
  - `/about/*`
  - `/research/*`
  - `/services/*`
  - `/products/*`
  - `/news/*`
  - `/events/*`
  - `/announcements/*`
  - `/careers/*`
  - `/resources/*`
  - `/contact`
  - `/search`
  - `/departments/[slug]/*`
- Dynamic content routes (e.g., `/projects/[slug]`, `/publications/[slug]`) use `getStaticPaths` generated from collections.

## 6. Content collections model
- Every repeatable institution object is a typed collection schema with frontmatter validation.
- Required collections:
  - `departments`, `staff`, `projects`, `publications`,
  - `services`, `products`,
  - `news`, `events`, `announcements`,
  - `media`, `downloads`,
  - `pages` (institutional static pages with structured metadata).
- Shared fields: `title`, `slug`, `status`, `lastReviewed`, `seo`, `ownerUnit`.
- Relationship fields use slug references (e.g., department links to staff/project/publication/news arrays).

## 7. Department mini-site engine
- Departments are generated from collection entries, not hardcoded pages.
- Required route pattern:
  - `/departments/[slug]`
  - `/departments/[slug]/staff`
  - `/departments/[slug]/publications`
  - `/departments/[slug]/news`
- Each department entry must include overview, functions/mandate, contact block, and linked entities.
- Page generation is template-driven using shared components to keep behavior and style consistent.

## 8. Staff/profile architecture
- Staff and leadership are modeled as structured profile entries.
- Mandatory profile fields: name, role, department, qualifications, bio, image, visibility rules, optional contact.
- Route model:
  - `/people/[slug]` or `/staff/[slug]` (project naming decision must be consistent)
- Department pages resolve staff relationships at build time.
- Governance pages (Executive Director, Deputy Executive Director, management/board) consume same profile model with role tags.

## 9. Research/publications architecture
- Research area uses two linked collections: `projects` and `publications`.
- Project pages include background, objectives, activities, status, outputs, collaborators, contact.
- Publication pages include citation metadata (authors, year, source, DOI/link/file).
- Cross-linking:
  - project -> department(s), publication(s)
  - publication -> project(s), department(s), author profile references
- Index pages support filtering with precomputed static indexes.

## 10. Services/products architecture
- Services and products are separate domains with tailored templates.
- Services model operational workflows (requirements, process, fees, FAQs, forms, contact).
- Products model category-first institutional product information (not ecommerce checkout).
- Product categories required for MVP: capsules, decoctions, ointments, powders, roots, teas.
- Service and product records are content-managed to prevent code edits for routine updates.

## 11. News/events/announcements architecture
- Three distinct collections and route spaces:
  - **News:** editorial/institutional updates.
  - **Events:** scheduled activities with lifecycle metadata.
  - **Announcements:** urgent/time-bound notices.
- Homepage preview pulls latest content from each model separately.
- Announcements support active window filtering (`startDate`, `endDate`, `priority`).
- Metadata sanitization is required in rendering pipeline to prevent noisy excerpts.

## 12. Media gallery architecture
- `media` collection stores structured media entries (photo/video with caption and category).
- Route model:
  - `/media` (or nested under `/news/media`)
  - optional `/media/[slug]` detail.
- Gallery UI must be keyboard-accessible and avoid auto-play with sound.
- Media entries support contextual links to departments, events, or news.

## 13. Downloads architecture
- `downloads` collection powers `/resources/downloads` and category-filter pages.
- Required metadata: title, category, owning unit, date, file type, file path/link.
- Documents are grouped by categories (forms, reports, brochures, policies, annual reports, etc.).
- Download cards/list rows are generated from structured data and indexed by search.

## 14. Static search architecture
- Search is client-side, serverless, and built from a pre-generated JSON index.
- Index build step aggregates all public collections and selected page metadata.
- Indexed content types: pages, departments, staff, services, projects, publications, downloads, products, news, events, announcements.
- Search UI includes query input + type filters and must function without backend services.
- No server runtime is required for query execution.

## 15. Image and asset strategy
- Use Astro image optimization and responsive dimensions to reduce payload and avoid layout shift.
- All meaningful images require alt text; contextual media should include captions.
- Assets are organized by domain (`/public/images/...` or content-linked asset references).
- File-size guardrails and dimensions are validated in CI/content checks.
- Prefer authentic CPMR imagery over generic stock visuals.

## 16. DESIGN.md integration strategy
- `docs/02_design/DESIGN.md` is the design contract source of truth.
- UI implementation must consume tokenized colors, spacing, typography, radius, elevation, and z-index.
- No component may introduce unapproved visual variants or literal design values outside token rules.
- Any missing token/contract blocks implementation until DESIGN.md is updated.
- Architecture templates map directly to approved component contracts (Hero, Card families, Table, AnnouncementBand, Footer, etc.).

## 17. Tailwind strategy
- Tailwind theme is mapped from design tokens (no parallel ad-hoc theme definitions).
- Use semantic utility composition and reusable component classes for consistency.
- Prefer component-driven patterns:
  - `Container`, `Section`, `Card`, `ButtonLink`, `Table`, `FAQAccordion`.
- Enforce variant safety via typed component props where possible.
- Keep CSS output lean by limiting arbitrary values and avoiding utility sprawl.

## 18. Accessibility strategy
- Target WCAG 2.2 AA-aligned implementation.
- Global requirements:
  - skip link,
  - keyboard-operable nav, search, tabs, accordions, dialogs,
  - visible focus styling,
  - semantic landmarks/headings,
  - labeled forms and accessible errors,
  - table semantics with mobile fallbacks,
  - reduced-motion support.
- Accessibility checks are part of definition-of-done for each story.

## 19. Performance strategy
- Performance-first defaults: static HTML delivery, minimal client JS, optimized media.
- Budget controls:
  - enforce image compression and responsive image sets,
  - lazy load non-critical media,
  - avoid heavy third-party scripts on core pages.
- Core Web Vitals target guidance:
  - LCP <= 2.5s,
  - CLS <= 0.1,
  - INP <= 200ms (where measurable).

## 20. SEO/metadata strategy
- Every indexable page includes title, description, canonical URL, and social metadata.
- Content types (news/events/publications/projects) emit structured metadata consistently.
- Generate XML sitemap and maintain robots directives.
- Slug hygiene and excerpt sanitization are enforced in content pipeline.
- Internal linking strategy emphasizes departments, services, and research discoverability.

## 21. Shared-hosting deployment strategy
- Deploy static `dist` build artifact to shared hosting environment.
- Required ops workflow:
  1. Pull content updates,
  2. run build,
  3. publish `dist`.
- No always-on server process is required for MVP public browsing.
- Environment usage for public site should be minimal and build-time only.

## 22. Optional Decap CMS layer
- Decap CMS can be added as an editorial layer over markdown/content collections.
- Scope:
  - non-technical editing,
  - draft/review/publish flow via Git-based workflow,
  - structured field forms per collection.
- Guardrail: CMS is optional and must not alter the static deployment contract.
- Public pages remain SSG outputs generated from repository content.

## 23. Optional future app layer
- Advanced dynamic capabilities (portals, workflows, personalization, transactional systems) live in a separate app layer.
- This future layer may use Next.js/Supabase or another backend-capable stack.
- Separation rule:
  - no coupling that makes static public pages depend on dynamic services.
- Integration between layers should occur via links/APIs, not shared runtime requirements for MVP pages.

## 24. Validation and CI strategy
- CI pipeline validates:
  - content schema correctness,
  - broken internal links,
  - search index generation,
  - build success for static output,
  - linting and formatting,
  - accessibility smoke checks on key templates.
- Optional quality checks:
  - Lighthouse budgets on critical routes,
  - metadata completeness checks,
  - image dimension/size policy checks.
- Build must fail fast on schema or contract violations.

## 25. Security and secrets rules
- Public static site must not expose secrets in source, content, or built assets.
- Secrets (if any) are build-time only and sourced from secure environment configuration.
- Forms/integrations must use anti-spam and validation controls.
- Dependency and static-site supply chain hygiene:
  - pin/update dependencies responsibly,
  - run audit checks in CI,
  - avoid untrusted client-side scripts.

## 26. Risks and mitigations
- **Risk:** Incomplete migration for high-value institutional pages.
  - **Mitigation:** launch gates for Clinic, DAU, departments, leadership, projects, products, deep footer.
- **Risk:** Operational content becomes stale (fees, contacts, hours).
  - **Mitigation:** owner assignment, review dates, structured fields, editorial workflow.
- **Risk:** Design drift from contract.
  - **Mitigation:** enforce DESIGN.md token/component rules in implementation and review.
- **Risk:** Static search quality degrades with content growth.
  - **Mitigation:** scheduled index QA, relevance tuning, type filters.
- **Risk:** Future dynamic work pollutes MVP static guarantees.
  - **Mitigation:** architecture boundary and separate deployment lifecycle for app layer.

## 27. Handoff notes for story generation and human-supervised execution
- Story generation should slice work by capability with acceptance criteria tied to PRD requirements and this architecture.
- Priority implementation sequence:
  1. Core layout/nav/footer + routing scaffold,
  2. content collection schemas + seed content structures,
  3. department mini-site engine,
  4. Clinic/DAU/service templates,
  5. research/publications/staff templates,
  6. news/events/announcements/media/downloads,
  7. static search,
  8. final accessibility/performance/SEO hardening.
- Human-supervised checkpoints are mandatory for:
  - sensitive content validation (fees, governance, leadership, contacts),
  - design contract compliance,
  - release readiness sign-off.
- Workflow guardrails for implementation readiness:
  - Quality validation is human-owned and must not depend on a dedicated QA agent role.
  - Backlog sequencing and acceptance are human-owned and must not depend on a dedicated Scrum Master agent role.
- Non-negotiable enforcement for implementation teams:
  - static `dist` output for public website,
  - no SSR-only MVP dependency,
  - department pages generated from content/data (no hardcoded department pages),
  - search functional without server,
  - future dynamic systems separated from public static site.


 
---
 
# STRICT EXECUTION RULES
 
1. Implement only this story.
2. Do not implement any other story.
3. Do not change product scope.
4. Do not modify forbidden files.
5. Do not add dependencies unless the architecture explicitly permits them.
6. Preserve Astro static output compatibility.
7. Do not introduce SSR-only behavior.
8. Do not invent UI styles outside DESIGN.md.
9. Do not hardcode department pages.
10. Do not remove existing working features unless required by this story.
11. Do not mark the story DONE.
12. Do not self-approve acceptance validation.
13. Keep the implementation minimal, production-grade, and aligned with the architecture.
14. Stop if authoritative documents conflict.
15. Stop if the implementation requires a decision not covered by PRD, UX, DESIGN.md, or Architecture.
 
---
 
# REQUIRED OUTPUT AFTER IMPLEMENTATION
 
Return the following sections:
 
1. Story implemented: Yes or No
2. Files changed
3. Acceptance criteria coverage
4. Verification commands to run
5. Risks or unresolved issues
6. Recommended next step
 
Begin implementation now.
