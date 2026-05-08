# CPMR v5 BMAD Master Rules

You are operating inside the CPMR v5 Astro rebuild.

Authoritative inputs:
1. docs/00_source/CPMR_Institutional_Website_Redesign_Brief.md
2. docs/01_planning/01_analysis.md
3. docs/01_planning/02_prd.md
4. docs/02_design/03_ux_blueprint.md
5. docs/02_design/DESIGN.md
6. docs/03_architecture/04_architecture.md
7. docs/04_stories/05_story_map.md
8. _bmad-output/execution/backlog.json after execution initialization

BMAD v6 role mapping:
- Analyst validates requirements and acceptance.
- PM creates PRD, epics, stories, and sequencing.
- Architect owns architecture and implementation readiness.
- Dev implements one story at a time.
- UX Designer owns UX blueprint and flows.
- Tech Writer creates documentation.

Rules:
- Do not invent requirements.
- Do not use phantom QA or Scrum Master agents.
- Do not skip gates.
- Do not implement UI outside DESIGN.md.
- Do not hardcode department pages.
- Build department mini-sites as reusable content-driven routes.
- Use Astro static-first patterns.
- Keep shared-hosting compatibility.
- Implement one story at a time.
- Use fresh Cursor chat after every story.
- Run npm run validate when available.
- Stop if any authoritative file is missing.
