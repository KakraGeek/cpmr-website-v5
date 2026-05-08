# CPMR v5 Content Architecture and CMS Strategy Addendum

## 1. Purpose of the Content Architecture Layer
The content architecture layer is the binding contract between content authors, UX/design, Astro implementation, story generation, and QA validation.  
This layer SHALL:
- define where editable institutional content is stored,
- define which content patterns are allowed or forbidden,
- ensure all public pages remain static-build compatible,
- ensure editorial updates do not require template hardcoding,
- govern Sprint Runner YAML story generation for content-heavy work.

No story, component, page template, or content model may bypass this contract.

## 2. Public Site Architecture Decision
The CPMR public website SHALL use Astro static generation as the authoritative public delivery model.
- `astro.config.*` SHALL remain configured for static output.
- public browsing SHALL be served from static build artifacts only.
- content rendering SHALL occur at build time from repository-managed sources.
- no public page SHALL require runtime SSR to resolve institutional content.

## 3. CMS Strategy Decision
Phase 1 CMS strategy is Git-backed structured content with Decap CMS as the preferred editorial interface.
- Decap CMS SHALL edit repository content only.
- Decap CMS SHALL not introduce server-side runtime dependencies into public rendering.
- content schemas SHALL remain owned in the Astro codebase and content folders.
- editorial workflow SHALL support draft -> review -> publish states through Git workflow.

## 4. Static Deployment Constraints
All content and CMS decisions SHALL preserve shared-hosting static deployment.
- `npm run build` SHALL generate deployable static `dist` output.
- no dependency on Node server processes SHALL exist in production hosting.
- no dependency on database reads during public request handling SHALL exist.
- no dependency on runtime API fetches for required page body content SHALL exist.

## 5. Editable Content Principles
Editable institutional content SHALL never be embedded as hardcoded source text in Astro templates.
- components SHALL be presentation-focused.
- templates SHALL consume content records, not author raw institutional prose.
- high-change institutional data (fees, contacts, hours, staff, leadership, announcements) SHALL be content-managed.
- content records SHALL be structured, typed, and reviewable.

## 6. Content Ownership Rules
Each editable content domain SHALL have an explicit content owner and reviewer.
- ownership metadata SHALL be required per item (`ownerUnit`, `lastReviewed`, `status`).
- sensitive domains (fees, governance, official notices) SHALL require reviewer sign-off before publish.
- content without ownership metadata SHALL fail content governance checks.
- stories adding new content types SHALL define owner and review cadence in acceptance criteria.

## 7. Allowed Content Sources
Editable public institutional content is allowed only from:
- `src/content` (structured markdown/content collection entries),
- `src/data` (structured navigation/config JSON/TS data),
- `public/documents` (public downloadable files),
- `public/images` (public image assets).

Allowed examples:
- `src/content/services/clinic.md`
- `src/content/departments/phytochemistry.md`
- `src/data/navigation/main.ts`
- `public/documents/forms/dau-submission-form.pdf`
- `public/images/departments/pharmacology/lab-1.jpg`

## 8. Forbidden Content Practices
The following practices are forbidden:
- hardcoding editable institutional text directly inside `.astro` templates,
- embedding fee tables directly in component markup,
- storing canonical page copy inside component prop defaults,
- loading required page content from undocumented external URLs at runtime,
- bypassing content schemas with ad-hoc untyped blobs,
- introducing SSR-only content fetch paths.

Forbidden examples:
- writing clinic fee rows directly in `src/pages/services/clinic.astro`,
- hardcoding board member names in a layout component,
- pulling homepage notices from runtime database fetch in public page rendering.

## 9. Content Folder Standards
The repository SHALL maintain domain-based content organization under `src/content`.
- one folder per content domain,
- one schema contract per collection in `src/content/config.ts`,
- one item per file for repeatable entities,
- slug-safe file naming (`lowercase-kebab-case`),
- canonical permalink ownership at content item level.

Minimum required domain folders:
- `src/content/pages`
- `src/content/departments`
- `src/content/staff`
- `src/content/projects`
- `src/content/publications`
- `src/content/services`
- `src/content/products`
- `src/content/news`
- `src/content/events`
- `src/content/announcements`
- `src/content/downloads`
- `src/content/media`

## 10. Structured Data Standards
Structured domains SHALL include typed frontmatter fields and relationship keys.
- every item SHALL include: `title`, `slug`, `status`, `lastReviewed`, `ownerUnit`.
- relationship-capable domains SHALL include reference arrays by slug.
- date-based domains SHALL include ISO dates.
- status SHALL be one of `draft`, `review`, `published`.
- invalid schema entries SHALL block build and story completion.

Allowed structured data examples:
- `services`: `requirements`, `fees`, `operatingHours`, `faq`, `contact`
- `events`: `startDate`, `endDate`, `venue`, `status`
- `announcements`: `startDate`, `endDate`, `priority`

## 11. Markdown Content Standards
Markdown body content SHALL be publication-ready, factual, and structured.
- no lorem ipsum or placeholder copy is allowed in publishable content.
- heading hierarchy SHALL start at `##` within content body when page template provides `h1`.
- tables SHALL be used only for actual tabular data (fees, schedules, specifications).
- external claims SHALL avoid unverifiable assertions.
- content item SHALL include reviewer-ready metadata before publish.

## 12. Image and Document Management Standards
Media and document assets SHALL be managed as first-class content artifacts.
- images SHALL be optimized and dimensioned before publish.
- informative images SHALL include alt text in content metadata.
- documents SHALL include title, category, owner, date, and file type metadata.
- public documents SHALL reside in `public/documents` only.
- public images SHALL reside in `public/images` only.

Allowed:
- storing annual report PDFs in `public/documents/reports/`
- referencing image paths from content frontmatter

Forbidden:
- storing downloadable PDFs in `src/content`
- hotlinking critical institutional documents from third-party drives

## 13. Navigation Data Strategy
Navigation SHALL be data-driven from `src/data`, not hardcoded in header/footer components.
- main navigation links SHALL live in `src/data/navigation/*`.
- footer link groups SHALL live in `src/data/footer/*`.
- labels and URLs SHALL be editable through data files compatible with future Decap collections.
- nav edits SHALL not require component structural rewrites.

## 14. Homepage Content Strategy
Homepage content SHALL be composed from managed content/data modules in this fixed order:
1. Hero (2 primary CTAs only)
2. Quick Access
3. Announcement band
4. Mandate snapshot
5. Research highlights
6. Service pathways
7. News and Events preview
8. Product categories preview
9. Partners/affiliations trust strip
10. Deep institutional footer

Homepage modules SHALL read from content/data sources; no module copy may be template-hardcoded except immutable UI microcopy.

## 15. Department Content Strategy
Departments SHALL use content-driven mini-site architecture.
- required routes: `/departments/[slug]`, `/departments/[slug]/staff`, `/departments/[slug]/publications`, `/departments/[slug]/news`
- department landing SHALL include mandate/functions and contact block.
- department links to staff/publications/news SHALL be relationship-driven.
- department pages SHALL not be hand-built one-off static templates per department.

## 16. News and Events Content Strategy
News, events, and announcements SHALL remain separate content models.
- `news` is editorial updates.
- `events` is scheduled activities.
- `announcements` is urgent/time-bound notices.
- homepage preview SHALL keep these domains separated.
- metadata sanitation SHALL prevent excerpt noise leakage.

Mixing these domains in one generic collection is forbidden.

## 17. Publications Content Strategy
Publications SHALL be modeled as structured records, not embedded prose blocks.
- required fields: title, authors, year, source, department/project links, file/link.
- publication index pages SHALL be generated from collection data.
- department publication pages SHALL filter by relation, not duplicate static content.
- citation metadata SHALL be required for publish state.

## 18. Staff and Leadership Content Strategy
Staff and leadership SHALL use shared structured profile modeling.
- leadership profiles SHALL be tagged profiles, not separate hardcoded pages.
- required fields: name, role, department/unit, qualifications, bio, visibility controls.
- profile contact visibility SHALL be explicit.
- department pages SHALL resolve profile links from relationships.

Hardcoding staff cards directly in template markup is forbidden.

## 19. Downloads and Forms Content Strategy
Downloads/forms SHALL be content-indexed and file-backed.
- files SHALL live in `public/documents`.
- index metadata SHALL live in `src/content/downloads`.
- each item SHALL include category and owning unit.
- resources page SHALL be generated from metadata collection entries.

Allowed categories:
- forms
- reports
- brochures
- policies
- annual reports

## 20. Future Decap CMS Integration Rules
Decap CMS integration SHALL preserve static Astro architecture.
- Decap SHALL edit allowed content sources only.
- Decap config SHALL map to existing collection schemas and folders.
- Decap SHALL not require SSR, runtime DB, or dynamic server adapters.
- Decap editorial preview, if used, SHALL remain build-time or local tooling scoped.
- Decap adoption SHALL not change public route contract.

## 21. Future Supabase/Next.js Dynamic Layer Boundary
Future dynamic systems may exist but SHALL be isolated from public Astro architecture.
- Supabase or Next.js admin workflows SHALL run as separate applications/services.
- public Astro pages SHALL not require those systems to render required content.
- integration boundary SHALL be asynchronous content synchronization into allowed sources.
- failure of dynamic layer SHALL not break public static browsing.

## 22. Sprint Runner YAML Story Requirements
All Sprint Runner stories touching content SHALL inherit this document.
Mandatory YAML fields for content stories:
- `content_sources_used`
- `content_collections_affected`
- `hardcoding_check`
- `static_compatibility_check`
- `decap_compatibility_check`
- `owner_and_review_metadata_check`
- `architect_gate_required`

Story SHALL be rejected when:
- content source is outside allowed set,
- editable content is hardcoded in templates,
- acceptance criteria omit static deployment compatibility.

## 23. Dev Agent Content Rules
Dev implementation rules for content-related stories:
- components SHALL accept content/data props and render only.
- templates SHALL not author institutional body copy.
- no content schema changes without architect-gated review.
- all added content files SHALL pass schema and lint/build checks.
- relationship mapping SHALL use canonical slug references.

Mandatory pre-merge commands:
- `npm run build`
- `npx astro check`
- `npm run lint`
- `npm run build:search-index` (when indexed domains changed)

## 24. QA Validation Rules
QA SHALL enforce content architecture compliance as release gate.
Required QA checks:
- verify no editable content is hardcoded in templates/components,
- verify changed content exists only in allowed sources,
- verify build succeeds as static output,
- verify navigation/footer changes come from `src/data`,
- verify content-heavy pages remain functional without runtime APIs,
- verify schema validity and relationship integrity.

A content story fails QA if any mandatory check fails.

## 25. Architect Gate Rules for Content Stories
Architect gate approval is mandatory when a story:
- introduces or modifies content collection schema,
- changes content-source boundaries,
- changes CMS integration behavior,
- introduces dynamic-layer dependency risk,
- modifies rules affecting shared-hosting static compatibility.

No such story may merge without explicit Architect gate pass criteria in story evidence.

## 26. Shared Hosting Preservation Rules
Shared-hosting compatibility SHALL be preserved in every content and CMS change.
- no server adapter installation for public rendering,
- no runtime content API required for page completeness,
- no build step that requires private infrastructure unavailable to shared hosting operators,
- deploy artifact SHALL remain static files suitable for standard shared-host upload.

## 27. Forbidden Implementation Patterns
The following patterns are explicitly prohibited:
- SSR-only content rendering for public pages,
- database fetch during public page render for required institutional text,
- hardcoded operational details in Astro components,
- separate unpublished copy source not traceable to allowed folders,
- one-off content duplication across multiple page templates,
- schema bypass using untyped frontmatter.

## 28. Migration Strategy from Hardcoded Content
When legacy hardcoded content exists, migration SHALL follow this sequence:
1. inventory hardcoded editable content blocks,
2. map each block to target collection or data file,
3. create schema fields for missing structured needs,
4. move content into `src/content` or `src/data`,
5. refactor templates to consume mapped data,
6. run static build and schema validation,
7. add/update YAML story acceptance checks for future regression prevention.

No migrated page is complete until hardcoded editable content is removed.

## 29. Example Recommended Folder Structure
The following structure is the authoritative baseline:

docs/
  03_architecture/
    05_content_architecture_and_cms_strategy.md
src/
  content/
    pages/
      about-overview.md
      mission-and-vision.md
    departments/
      clinical-research.md
      phytochemistry.md
    staff/
      executive-director.md
      head-pharmacology.md
    projects/
      anti-malaria-program.md
    publications/
      plant-medicine-trial-2025.md
    services/
      clinic.md
      drug-analysis-unit.md
    products/
      capsules.md
      decoctions.md
    news/
      outreach-program-launch.md
    events/
      annual-scientific-conference-2026.md
    announcements/
      holiday-clinic-hours.md
    downloads/
      dau-submission-form.md
      annual-report-2025.md
    media/
      lab-upgrade-gallery.md
  data/
    navigation/
      main.ts
      utility.ts
    footer/
      links.ts
      trust.ts
public/
  images/
    departments/
    staff/
    news/
  documents/
    forms/
    reports/
    policies/

## 30. Final Non-Negotiable Governance Rules
1. Public CPMR website SHALL remain Astro static-output compatible at all times.  
2. Shared-hosting deployment compatibility SHALL never be broken by content or CMS changes.  
3. Editable institutional content SHALL never be hardcoded in Astro templates/components.  
4. Templates/components SHALL remain presentation-focused and data-driven.  
5. Editable content sources are restricted to `src/content`, `src/data`, `public/documents`, `public/images`.  
6. Decap CMS is the preferred Phase 1 editor and SHALL operate without SSR dependency.  
7. Future Supabase/Next.js systems SHALL remain separate from public Astro runtime requirements.  
8. Sprint Runner YAML stories SHALL enforce this document’s source rules and hardcoding checks.  
9. Content-heavy stories SHALL prove future Decap compatibility in acceptance criteria.  
10. Any violation of these rules SHALL block merge and release until corrected.
