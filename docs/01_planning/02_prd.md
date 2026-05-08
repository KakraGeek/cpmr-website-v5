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
