# DIY9LIVES — agent rules, workflow and route map

Read this before changing anything. It is the only workflow document.
Phase status, outstanding defects and the next task live in `ROADMAP.md`.
P2.11 created both files because this folder had no project instructions before.

## What the site is

Hand-written static HTML served as-is: no build step, no framework, no
`package.json`, no `node_modules`, no validator, no linter, no test runner.
Everything is edited in place and checked with the scripts in `scripts/`.

- 70 free tool pages: 55 featured/indexable calculators + 15 `noindex` tools
  reachable only by direct URL and never linked from the homepage.
- 55 featured tools + 2 support links on `index.html`.
- 22 guides in `guides/`, 12 indexable site/legal pages (plus the `noindex`
  404 page), and one product landing page: `partscout.html` (PartScout).
  PartScout is `noindex, follow` while in development and is not in the sitemap.
- `sitemap.xml`: 89 URLs. `img/screens/`: 35 WebP screenshots.
- Affiliate markup (P3.43 census): 6 `.aff` disclosure boxes — car payment,
  cold email, home affordability, loan, mortgage and tire size — each with an
  `.aff-note`, plus `index.html`’s `.aff-disc`; 9 `rel="sponsored"` anchors
  in 7 files, all within 84–416 characters of a disclosure; 6 `.resource`
  boxes (compound interest, drywall, gas, home-renovation ROI, paint, resume
  bullets). `disclaimer.html`, `privacy.html` and `terms.html` mention
  `rel="sponsored"` only in prose, and `partscout.html` has disclosure prose
  but no sponsored anchor. Before P3.15, 13 `.aff` anchors also included 6
  ordinary resource links; those six now use `.resource` / `.resource-t` /
  `.resource-btn`. `.aff` styling is not proof of monetization.
- Indexation policy: `noindex` pages stay out of the sitemap. Noindex tool
  pages are never linked from the homepage; `partscout.html` is the intentional
  product-page exception and keeps its homepage development link.

## Publishing hold — until the owner lifts it in writing

The site is under AdSense review. Do not:

- commit, push, deploy, publish, request indexing, or submit URLs anywhere
  (GitHub, Vercel, AdSense, Search Console, IndexNow included);
- change `sitemap.xml`, `robots.txt`, canonicals, `noindex` tags, ad code,
  analytics, ads.txt, affiliate destinations or ad placement;
- expose, promote, redesign or link any of the 15 `noindex` tools;
- read, print, rename, modify or delete the IndexNow key file at the repo root;
- refresh the Git index, or "fix" `money-tools.html`: it shows ` M` from a
  real, pre-existing working-tree difference from HEAD (P3.43: 7 added and 3
  removed lines; working blob `898b1b30…`, HEAD `0ded318b…`), not a stat-cache
  artifact and not an empty diff. No owner approval for that difference is
  recorded here. Preserve it, do not refresh the index, and do not inspect or
  modify the file.

Local edits, local servers, local tests and backups are allowed. Any
substantial change still needs Stage C (scope) and explicit owner approval.

## Non-negotiables

- Keep formulas, calculator behavior, categories, card order, navigation,
  CSS look, affiliate copy and indexation policy unless the phase explicitly
  covers them. Do not change indexation or ads as an incidental side effect.
- Preserve P2.7 search label/live regions/contrast and P2.9 landmarks,
  keyboard scroll behavior and disclosure wording.
- No new dependencies or frameworks. No filler copy. No speculative redesign.
- Never claim a check passed unless it ran and its output was read.

## Commands and environment (verified in P2.11)

- Python 3.14.7 and Pillow 13.0.0 are available.
- Playwright is **not** installed; do not install it without owner approval.
  `scripts/verify_site.py` and `scripts/capture_screens.py` both need it.
- `python scripts/check_counts.py` runs (pure Python) and exits 0 when its
  model matches the site; it is green as of P2.12 (see `ROADMAP.md`).
- Local server for checks:

      python -m http.server 8765 --bind 127.0.0.1
      BASE_URL=http://127.0.0.1:8765 python scripts/verify_site.py

  Reuse 8765 if a server is already running; do not stop servers you did not
  start. `verify_site.py` fails with `ModuleNotFoundError: playwright` here.
- Do not run `scripts/capture_screens.py`: it needs Playwright and overwrites
  tracked `img/screens/*.webp` (35 files; the verifier now expects 35).
- Earlier browser phases (P2.8–P2.10) used temporary `puppeteer-core` from
  `%TEMP%/p24/node_modules` with the installed Chrome, outside the repo. This
  is optional and must stay outside the repo; never add it to the project.

## Known drift (recorded, do not fix silently)

- **Resolved in P2.12 (tooling only, no page edited):** `check_counts.py` now
  models 70 tool pages = 55 featured + 15 `noindex`, and treats
  `partscout.html` as a product page held out of the sitemap pending owner
  approval. `verify_site.py` now expects 35 screenshots, both real lastmod
  dates (`2026-11-09` ×19, `2026-11-26` ×70), excludes site/`404`/product
  pages from its tool list, and normalizes Windows path separators.
- **Resolved in P2.13 (metadata only):** the shared `og-image.png` prints
  "55 tools · No login · No paywall", so the 72 pages that said "70 free
  tools" now say "55 featured free tools". The 70-tool figure stays the
  internal total (55 featured + 15 `noindex`) and is never advertised as the
  social card count; `check_counts.py` checks both claim kinds.
- **Resolved in P2.15 (metadata only):** all 105 non-404 pages share
  `og-image.png` with an accurate alt and the real 1200x630 size, and all 99
  `twitter:image` pages pair it with `twitter:image:alt`. `partscout.html`'s
  alt now describes the actual image.
- **Intentional exceptions:** `404.html` has no social preview (noindex error
  page, never shared); `contact.html` and `drywall-calculator.html` keep the
  shorter accurate "free tools" alt; the six hub/legal pages have OG tags but
  no `twitter:*` tags, so X uses the OG fallback. All recorded in
  `ROADMAP.md` for P2.16.
- `check_counts.py` now also guards the social-preview metadata matrix
  (image without alt/size, `twitter:image` without alt, a 404 with a
  preview).
- **Resolved in P3.30 (indexation only):** `partscout.html` now carries
  `noindex, follow`; its canonical and all page content are unchanged. It stays
  out of `sitemap.xml` and keeps its homepage development link. `check_counts.py`
  and `verify_site.py` no longer treat it as a pending indexable page.
- **Recorded in P3.31 (documentation only, no page edited):** the owner
  confirmed AdSense's European regulations message is **Published** for
  `diy9lives.com` — English plus 31 more languages, dated July 6, 2026 —
  which resolves the P3.29 account-side CMP configuration uncertainty.
  Live EEA/UK/Switzerland rendering, language negotiation and
  consent-mode signaling are still unverified; `privacy.html`'s
  "Google-certified consent message" sentence is unchanged.
- `verify_site.py` cannot run here: Playwright is not installed, and this
  phase did not install it. It compiles and its model matches the site.
- P2.8 minor: a single-letter search announces the full 55; real screen-reader
  behavior is still unverified (no screen reader in this environment).

## Phase workflow (A–G)

**A. Audit.** Inspect the relevant files and current behavior. Separate
verified defects from suggestions. Check earlier phase records before redoing
work. Never change files during the audit.

**B. Prioritize.** Rank by severity, accuracy/trust, accessibility, mobile,
search/discoverability, maintenance risk, effort. Recommend the highest-value
next task, not the easiest or most visible one.

**C. Scope.** State exact files to change, expected behavior, exclusions,
acceptance criteria and regression risks. Back up each file before editing.

**D. Implement.** Smallest complete change. Preserve conventions and working
behavior. No dependency or architecture changes. Do not chain unrelated work.

**E. Verify.** Run the relevant existing checks; record the exact command and
result. Do not count a check that could not run as a pass. Do not weaken a
test or assertion to make it pass.

**F. Self-review.** Read the actual diff against the acceptance criteria.
Look for missing requirements, unintended changes, broken links, accessibility
or mobile regressions, indexation changes, and inaccurate claims. Fix in-scope
defects before reporting.

**G. Report.** End every phase with: preflight (branch/HEAD/staged/modified/
untracked + hashes), files changed and backup paths, what changed, commands
and actual test results, limitations and unverified items, self-review result,
final `git status` (no staged changes), confirmation no publishing occurred,
and the recommended next phase.

## Backups

Before editing any tracked file, copy it to
`%TEMP%/p<phase>/pre-edit-<UTC timestamp>/` and record `git hash-object`.
Keep a post-verification copy where useful. Never overwrite an existing
backup. New files have no prior version to back up; record that explicitly.

Untracked evidence lives in `qa-p18/`, `qa-p19/`, `qa-p26/` and in `%TEMP%`
(`p25`, `p27`, `p29`, `p210`). Do not add it to the sitemap or deploy it.
