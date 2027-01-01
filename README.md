# create-reactor

<div align="center">

**Choose your stack. Start with the app.**

<img src="docs/brand/scaffold-flow.webp" width="880" alt="A 3D terminal with preset choices feeds a colorful configuration ribbon into an open folder of source files, which becomes a React browser window. Conceptual illustration, not a live build result.">

Choose a preset or flags → scaffold project files → install and check the build when enabled.

[Quick start](#quick-start) · [Presets](#presets-one-answer-instead-of-twelve) · [Stack options](#everything-it-can-set-up) · [CLI flags](#all-flags) · [License](./LICENSE)

</div>

[![npm version](https://img.shields.io/npm/v/create-reactor.svg)](https://www.npmjs.com/package/create-reactor)
[![npm downloads](https://img.shields.io/npm/dm/create-reactor.svg)](https://www.npmjs.com/package/create-reactor)
[![license](https://img.shields.io/npm/l/create-reactor.svg)](./LICENSE)
[![node](https://img.shields.io/node/v/create-reactor.svg)](https://nodejs.org)

Your personal React project generator. Answer a few questions, choose a preset, or compose your stack with flags; create-reactor writes a modern project with matching source files, configuration and setup instructions. No more repeating boilerplate.

## Quick start

```sh
npm create reactor@latest my-app
# or: bun create reactor my-app  ·  pnpm create reactor my-app  ·  yarn create reactor my-app
```

## Presets (one answer instead of twelve)

| Preset | What you get |
| ------ | ------------ |
| **Minimal** | Vite + TS + Tailwind v4 + shadcn/ui + TanStack Router |
| **SaaS** | Convex + Clerk + Stripe + Resend + PostHog + Sentry + Fallow + charts + tests + E2E + CI + deploy configs |
| **Full-stack API** | Hono + tRPC + Drizzle + Neon + Clerk + Biome + Fallow + tests + CI |
| **AI app** | Convex + Clerk + AI SDK (Claude) streaming chat |
| **Everything** | Every feature and every extra — the kitchen sink |
| **Custom** | Choose every option yourself |

## Everything it can set up

| Layer | Options |
| ----- | ------- |
| Build | **Vite** (Rolldown/OXC-powered) + **React 19** + **TypeScript** (always) |
| Styling | **Tailwind CSS v4** + **shadcn/ui** (always, pick which components) |
| Routing | **TanStack Router** (file-based) · React Router · none |
| Backend | **Convex** · Supabase · **Hono + tRPC** (typed API server) · none |
| ORM | **Drizzle** · Prisma · none |
| Database | **Neon** (serverless Postgres) · Local Postgres (Docker) · **Turso** (SQLite) · Supabase · any Postgres |
| Auth | **Clerk** · **Better Auth** · Convex Auth · Supabase Auth · none |
| State | **Zustand** · Jotai · Redux Toolkit · none |
| Linting | **ESLint + Prettier** · **Biome** (Rust, one tool) |
| AI | **AI SDK** with Anthropic / OpenAI / Google |
| Data & UI libs | TanStack Query · TanStack Table · React Hook Form + Zod · Recharts · Motion · GSAP · Tiptap · Leaflet · date-fns · nuqs · Upstash Redis |
| SaaS features | Stripe · Resend + React Email · PostHog · react-i18next · PWA · deploy configs (Docker/Vercel/Netlify) |
| Quality | Vitest + Testing Library · **Playwright E2E** · MSW · Storybook · Husky + lint-staged · GitHub Actions CI · Sentry · **Fallow** (dead code/duplication/complexity audit) · Knip |
| Security | **Supply-chain protection**: 7-day package cooldown (bun/pnpm/npm) — on by default |
| AI-native | Every project ships **AGENTS.md + CLAUDE.md** so AI coding assistants understand it instantly |

## Usage

### Interactive (recommended)

```sh
npm create reactor@latest
```

### One-liners

```sh
# Pick a preset
npm create reactor@latest my-app -- --preset saas
npm create reactor@latest my-app -- --preset everything --yes

# Preset + overrides
npm create reactor@latest my-app -- --preset saas --ai anthropic --linter biome

# Fully custom via flags
npm create reactor@latest my-app -- --backend hono --orm drizzle --db neon \
  --auth clerk --state jotai --linter biome --extras charts,e2e,deploy --yes
```

> With `npm create`, flags go after a `--` separator. With `bun create reactor my-app --preset saas` you can drop the separator.

### All flags

```
--preset <minimal|saas|fullstack|ai|everything|custom>
--pm <bun|pnpm|npm>                            package manager
--backend <convex|supabase|hono|none>          backend / API server
--orm <drizzle|prisma|none>                    ORM (not for Convex)
--db <neon|docker|turso|supabase|other>        database provider (with an ORM)
--auth <clerk|better-auth|convex-auth|supabase-auth|none>
--router <tanstack|react-router|none>          routing
--state <zustand|jotai|redux|none>             state management
--linter <eslint|biome>                        linter/formatter
--ai <anthropic|openai|google|none>            AI SDK provider
--components <label,dialog,table,...>          extra shadcn/ui components
--extras <a,b,c | all>                         query, table, forms, charts, motion, gsap, editor,
                                               maps, dates, nuqs, redis, stripe, resend, posthog,
                                               i18n, pwa, deploy, testing, e2e, msw, storybook,
                                               prettier, husky, ci, sentry, knip
--no-secure / --no-git / --no-install / --no-verify
-y, --yes                                      accept defaults, no prompts
```

### Install globally (optional)

```sh
npm install -g create-reactor
# then from anywhere:
create-reactor my-app --preset saas
```

## Notes

- **Verification built in**: after installing dependencies, create-reactor runs a real `build` and the selected sample tests. Check the reported results; `--no-install` or `--no-verify` skips that verification.
- **Supply-chain protection** is on by default — generated projects refuse to install packages younger than 7 days (the window in which malicious versions are caught). Disable with `--no-secure`.
- **Convex / Clerk / Stripe / etc. logins** can't be automated — the generated README and terminal output give you the exact steps and every `.env` placeholder is pre-created.
- The generator always installs `@latest` of everything, so it never goes stale.

## Maintaining the generator

```
create-app.mjs              # CLI: prompts + orchestration
lib/presets.mjs             # preset definitions
lib/pm.mjs                  # package manager detection + command mapping
lib/build.mjs               # config -> files + deps plan
lib/templates/
  base.mjs                  # vite/ts/tailwind/shadcn/env/config files
  app.mjs                   # React source files (main.tsx, routes, components)
  backend.mjs               # convex/supabase/drizzle/prisma/ai/better-auth files
  server.mjs                # hono + tRPC server files
  state.mjs                 # zustand/jotai/redux stores + demos
  features.mjs              # stripe/resend/posthog/i18n/pwa/deploy/charts/gsap/tiptap/leaflet
  quality.mjs               # playwright/msw templates
  biome.mjs                 # biome config + linter abstraction
  ai-docs.mjs               # AGENTS.md + CLAUDE.md generation
  security.mjs              # supply-chain protection configs
  extras.mjs                # table/motion/vitest/husky/ci/sentry templates
  readme.mjs                # generated README + next-steps checklist
```

## Product information, privacy and responsible use

### About and privacy

create-reactor is a local command-line project generator, not a hosted service or an account provider. It prompts for a project name, configuration and package-manager choices and writes files to the chosen local project directory. The generator does not need an account. Depending on the flags, it can start subprocesses to install dependencies, fetch shadcn/ui components, initialize tools, verify a build, and initialize and commit local Git files. Those subprocesses inherit the local environment (including any configured credentials) and can make network requests or run package code. Registries, proxies, package managers and third-party tools may process connection or usage information according to their own policies. Do not supply secrets unnecessarily; review the generated files, package scripts and third-party dependencies before using them. For a scaffold without dependency installation or Git initialization, use `--no-install --no-git --no-verify` after obtaining the generator; this does not promise that downloading the generator is offline.

### Cookies and generated applications

The CLI is not a browser service and does not set browser cookies. Generated applications may use cookies, local storage, authentication, payments, analytics, error reporting, mapping, AI calls or other services depending on the selected stack. The generator itself does not create provider accounts or establish production data processing terms. Before deploying a generated app, its operator must identify actual providers, categories of data, purposes, retention/deletion controls and support/privacy contacts; configure authentication, telemetry and consent appropriately; and publish its own accessible notice and terms. Do not treat starter templates as a compliance certificate.

### License and use

The generator is distributed under the existing [MIT license](./LICENSE). Keep its required notices and review dependencies, copied assets, generated code, service terms and their separate licensing obligations. No new license or restriction is imposed by this information. Obtain permission for any third-party assets or data. Verify a generated project before production use; the MIT warranty and liability terms remain unchanged. The generator's security cooldown reduces some dependency risk but does not prove dependencies are safe.

### Security, accessibility and support

Do not post credentials, confidential source, private build output or exploitable details in public issues. Use a private reporting channel with the maintainer for suspected vulnerabilities; if private vulnerability reporting is unavailable, ask for an appropriate channel without disclosing the vulnerability. For ordinary bugs, use [GitHub Issues](https://github.com/AnshRoshan/create-reactor/issues) with a minimal sanitized reproduction, Node/package-manager versions, selected flags and relevant redacted errors. The terminal prompts include text labels; assistive-technology behavior has not been independently certified. Noninteractive flags can reduce prompt interaction. Generated frontends still require independent keyboard, screen reader, contrast and reduced-motion acceptance. Support is best effort, not a guaranteed service agreement.
