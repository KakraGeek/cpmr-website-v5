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
