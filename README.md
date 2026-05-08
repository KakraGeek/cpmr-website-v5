# CPMR website v5

Static-first Astro site for the CPMR v5 rebuild. Builds to a `dist/` folder suitable for shared hosting (no SSR adapter in this baseline).

## Requirements

- Node.js 22.12+ (see `package.json` `engines`)

## Commands

From the repository root:

| Command | Purpose |
| --- | --- |
| `npm install` | Install dependencies |
| `npm run dev` | Local development server (default Astro port) |
| `npm run build` | Production build into `./dist/` (static HTML, CSS, JS only) |
| `npm run preview` | Serve `./dist/` locally to verify the build |

## Static output

`astro.config.mjs` sets `output: 'static'`. After `npm run build`, deploy the contents of `dist/`; there is no server-side rendering adapter in this project.

## TypeScript

`tsconfig.json` extends `astro/tsconfigs/strict` with `compilerOptions.strict` enabled.

## Design tooling (optional)

This repo includes scripts to lint and export tokens from `docs/02_design/DESIGN.md`. See `package.json` for `design:*` and `validate` scripts.
