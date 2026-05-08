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
