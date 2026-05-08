# CPMR v5 Institutional Website Rebuild - Analysis Artifact

## 1. Executive summary
CPMR v5 is an institutional transformation effort, not a visual refresh. The old site contains deeper operational and research substance, while the current Vercel redesign provides cleaner UX/technical foundations but is still content-thin for a national research center. The strategy must treat **department mini-sites as the core architecture** and **shared hosting as a hard delivery constraint**, while migrating and restructuring critical institutional content (services, research, leadership, products, events, media, search, footer credibility, and metadata hygiene) into governed, maintainable publishing workflows.

## 2. Problem statement
CPMR currently risks launching a modern-looking site that communicates less institutional value than the old platform. High-intent users (patients, manufacturers, researchers, partners, media, and stakeholders) cannot reliably discover complete service, research, and governance information from the current redesign, reducing trust, discoverability, and operational usefulness.

## 3. Institutional transformation objectives
- Reposition CPMR online as Ghana's authoritative plant medicine research institution.
- Publish a department-centered knowledge architecture that scales with institutional growth.
- Improve service discovery for clinic and Drug Analysis Unit (DAU) users.
- Increase visibility of research projects, publications, and staff expertise.
- Improve public trust signals (leadership, partners, governance, complete footer pathways).
- Enable sustainable content operations under BMAD v6 human-supervised governance.

## 4. Audience groups and task priorities
- Patients/public: find clinic hours, fees, insurance, and contact quickly.
- Herbal product manufacturers: understand DAU requirements, fee model, submission process, and turnaround.
- Researchers/academics: discover departments, projects, publications, and experts.
- Government/policy stakeholders: verify mandate, leadership, outputs, and institutional credibility.
- Partners/donors/media: evaluate partnerships, announcements, events, and media evidence.

Task priority order: **Service access -> Institutional credibility -> Research discovery -> Ongoing communications**.

## 5. Old CPMR site content value and risks
**Value**
- Rich institutional history, mandate framing, vision/mission, and endorsement messaging.
- Existing news/events continuity and institutional memory.
- Surface-level evidence of service and research pillars.

**Risks**
- Outdated IA and UX patterns can hide critical content.
- Inconsistent structure and metadata quality reduce findability.
- Legacy content quality varies and needs verification before migration.

## 6. Current Vercel redesign gaps
- Missing institutional depth across key pages (departments, leadership, research projects, service detail).
- Homepage is cleaner but lacks enough quick-access pathways for high-intent tasks.
- Service pages do not yet expose complete clinic/DAU operational detail.
- News/events/media architecture is incomplete.
- Footer depth and partner credibility proof are underdeveloped.
- Search/discovery and metadata controls are not yet institutional-grade.

## 7. University of Ghana benchmark patterns to adapt
Adapt (not clone) these patterns:
- Utility + main navigation layering for institutional breadth.
- Distinct content lanes for news, announcements, and events.
- Featured links for high-priority institutional tasks.
- Deep footer architecture for discovery and trust reinforcement.
- Consistent cadence of fresh institutional publishing.

## 8. Client feedback translated into requirements
Client feedback maps to concrete requirements:
- Restore and modernize missing high-value content before launch.
- Implement structured, reusable templates for departments/services/research/staff.
- Remove content-thin placeholders; publish complete minimum viable institutional pages.
- Improve homepage utility with quick links, credibility signals, and dynamic updates.
- Govern content updates with role clarity and review cadence.

## 9. Shared-hosting constraint analysis
**Locked decision**: deployment must run on shared hosting.

Implications:
- Prefer static-first output with low runtime dependency.
- Avoid architecture requiring persistent server compute or proprietary edge runtime.
- Keep operational complexity, hosting cost, and maintenance burden low.
- Plan content workflows around build/publish discipline rather than runtime-heavy behavior.

## 10. Why Astro is the public website stack
**Locked decision**: Astro static public site.

Astro fits because it:
- Produces static assets suitable for shared hosting.
- Supports fast, content-first institutional pages with minimal JS by default.
- Encourages maintainable component architecture without requiring server runtime.
- Aligns with performance, security, and low-ops institutional needs.

## 11. Why Next.js is not the MVP public-site stack
Given current constraints/objectives, Next.js is not the MVP public stack because:
- Shared-hosting-first deployment disfavors runtime/hosting assumptions commonly used for full Next.js capability.
- MVP priority is institutional content completeness and discoverability, not advanced runtime features.
- Operational simplicity and low-cost maintainability are higher-order requirements.

This is a sequencing decision, not a universal rejection of Next.js.

## 12. Department mini-site rationale
Department mini-sites are the **architectural core** because they:
- Mirror CPMR's real institutional structure.
- Create scalable ownership boundaries for content governance.
- Improve cross-linking between staff, projects, publications, services, and news.
- Enable incremental growth without redesigning global IA repeatedly.

## 13. Research, publications, and staff visibility requirements
- Department landing pages with mandate, focus areas, and contact ownership.
- Project pages for named therapeutic streams and outcomes.
- Publications index with filterability and citation metadata.
- Staff profile visibility (role, expertise, affiliations, selected outputs).
- Clear collaboration and research-contact pathways.

## 14. Clinic and Drug Analysis Unit service-discovery requirements
**Clinic**
- Operating hours, consultation/lab/diagnostic fee tables, insurance status, and visit instructions.

**DAU**
- Intake requirements, sample specs, analysis process, turnaround expectations, fee model, and report collection process.

Both require high-visibility homepage and service-navigation entry points.

## 15. News, events, announcements, and media requirements
- Separate information models and UI for news, events, and announcements.
- Events should include date/time/venue/status and archive behavior.
- Announcements should support urgency windows and expiry.
- Media gallery should provide institutional evidence of activity and outreach.

## 16. Search and discovery requirements
- Site-wide search must index pages, departments, staff, services, projects, publications, products, and news/events.
- Support basic filtering by content type and department.
- Search must be visible in primary navigation and usable on mobile.

## 17. Footer and credibility requirements
Footer must function as an institutional discovery hub:
- Column groups for About, Research, Services, Products, News/Resources, Contact.
- Verified partner/affiliation credibility elements.
- Contact completeness (phone, email, location, office context).
- Legal/policy and governance pathways where applicable.

## 18. CMS/content governance risks
- If content ownership is unclear, site quality will decay regardless of design quality.
- Hardcoded operational data (fees/hours/staff) will become stale quickly.
- Missing review cadence increases misinformation risk.
- Weak role controls increase publishing errors.

Mitigation: define owners, review cycles, and approval paths under BMAD human supervision.

## 19. Accessibility risks
- Incomplete heading hierarchy and landmark semantics can block screen-reader flow.
- Low-contrast visuals and weak focus states reduce usability.
- Complex tables (fees/services) may be unreadable on mobile without accessible patterns.
- Missing alt text and descriptive links reduce comprehension.

## 20. SEO and metadata risks
- Thin metadata and inconsistent titles/descriptions reduce discovery.
- Poor canonical and Open Graph hygiene causes duplicate/confusing indexing.
- Dirty excerpt content (leakage/noise) damages credibility and click-through quality.
- Missing structured metadata for institutional content limits search richness.

## 21. Performance risks
- Heavy hero/media assets can degrade mobile performance under Ghanaian network conditions.
- Unbounded JS or third-party scripts can hurt Core Web Vitals.
- Layout instability from unmanaged media dimensions can reduce trust/UX quality.

## 22. Content migration risks
- Legacy content may include outdated fees, names, or organizational details.
- Direct copy migration can preserve old structural problems.
- Missing verification workflow can publish inaccurate institutional claims.
- Partial migration can create broken user journeys even if design is polished.

## 23. Success metrics
- High-intent task completion: users can reach Clinic and DAU essential info within 1-2 interactions.
- Content completeness: required departments, leadership, projects, products, events/media, and footer pathways published.
- Discoverability: measurable increase in search usage success and reduced dead-end navigation.
- Trust indicators: partner/affiliation and governance pages are complete and visited.
- Quality baselines: accessibility, metadata, and performance checks pass agreed thresholds.

## 24. Assumptions
### Locked decisions (not open for debate in this artifact)
- Astro static public site is the selected MVP stack.
- Shared hosting is a hard deployment constraint.
- DESIGN.md governance applies to design/system decisions.
- BMAD v6 human-supervised execution governs delivery process.
- Department mini-sites are the core architecture pattern.

### Working assumptions (can be validated/refined)
- Source brief reflects latest stakeholder intent.
- Old-site service/governance data requires point-in-time verification before publish.
- Content owners can be assigned per department/service area for governance.

## 25. Open questions
- Which exact partner/affiliation logos and claims are legally cleared for homepage/footer use?
- What is the final validated fee schedule and update authority for Clinic and DAU pages?
- Which leadership/board profiles are mandatory at MVP launch vs post-launch?
- What is the approved taxonomy for research departments and non-research support units?
- What minimal metadata standard is required per content type at publish time?
- What review SLA (3/6/12 months) is approved per page category?
- What search UX baseline (filters, ranking, synonym handling) is required for MVP?

## 26. Recommended next step for PRD
Produce a PRD that converts this analysis into:
- prioritized MVP scope (Must/Should/Could),
- content-type and page-template requirements,
- acceptance criteria per high-risk journey (Clinic, DAU, Department, Research, News/Events/Announcements, Search, Footer),
- governance and verification workflow requirements,
- non-functional requirements aligned to shared-hosting Astro constraints.

The PRD should explicitly preserve locked decisions and treat open questions as dependency gates, not blockers to drafting.
