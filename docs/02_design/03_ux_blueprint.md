# CPMR v5 UX Blueprint

## Purpose and Scope
This UX blueprint translates the CPMR redesign brief, analysis artifact, and PRD into implementation-ready interaction and information design guidance for the CPMR v5 institutional website.

The design intent is institutional, research-grade, credible, calm, accessible, and Ghana-rooted without decorative clutter or generic SaaS styling.

## 1. UX Principles for CPMR
- **Institution before decoration:** Every page must first communicate mandate, credibility, and service usefulness.
- **Evidence-forward communication:** Services and claims should be supported by clear process, requirements, and context.
- **High-intent speed:** Clinic, DAU, contact, and core research paths must be reachable in 1 to 2 interactions.
- **Calm confidence:** Visual rhythm should be restrained, readable, and consistent; avoid noisy motion and visual gimmicks.
- **Inclusive by default:** Keyboard access, contrast, content clarity, and mobile readability are non-negotiable.
- **Structure drives trust:** Repeatable page templates and predictable navigation improve comprehension and reduce cognitive load.

## 2. Audience Needs and Priority Tasks
### Primary audiences
- Patients and general public
- Herbal product manufacturers
- Researchers and academics
- Policymakers and government stakeholders
- Partners, donors, and NGOs
- Media and communications audience
- Students and interns

### Priority tasks (ordered)
1. Find clinic and DAU service information quickly
2. Verify institutional credibility (mandate, leadership, governance, partners)
3. Discover research work (departments, projects, publications, experts)
4. Access updates and resources (news, events, announcements, downloads)

## 3. Information Architecture
### Top-level sitemap
- Home
- About CPMR
- Research
- Services
- Products
- News & Events
- Resources
- Contact

### Core IA relationships
- Departments connect to staff, publications, projects, and department news
- Services connect to forms/documents and FAQ content
- Research projects connect to departments and publications
- News/events/announcements remain separate models with cross-linking where relevant

## 4. Utility Navigation Model
### Utility bar goals
Expose frequent institutional links without overloading the main mega menu.

### Utility items
- Quick links: Clinic, DAU, Contact
- Search trigger
- Downloads/Document Centre
- Careers/Opportunities
- Accessibility shortcut (skip to main content always present in DOM)

### Utility behavior
- Desktop: horizontal compact bar above primary navigation
- Mobile: utility items collapse into a top strip with icons + short labels

## 5. Main Mega Navigation Model
### Structure
- `About CPMR`: Overview, History, Mandate, Vision and Mission, Leadership, Board/Management, Organisational Structure, Partners
- `Research`: Overview, Departments, Projects, Publications, Collaboration
- `Services`: Services Overview, Clinic, DAU, Animal Experimentation, Nursery/Seedlings, Library, Service FAQ
- `Products`: Categories (Capsules, Decoctions, Ointments, Powders, Roots, Teas), Product Enquiries
- `News & Events`: News, Announcements, Events, Media Gallery, Press Resources
- `Resources`: Downloads, Reports, Forms, Policies, FAQs
- `Contact`: Contact page and departmental contact access

### Interaction rules
- Open on click and keyboard focus
- Close on escape, outside click, or tab-out boundary
- Keep depth to 2 levels in mega menu to reduce overwhelm

## 6. Mobile Navigation Model
### Pattern
- Full-screen slide-over menu with grouped accordion sections
- Primary actions pinned at top: Search, Clinic, DAU, Contact

### Rules
- Tap target minimum 44 px
- Body scroll lock when drawer is open
- Preserve orientation with breadcrumb visibility on internal pages
- Keep only one accordion group open at a time for clarity

## 7. Homepage Section Blueprint
1. Hero (institutional message + 2 CTAs only: Research, Services/Contact)
2. Quick Access block (Clinic, DAU, Departments, Publications, Products, Contact)
3. Announcement band (time-bound notices)
4. Mandate snapshot (who CPMR is and why it matters)
5. Research highlights (projects/departments/publications)
6. Service pathways (major units and direct links)
7. News and events preview (separated lanes)
8. Product categories preview (non-ecommerce framing)
9. Partners and affiliations trust block
10. Deep institutional footer

## 8. About Section Blueprint
### Purpose
Provide institutional legitimacy and governance clarity.

### Required pages
- About overview
- History and mandate
- Vision and mission
- Leadership profiles
- Board and management structure
- Organisational structure
- Partners and affiliations

### UX notes
- Use timeline pattern only if content supports meaningful chronology
- Keep governance content factual, scannable, and linkable

## 9. Research Section Blueprint
### Entry page
- Research mission summary
- Department index
- Featured project cards
- Latest publications strip
- Collaboration CTA

### Sub-areas
- Departments index and detail
- Project index and detail
- Publications library
- Collaboration information

## 10. Department Mini-Site UX Model
Each department behaves like a mini-site with consistent sub-navigation:
- Overview
- Staff
- Publications
- News
- Contact panel

### Mini-site objectives
- Preserve departmental identity inside global CPMR brand
- Enable independent growth without IA redesign
- Strengthen discovery across related research entities

## 11. Department Landing Layout
### Layout sections
1. Department hero (name, mandate, key focus area)
2. Overview and functions
3. Facilities/capabilities snapshot
4. Linked projects
5. Linked publications
6. Department contact block

### Interaction
- Sticky in-page anchor navigation on desktop for long pages

## 12. Department Staff Layout
### Content structure
- Staff grid/list with role and specialization
- Optional filter: role type (leadership/research/support)
- Staff profile cards link to detail pages where available

### Staff detail essentials
- Name, role, qualifications, interests, selected outputs, contact visibility

## 13. Department Publications Layout
### Pattern
- Filterable publication list scoped to department
- Sort options: newest first (default), oldest

### Item data
- Title, authors, year, source/journal, DOI/file link

## 14. Department News Layout
### Pattern
- Department-scoped news list with date and category
- Distinguish news from announcements and events

### Behavior
- If no department news exists, show meaningful empty-state guidance with links to global news/events

## 15. Services UX Model
### Services hub page
- Service category cards with concise value proposition
- Prioritize Clinic and DAU in first row
- Include entry point to service FAQs and related forms

### Service page standard blocks
- Overview
- Who it serves
- Requirements
- Process steps
- Fees
- FAQs
- Contact and escalation path

## 16. Clinic Page UX Model
### Priority content
- Operating hours
- Consultation and test fee tables
- Insurance/eligibility notes
- Visit instructions and required documents
- Contact and location guidance

### UX details
- Use accessible table pattern with mobile stack fallback
- Surface urgent service notices at top when active

## 17. Drug Analysis Unit UX Model
### Priority content
- Analysis scope and service categories
- Sample submission requirements
- Step-by-step process
- Fees and turnaround expectations
- Report collection guidance
- FAQ and regulatory context notes

### UX details
- Provide "before you submit" checklist component
- Include clear contact route for manufacturers

## 18. Products UX Model
### IA pattern
- Category-first model, not shopping cart flow
- Categories: Capsules, Decoctions, Ointments, Powders, Roots, Teas

### Page behavior
- Each category page shows products with safety/disclaimer note
- Clear product enquiry CTA; no ecommerce checkout language

## 19. News/Events Discovery Model
### Separation model
- News: editorial/institutional updates
- Announcements: urgent or time-bound notices
- Events: scheduled activities with date/venue lifecycle

### Discovery entry points
- Homepage preview
- Dedicated News & Events hub
- Search indexing by content type

## 20. Media Gallery Model
### Structure
- Gallery index by category (events, facilities, outreach, laboratory)
- Optional video entries if metadata available

### UX requirements
- Captions required for context
- Keyboard-navigable media viewer
- Avoid auto-playing media with sound

## 21. Static Search Flow and No-Results State
### Search flow
1. User opens search from header/utility
2. User types query
3. Result list grouped by content type
4. Optional content-type filter chips
5. User opens detail result

### No-results behavior
- Show clear message in plain language
- Suggest related links: Clinic, DAU, Departments, Publications, Contact
- Provide spelling suggestion hint and reset filters control

## 22. Downloads/Document Centre Flow
### Entry structure
- Resource hub with category cards (Forms, Reports, Policies, Brochures, Annual Reports)

### Document interaction
- List view with title, file type, date, owning unit
- Download action and file-size hint where available
- Filter by category and owning unit in static index

## 23. Footer Information Architecture
### Footer columns
- About CPMR
- Research
- Services
- Products
- News and Resources
- Contact

### Footer rules
- Include verified contact details (phone, email, mailing/box details when provided)
- Include partner/affiliation trust references when approved
- Include legal/privacy links where applicable

## 24. Accessibility Behavior
- Follow WCAG 2.2 AA-aligned behavior
- Keyboard-first operability for navigation, search, accordions, and media controls
- Visible focus states across all interactive elements
- Logical heading hierarchy and semantic landmarks
- Alt text for meaningful images; decorative images marked appropriately
- Accessible form labels, descriptions, and errors
- Respect reduced-motion user preference

## 25. Responsive Behavior by Breakpoint
### Mobile (<= 767 px)
- Single-column content flow
- Collapsed navigation drawer
- Responsive tables become stacked or horizontally scrollable containers

### Tablet (768 px to 1023 px)
- Two-column layouts where readability remains strong
- Controlled card density and spacing

### Desktop (>= 1024 px)
- Mega navigation enabled
- Multi-column grids for departments, services, and resources
- Sticky section anchors for long institutional pages

## 26. Empty States
- **Department staff empty:** "Staff details are being updated" + contact department office link
- **Publications empty:** Prompt to browse global publications
- **News/events empty:** Show next best actions and subscription/contact alternative
- **Downloads empty category:** Suggest adjacent categories and global search
- Empty states must never appear on core launch-critical pages (Clinic, DAU, Contact)

## 27. Error States
- **404 page:** Calm institutional message, quick links to Home, Contact, Search, Services
- **Search failure:** Preserve query text, show retry and popular links
- **Form validation errors:** Inline field-level guidance and summary at top
- **Download unavailable:** Explain why and provide alternate contact path

## 28. Component Inventory
- Global header (utility + primary nav)
- Mega menu and mobile drawer menu
- Breadcrumbs
- Announcement band
- Hero block (institutional variant)
- Quick-access card row
- Section heading + intro block
- Card grids (department, service, news, event, product)
- Profile card and profile detail blocks
- Publication list item
- Fee table (accessible)
- FAQ accordion
- Contact panel
- Download list/table
- Search modal/page
- Empty/error state panels
- Trust logos strip
- Deep footer

## 29. Page Template List
- Home
- About overview
- Standard institutional content page
- Department landing
- Department staff index
- Department publications index
- Department news index
- Service landing
- Service detail
- Clinic detail
- DAU detail
- Research hub
- Research project detail
- Publications library
- Staff profile detail
- Product category page
- News listing and article detail
- Announcements listing/detail
- Events listing/detail
- Media gallery
- Downloads/document centre
- Search results page
- Contact page
- 404 page

## 30. Handoff Requirements for DESIGN.md and Story-Level Validation
### DESIGN.md alignment requirements
- Preserve institutional tone: calm, evidence-based, credible, non-generic
- Enforce typography, spacing, and contrast standards for readability
- Define visual usage constraints to prevent decorative clutter
- Encode reusable component variants (hero, cards, tables, alerts, navigation)

### Story-level validation requirements
Each implementation story must include:
- Mapped UX blueprint section reference(s)
- Acceptance criteria for behavior, accessibility, and responsive states
- Empty/error-state behavior checks where applicable
- Content completeness checks for required fields
- QA evidence: keyboard pass, mobile pass, and no broken critical pathways

### Launch quality gates (UX)
- Clinic and DAU journeys complete within 1 to 2 interactions from homepage
- Department mini-site routes operational and cross-linked
- Search, downloads, and footer discovery pathways working on mobile and desktop
- No placeholder/coming-soon content on institutional-critical pages
