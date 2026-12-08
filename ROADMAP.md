# ROADMAP — phase log and next task

Single roadmap for DIY9LIVES. Do not create a competing roadmap.
Statuses: **Verified** (ran and inspected), **Implemented-unverified**
(present, not re-checked here), **Audited** (inspected, nothing changed),
**Proposed**, **Blocked** (needs owner approval).
Last updated: P3.69, 2026-12-07. HEAD at preflight: `41800d9` (`main`).

## Verified

- **P3.31** — AdSense European regulations consent message recorded.
  Documentation only; no website page, CSS, script, `privacy.html`,
  `robots.txt`, `sitemap.xml`, ad code or analytics changed.
  - Owner-confirmed AdSense record: European regulations message, site
    `diy9lives.com`, languages English (en) plus 31 more, dated
    July 6, 2026, status **Published**. This resolves the P3.29
    account-side CMP configuration uncertainty. The P3.29 audit was
    never entered in this file, so nothing here rewrites or removes it.
  - Still unverified: no EEA/UK/Switzerland visitor session was run, so
    the rendered message, language negotiation and consent-mode signaling
    at runtime are not proven. `privacy.html`'s "Google-certified
    consent message" wording is unchanged.
  - `AGENTS.md` records the published configuration and this limit.
  - Verified: against the P3.31 backups the changes are additions only,
    apart from the substituted `Last updated` line. Both files are
    untracked, so `git diff --check` does not cover them, and repo-wide
    it still exits 2 on the pre-existing CRLF trailing-whitespace
    warnings in the 112 modified tracked pages, none of them touched
    here. `AGENTS.md` gained 7 lines. No staged changes; 118 porcelain
    entries; `privacy.html` mtime unchanged.
- **P3.42** — Guides index and guide navigation reviewed. All 22 cards
  were restructured so their tools stay inside the card, the solar card’s
  unused "Home Renovation ROI" link became the AC Size Calculator, and the
  unit-price and out-the-door guide links were corrected. No browser visual
  run; counts stayed green (70 tools, 89 URLs, 57 cards, 22 guides),
  `check_counts.py` exited 0, the math checker passed 398/398, and the cards
  showed 22/22 with 47 tool links and no 320/860 overflow.
- **P3.43** — Read-only release-readiness checkpoint. It confirmed counts
  and math green but found `money-tools.html` contradictions to AGENTS.md,
  ROADMAP and the screenshots stale, `<main>` on 22/106 pages, the skip link
  only on PartScout, the ad loader on 98/106 pages with no ad slots, and all
  9 sponsored anchors in 7 files disclosed. No file changed and no publish or
  index action was taken.
- **P3.44** — Project history and documentation reconciliation proposal.
  Created and verified the permanent 68-entry `PROJECT_LOG.md`, with
  recovered historical phases marked as partial or report-unavailable, and
  prepared the `AGENTS.md` and `ROADMAP.md` corrections and seven owner
  decisions without applying them. `check_counts.py` exited 0 and
  `check_calculator_math.py` passed 398/398; no site page, CSS, script,
  SEO directive, ad configuration or affiliate link changed.
- **P3.45** — Approved documentation corrections. Corrected the
  money-tools claim and affiliate census in `AGENTS.md`; advanced the
  ROADMAP header to P3.43, added P3.42/P3.43 records, and documented
  P3.32–P3.41 as report-unavailable gaps while replacing the stale
  `PENDING_INDEXATION` reference with `DEVELOPMENT_NOINDEX`. Appended the
  P3.45 log entry, reaching 69 unique entries, and verified hashes, LF
  line endings, `check_counts.py` and the 398 calculator checks; no
  application, SEO, ad or affiliate behavior changed and the site stayed
  unpublished.
- **P3.46** — Brought the ROADMAP header current through P3.45. Added the
  completed P3.44 and P3.45 summaries, preserved the P3.32–P3.41
  report-unavailable gaps, and verified both entries, the header, line
  endings and unchanged Git state. No other file was modified.
- **P3.47** — Documentation reconciliation. Recorded the previously
  unlogged P3.46 in both ROADMAP and PROJECT_LOG, corrected the stale
  PartScout statement that still called its approved noindex policy an
  owner decision, and preserved the P3.32–P3.41 gaps and the P3.44
  proposal versus P3.45 applied distinction. No application, SEO, ad,
  affiliate or restricted file changed.
- **P3.48** — Accessibility source pass. Completed skip-link and `#main` coverage on the 21 pages with an existing `<main>`, added `Primary` labels to the first nav on 103 pages and `focus-visible` rules to 86 pages, left 84 pages without a main landmark and the restricted file untouched, and ran no browser or screen-reader test.
- **P3.49** — Read-only AdSense review. Found the loader on 98 of the 105 inspected pages, seven non-loader pages, no `<ins>` ad slots and no `adsbygoogle.push` calls, with a 60-byte `ads.txt` and the loader-only decision left to the owner; live CMP consent rendering was not verified and the restricted file was not inspected.
- **P3.50** — Screenshot inventory and refresh plan. Mapped 35 full-page 1000-px-wide WebP screenshots to their calculator pages, confirmed every file was older than its page after P3.48 while still representing the visual identity, and left all captures unchanged with the 31 November 26 files ahead of the four December 3 files in the refresh queue.
- **P3.51** — Consolidated release-readiness assessment. Confirmed the counts check and all 398 calculator checks pass and the accessibility source has 105 nav labels and focus-visible rules plus 21 main IDs and skip links, but recorded the 84 missing main landmarks, the loader-only and screenshot decisions, and the untested browser, keyboard, screen-reader, live consent and hosting checks as still blocking full release readiness.
- **P3.52** — Accessibility and release decision planning. Classified all 84 pages without a main landmark as 82 closed body-level `.page` wrappers (60 root pages and 22 guide articles) plus the `invoice.html`/`proposal.html` `.wrap` generators, found only `footer>div` and print-scoped `body>*` direct-child rules, identified 23 `:focus-visible` variants with three higher-specificity `outline:none` suppressions, and retained the loader-only AdSense, screenshot-refresh, and browser-testing decisions for the owner without changing source.
- **P3.53** — Hosting and image strategy audit. Established that the public site is Vercel-hosted while the GitHub repository is public with no Pages site, traced the deployed homepage to an older 2026-12-04 build that lacks P3.48 markup, found public scripts but 404 internal documentation and QA paths, and inventoried 42 image files plus 15 shared inline SVG figures before recommending a dark/yellow editorial image workflow; no source, image, hosting, DNS, or GitHub setting changed.
- **P3.54** — Public-repository exposure and private-source migration plan. Confirmed through public metadata that the repository belongs to a personal GitHub user rather than an organization, so Vercel's documented Hobby restriction on private repositories in GitHub organizations does not automatically apply; re-confirmed that the live Vercel site serves the repository root and both tracked helper scripts while internal docs and QA remain untracked and 404, documented the Git-history exposure that persists independently of Vercel and the public-fork caveat, and prepared an owner-operated sequence for credential rotation, deploy-output allowlisting, private visibility, deployment-continuity verification, and separation of public content from internal notes, QA evidence, image originals, and backups; no settings, credentials, source, images, or deployment changed. **Correction (P3.55):** this entry recorded no GitHub security-feature limits. Secret scanning and repository-level push protection are unavailable for a private repository owned by a standard personal account (user-owned repositories qualify only under GitHub Enterprise Cloud with Enterprise Managed Users), and push protection for users covers public repositories only, so changing visibility would remove the free protections public visibility provides rather than add GitHub-native protection. Credential rotation through the issuing provider remains the first step, and private visibility remains the recommendation.
- **P3.55** — GitHub private-repository security-feature verification and secret-prevention plan. Checked current official GitHub documentation and verified that secret scanning runs free on public repositories but is unavailable for a private repository owned by a standard personal account (user-owned repositories qualify only under GitHub Enterprise Cloud with Enterprise Managed Users); that GitHub Secret Protection cannot be purchased for a personal account and requires an organization or enterprise on GitHub Team or Enterprise Cloud; and that repository-level push protection requires Secret Protection while push protection for users covers public repositories only. Concluded that changing this repository to private would disable the currently free secret scanning and push protection, and any Advanced Security feature such as code scanning, rather than add GitHub-native protection, while Dependabot alerts and the dependency graph would remain. Found no dedicated secret-scanning tool installed locally (gitleaks, trufflehog, detect-secrets, git-secrets, ggshield and secretlint all absent), installed and ran none, and documented redacted local detection, pre-commit prevention, a public deploy-output repository as a way to retain free GitHub scanning, and provider-side credential rotation; retained rotation-first and private visibility, and recorded the unverified per-repository security settings and account-level push-protection state as remaining uncertainty. No repository visibility, setting, credential, source file, image, or deployment changed.
- **P3.56** — Private-source/public-deployment architecture decision. Compared the three requested architectures against the project's actual zero-config Vercel static hosting, personal GitHub account, single local working tree and no-framework constraint, and re-confirmed from the earlier public 200 responses for `/scripts/check_counts.py` and `/scripts/verify_site.py` that the project serves the repository root as static output, so repository privacy alone would not stop Vercel from publishing every tracked file. Option A (private personal repository connected directly to Vercel) keeps the source private, preserves the existing deployment path and local workflow, and needs no second repository; Vercel's Hobby restriction on private GitHub repositories applies to organization-owned repositories, not personal ones, while the Hobby plan itself is limited to personal or non-commercial use, so the plan must be checked because the site carries AdSense and affiliate links. A `.vercelignore` allowlist (`/*` plus `!` entries, per Vercel's documented allowlist form) adds an output boundary with no build step and no second repository, which is the main structural benefit Option B otherwise provides. Option B (private source plus a public deployment-only repository) is feasible with this static tree: the public output would be the 152 non-script tracked files (106 HTML, 35 WebP, 5 PNG, 1 SVG, 1 ICO, 1 XML, 3 TXT), with the three tracked `.py` helpers, the internal docs, QA folders, backups, the previously identified exposed credential and development configuration excluded, and a fresh orphan history so no source commit is transferred; but it adds a second repository, a duplicate publication step, a scoped cross-repository token or deploy key if automated, and a copy procedure that must never use `git subtree`, `filter-repo` or a clone of the source history, and it retains free secret scanning and push protection only on the output, not on the private source. Option C (keep the public repository and remove internal material) preserves free GitHub scanning but leaves the source copyable and the previously identified exposed credential in the public history, so it does not meet the privacy objective and would still require provider-side rotation. Recommended Option A with an allowlisted `.vercelignore` boundary, rotation of the previously identified credential through its issuing provider first, manual publication only after the publishing hold lifts, and Option B only if a public output mirror is separately wanted; recorded that the live Vercel site predates P3.48 while the working tree carries 112 modified tracked files, so any redeploy is a release decision requiring explicit owner approval rather than a side effect of migration, that the three tracked helper scripts would stop being publicly served (they currently return 200), and that the Vercel plan, Git connection and production branch, Framework Preset, Output Directory, GitHub App access, domain state and per-repository security settings remain unverified and must be checked by the owner. No repository, Vercel, DNS, hosting, credential, source, image, or configuration change was made.
- **P3.57** — Vercel plan eligibility and deployment-allowlist decision. Rechecked current official Vercel terms, Hobby and Pro documentation, fair-use guidance and support channels: the binding Hobby rule is Terms of Service §4 (last updated 2026-10-19), “You shall only use the Services under a Hobby plan for your personal or non-commercial use”; the current Hobby and fair-use pages fetched on 2026-12-06 do not define commercial use or list advertising, AdSense or affiliate examples (the older financial-gain definition appears only in third-party summaries), so there is no current published de minimis or revenue-threshold exception and a monetized site cannot safely be assumed non-commercial. Pro is $20/month with one deploying seat and $20 monthly credit and is positioned for professional developers, freelancers and businesses; Vercel’s Help page offers community and sales contact (Pro includes email support), and only Vercel can make an account-specific eligibility determination. Reconciled the deployment inventory to 150 approved files: 105 HTML (83 root pages plus 22 guides, excluding the restricted `money-tools.html`), 42 image/icon assets (35 WebP, 5 PNG, 1 SVG, 1 ICO) and 3 SEO/text files (`sitemap.xml`, `robots.txt`, `ads.txt`); the P3.56 figure of 152 also counted the restricted page and the non-approved root text file. Designed the `.vercelignore` boundary as `/*` plus structural re-includes for `guides/` and `img/screens/`, followed by 150 exact `!path` file entries and no broad `!*.html` or directory glob, so unlisted and future files are excluded by default; the exact manifest was validated in memory and contains no `.py`, `.md`, `scripts/` or restricted HTML path. Found a blocking content conflict: five approved pages (`index.html`, `car-tools.html`, `home-tools.html`, `kitchen-tools.html`, `404.html`) link to `/money-tools.html`, and `sitemap.xml` contains one URL for it, so excluding the page would fail the no-broken-link and sitemap requirements until the owner either keeps the page, approves removing or redirecting those five links and the sitemap entry, or accepts a 404; only `ROADMAP.md` and `PROJECT_LOG.md` may be edited in this phase, so the allowlist cannot be implemented safely yet. Decision: Option A with Pro is the safest eligible architecture if monetization continues, because Option B does not avoid the Hobby commercial-use question and adds a second repository and sync step; Option A with Hobby is not assumed. No repository, Vercel, DNS, hosting, credential, source, image, or configuration change was made.
- **P3.59** — Money tools replacement hub. Created `money-tools-hub.html`, an independently authored Money landing page in the existing dark/yellow hub layout: four sections linking twelve verified indexable calculators (take-home pay, 1099 tax, hourly rate; mortgage, rent vs. buy, home affordability; loan, debt payoff, student loan; compound interest, retirement, net worth) plus the five money guides, with a skip link, landmarked navigation, one `h1`, section headings, a two-column grid that collapses to one column and visible focus outlines. The page is `noindex, follow` at its staging URL, unlinked and absent from `sitemap.xml`, so the five existing inbound links and the sitemap are unchanged; it references the restricted page zero times, and `money-tools.html` was not opened, read, hashed, copied or modified. All 31 internal hrefs (29 page links plus two icons) returned 200 from a local server. `scripts/check_counts.py` exits 1 with one expected drift — the staged page is outside its `SITE_PAGES`/`NOINDEX_TOOLS` model, and this phase could edit only the new page and these two docs; deleting the staging file when its content moves to `/money-tools.html` restores the model, while keeping it would need a one-line `SITE_PAGES` addition. Proposed same-URL replacement after owner approval: write this content into `/money-tools.html`, remove the `noindex` tag, change the canonical and the nav Money link to `/money-tools.html`, and add `!money-tools.html` to the 150-path `.vercelignore` manifest (151 paths, 158 lines). No redirect, `.vercelignore`, Vercel, sitemap, link or restricted-file change; nothing staged, committed, pushed, deployed, published or indexed.
- **P3.60** — Money hub promoted to the original URL. Replaced `money-tools.html` using the P3.59 page as the sole source, changing exactly three lines (canonical to `https://www.diy9lives.com/money-tools.html`, the staging `noindex, follow` meta removed, and the nav Money link pointed at `/money-tools.html`), then deleted `money-tools-hub.html`; the previous restricted content was never opened, read, copied, hashed or used, so its committed HEAD version is the only retained copy. Byte-identical backups of the hub and both docs were taken first. All 61 local checks passed: the replacement and every one of the 12 calculator and 5 guide destinations returned 200, the five inbound pages (`index.html`, `car-tools.html`, `home-tools.html`, `kitchen-tools.html`, `404.html`) each still link `/money-tools.html` exactly once, the retired hub and an unknown path return 404, and the 89-URL sitemap keeps one `/money-tools.html` entry with every loc mapping to a file. `scripts/check_counts.py` is green and unchanged — 70 tools (55 featured + 15 noindex), 22 guides, 89 sitemap URLs, 57 homepage cards — so no model edit was needed. The `.vercelignore` design moved from 150 to 151 exact entries (84 root HTML, 22 guides, 35 WebP, 7 root images/icons, 3 SEO/text) across 158 lines, still excluding credentials, the IndexNow key, scripts, docs, QA, backups and attachments; the file itself was not created. No browser, screen-reader or live-hosting check was possible because Playwright is not installed. No sitemap, redirect, link, Vercel, GitHub, DNS, credential or settings change; nothing staged, committed, pushed, deployed, published or indexed.
- **P3.61** — Deployment-boundary implementation. Confirmed Vercel's documented `.vercelignore` allowlist form (`/*` plus `!` entries) and that Vercel intends it to resolve for Git-sourced deployments, but its actual upload behavior cannot be proven here: the `vercel` CLI and the `ignore` package are not installed and this phase installed nothing. The `.vercelignore` file was therefore not created rather than guessed at. Implemented and proved the safer alternative: an exact 151-path `scripts/deploy_manifest.txt` (84 root HTML, 22 guides, 35 WebP screenshots, 7 root images/icons, 3 SEO/text) and a pure-Python `scripts/build_deploy_output.py` that copies only those paths into an empty directory outside the project, refuses traversal, symlinks, duplicates and unapproved categories, and verifies each output file byte-for-byte against its source. The generated 151-file output (3,295,856 bytes, content hash `7293398a…`) contains no scripts, docs, QA folders, attachments, backups, credentials or IndexNow-key-shaped file; all 94 files outside the manifest (92 pre-existing internal files plus the two new scripts) are absent, all 89 sitemap URLs resolve inside the output, all 151 paths return 200 from a local server, unknown and internal paths return 404, and `check_counts.py` exits 0. No browser, screen-reader or live-hosting check was possible. No `.vercelignore`, Vercel, GitHub, DNS, credential, sitemap or site page change; nothing staged, committed, pushed, deployed, published or indexed.
- **P3.62** — Deployment-architecture audit and preview plan. Independently re-ran the P3.61 boundary outside the repository: the manifest (sha256 `3229d5bf…`, 151 paths, 3,295,856 bytes) covers every root HTML (84/84), guide (22/22), screenshot (35/35), root image/icon (7/7) and all three SEO/text files; two fresh builds are byte-identical to each other and to source (`7293398a…`), and 1,566 checks passed with 0 failures. The checks included `open()` instrumentation proving the builder read only the manifest and the 151 approved files, plus clean refusals for traversal, absolute and backslash paths, hidden files, scripts, `.json`/`.md`/`.txt`, a key-shaped filename, duplicates, unapproved categories, a missing source, an output inside the project, a non-empty output and extra/missing/same-size-tampered output files. The 96 non-manifest files (4 root, 15 `.cloud-attachments`, 2 `.freebuff`, 69 QA, 6 scripts) are absent; the P3.61 figure of 94 omitted the two `.freebuff` metadata files. Compared P3.62-A (CLI from the generated output), P3.62-B (public output-only repository) and P3.62-C (Git-connected `.vercelignore` allowlist) against current Vercel documentation: A and B upload exactly the proven 151 files; C's Git-sourced `.vercelignore` resolution is documented (January 2023 changelog) but its exact negation and upload behavior is still unproven locally and its allowlist is error-prone. The 151 files and 3.3 MB are far inside the 15,000-file and 100 MB Hobby upload limits and the 100/6,000-deployments-per-day limits; default retention is 30 days on Hobby and Pro, and Hobby rollback reaches only the immediately previous production deployment. The decisive constraint: 110 of the 112 modified tracked files are on the manifest, including the approved `money-tools.html`, so A and B release exactly the reviewed working-tree pages but expose those 110 uncommitted changes to a public preview URL, while C deploys HEAD and therefore avoids all 112 but serves the old restricted `money-tools.html` unless one of the 112 is committed; no approach both includes the approved replacement and excludes all 112. Recommended A for the first preview-only proof, conditional on explicit owner approval of the 151-file release candidate, with B as the durable Git-driven architecture if a public output repository is wanted and C deferred until P3.64 commits the reviewed release and `.vercelignore` can be validated server-side. Prepared P3.63 separately: provider-side rotation of the previously exposed application credential before any deployment, with the replacement in Vercel secrets and never in the output, versus the restricted IndexNow verification key, which was not inspected, hashed or modified and which environment variables cannot replace because IndexNow requires a publicly retrievable root file; it remains excluded, and reissuing it plus adding a new public file to the manifest is a separate release decision. No CLI install, authentication, upload, deployment, repository, Vercel/GitHub/DNS setting, credential, sitemap or page change; only these two docs were edited, and nothing was staged, committed, pushed, deployed, published or indexed.
- **P3.63** — Exposed-credential remediation plan (owner-gated). Reviewed `ROADMAP.md`, `PROJECT_LOG.md` and `AGENTS.md` read-only: the exposure is recorded only as “the previously exposed application credential”, with no provider name, key identifier, file path, scope or creation date, so identifying the provider is an owner step and was not inferred here; the restricted IndexNow key file was not opened, read, hashed, copied, searched for or modified and remains outside this phase. No consumer is documented: the site is hand-written static HTML with no build step, no framework, no `package.json`, no server code, no serverless function and no API route, so no deployed page can read an environment variable and no replacement should be created until the owner proves a legitimate need. Revocation is provider-side and irreversible: sign in to the issuing provider with account recovery and 2FA confirmed, identify the key by its dashboard label or visible prefix without copying the value, revoke or delete it instead of merely regenerating, confirm the old value is rejected, and review provider usage and billing for spend incurred while it was exposed. A replacement, if one is needed at all, should be minimally scoped and kept in the owner’s password manager, reachable through Vercel environment variables only once actual server-side code exists, and never in a page, script, repository file, backup or deployment output. Services that could be affected: the Vercel static deployment (no documented dependency, so no page should break, though no browser check was possible), the provider account’s quota, billing and abuse exposure, and the public GitHub repository and its forks, where the historical copy cannot be retracted and rotation is the only remedy; history rewriting would not recall forks and needs a force-push the publishing hold forbids. Verification after revocation is provider-side rejection plus a local page load, with no rollback by restoring the old key: if a legitimate consumer breaks, issue it a new key and leave the old one revoked. Prevention without touching existing security-sensitive files: the builder copies bytes and cannot detect a key pasted into an approved page, so a later phase should add a new, never-deployed pre-build scanner outside the manifest that fails on credential-shaped content and prints only path and line, plus the missing `.gitignore` (none exists) for `.env*`, `.vercel` and output directories, while the owner should confirm that free public-repository secret scanning and push protection are enabled. Preview exposure is an explicit gate: Vercel preview URLs are reachable by anyone unless Deployment Protection is configured and verified; current Vercel documentation puts Vercel Authentication on all plans, Standard Protection as the default for new projects, Password Protection on Pro and Trusted IPs on Enterprise, while this project’s actual setting is unverified. No preview may be uploaded until the owner either approves the 151-file public exposure in writing or confirms an approved access-protection configuration, proven by an unauthenticated request returning a login redirect or 401 rather than 200 and by no bypass or shareable link being left open. Phase numbering is retained: P3.64 review/commit and architecture choice with any preview behind that gate, P3.65 accessibility completion, and P3.66 release, SEO and screenshot refresh. No credential, provider account, environment variable, secret, manifest, builder, page or setting was accessed or changed; only `ROADMAP.md` and `PROJECT_LOG.md` were edited, and nothing was staged.
- **P3.64** — Credential reconciliation, boundary re-verification and finish plan. Investigated the reported application/provider credential with value-blind scanners that printed only path, line and shape: 119 current text files (all 106 pages, the three SEO/text files, the Python helpers and the docs) contain zero credential-shaped strings and zero provider endpoints, and all 1,073 blobs across 111 commits and every remote branch contain none either; 156 distinct paths have ever been added — HTML, images, `ads.txt`, `robots.txt`, `sitemap.xml`, the key-shaped verification file, the Python helpers and one committed `.pyc` — so no `.env`, configuration or JavaScript file has ever been committed. The only key-like current values are public ownership proofs, not secrets: `msvalidate.01` (32 hex, Bing Webmaster, `index.html` only), `google-site-verification` (43 characters, 106 pages) and `impact-site-verification` (`index.html` and `partscout.html`), and the only external script/action hosts are Google Tag Manager, AdSense and one cdnjs reference. The reported credential therefore cannot be positively identified as separate from the restricted IndexNow verification key, which was never opened, read, hashed, copied, searched for or modified and which is public by design; no file was edited or removed, because the removal authorization requires positive identification. Provider-side revocation is advisable only if the owner independently recalls a real key from a provider dashboard; nothing here supports one, and the verification tokens must not be revoked because they prove site ownership. The restricted original `money-tools.html` history was excluded from every scan and is the one place a value could hide unseen. Re-verified the deployment boundary as-is: manifest `3229d5bf…` (151 paths, no duplicates, no scripts/docs/JSON) and builder `fb0c3f2e…` unchanged; two fresh builds outside the repository are byte-identical to each other and to the P3.62 output (`7293398a…`, 3,295,856 bytes, 106 HTML, 35 WebP, 5 PNG, 1 SVG, 1 ICO, 2 TXT, 1 XML); `--check` passes, tampered copies with one extra or one missing file both exit 1, all 89 sitemap locators are manifest paths, a credential scan of the output found nothing, and `check_counts.py` exits 0. Accessibility re-measured: 84 pages still lack `<main>` (62 root, including the two generator pages, plus 22 guides) while the same 22 root pages carry main, its id and a skip link, so every correction edits public pages and needs owner approval; no browser, keyboard, screen-reader or Safari check is possible without tools. Hosting facts are unchanged: 112 modified tracked files, 110 on the manifest, HEAD `41800d9`; Hobby's personal-or-non-commercial rule, the project's plan, protection scope, root/output settings and production configuration remain owner-verified unknowns, and previews stay blocked until the 151-file exposure is approved or protection is configured and proven. Finish plan recorded without renumbering: P3.65 accessibility corrections; P3.66 release finalization (commit review, `.gitignore` plus redacted build gate, preview gate, production after the hold lifts, SEO and screenshots only if tools are approved); P3.67 post-release monitoring and rollback rehearsal, optional. Conditional work stays outside those phases: provider revocation only if a real key is named, Pro purchase only if monetization continues, Deployment Protection only if a protected preview is wanted, IndexNow reissue only with a release decision; contrast, social cards and the Safari check remain optional. No page, manifest, builder, credential, hosting or Git state changed; only these two docs were edited and nothing was staged.
- **P3.65** — Accessibility landmarks, contrast cleanup and template review. Added one `<main id="main">` landmark around the content region, immediately after the primary navigation and before the site footer, plus a skip link and the existing `.skip` styling, to all 84 pages that lacked them: 62 root pages including the `invoice.html`/`proposal.html` generators and all 22 guides, leaving every existing wrapper element and class untouched so no CSS selector, layout rule or script hook moved; the 22 already-compliant pages were not edited. All 106 pages now have exactly one main, one `id="main"`, one skip link and the existing `:focus-visible` ring, with the landmark opening after the nav, closing before the footer, the skip link as the first body element and its rule inside `<head>`. The 84 landmark diffs are purely additive with no removed lines and per-file line endings preserved, and pages with pre-existing trailing scripts or print sheets keep those outside the landmark. Also raised eight inactive-state text colors from `#666` (about 3.45:1 on `#0a0a0a`) to the site's existing `#9a9a9a` muted value (about 6.9:1) in `bmi-calculator.html`, `sleep-calculator.html`, `unit-converter.html` and one 12 px chart label in `tire-size-calculator.html`, leaving that page's decorative legend dot and stroked circle unchanged because they are not text; 85 HTML files were touched in total. Verified: `check_counts.py` exits 0; a fresh build produces exactly 151 files (3,319,088 bytes, content `f0a84c19…`) with the unchanged manifest `3229d5bf…`, `--check` passes, all 106 output pages carry the landmark and skip link, and sample routes return 200; browser preview at 1280×900 and 390×844 shows the tool, guide and invoice layouts unchanged at desktop and stacked without horizontal overflow at mobile width, with no console errors (one aborted third-party ad request during navigation, pre-existing). The Freebuff template catalogue was reviewed for suitable patterns: `fintech-landing` and `usage-billing` for the near-black homepage and result-led calculator sections, `blog` for guide contents and reading progress, `bug-tracker` for category and command navigation, `payments-landing` and `insurance-landing` for widget-first and stepped tools, with every React/app template rejected; no template code was applied because a template can only be inspected by installing it into an empty project root, and the hand-written HTML/CSS/JS architecture is unchanged. Remaining: keyboard tabbing, screen-reader, Safari and real-device checks are unavailable here, and screenshot regeneration still needs Playwright, which is not installed. No commit, upload, deployment, publication or indexing occurred.
- **P3.67** — Comprehensive local site-quality, usability, content and growth program; release candidate only, nothing published. Audited all 70 tool pages and 22 guides with a read-only structural script, then reviewed the highest-risk calculators by hand. Fixed ten confirmed calculation, validation or display defects across seven tools: percentage zero/blank totals and zero base now show “—” with a specific message instead of Infinity/NaN, and removing more than 100% no longer clamps a valid negative result; race pace no longer turns a blank distance into one mile; discount rejects negative prices, tax and out-of-range percentages; invoice and proposal preserve a zero quantity instead of coercing it to one and refresh the line amount when quantity or rate changes; gas and road-trip reject blank, zero or negative MPG and negative costs instead of inventing a one-MPG vehicle. Added generated-row aria-labels to invoice, proposal, debt payoff, GPA, recipe cost, salary and unit-price, plus live status regions on percentage, race pace, discount, invoice, proposal, gas and road trip. Added contextual “Related guides” links to 12 guides without touching their review dates. Improved homepage empty-search recovery with Money/Home/Cars/Health buttons and made `filterCat` resolve its tab when called without a button; shortened ten overlong meta descriptions; removed a duplicate Editorial footer link from the disclaimer; corrected the contact page so it names the NHTSA VIN lookup, currency rates and QR CDN instead of implying nothing leaves the browser, and corrected the same “VIN is the exception” overstatement in the homepage hero. Added `scripts/check_tool_validation.py` (70 checks) alongside the 398-check math suite, and left the 151-file manifest, URLs, canonicals, indexation policy, monetization links and deployment boundary unchanged. Final build: 151 files, 3,325,938 bytes, content SHA-256 `86cf96f2…`; `--check`, credential gate (108 tokens, 0 findings), 151/151 manifest and 89/89 sitemap HTTP 200, 0 broken local links, 0 duplicate IDs, one main landmark and one skip link per page, no horizontal overflow at 390 or 1280 px and no console messages on the pages exercised. Not verified: Playwright is absent, Search Console/Vercel data is unavailable, 59 tools still lack an explicit live region, and not every one of the 70 calculators was re-derived formula by formula. Nothing staged, committed, uploaded or published; publishing hold remains active.
- **P3.68** — Trust accuracy, accessibility refinement, regression coverage and guide fact-check; local release candidate only. Audited every external request in the working tree: Google Analytics and AdSense load automatically on every page; the VIN decoder sends the VIN and the visitor's IP address to NHTSA only after Decode; the currency converter sends the selected base currency and currency-code list to Frankfurter on load and base change but never the amount; the QR generator loads its library from cdnjs/Cloudflare but keeps the encoded content in the page; the Google Form and affiliate destinations are contacted only after a click; Vercel receives ordinary request logs. Verified the provider pages used in the disclosures (NHTSA privacy policy, Frankfurter documentation, Cloudflare policy, Vercel policy, Google policy and partner-sites page) rather than inferring retention from a successful request. Rewrote the overbroad privacy claims in `privacy.html`, `contact.html`, `about.html`, `index.html` and `password-checker.html`, added a VIN disclosure and NHTSA link beside Decode, a base-currency/amount-local disclosure and Frankfurter link on the converter, a cdnjs/Cloudflare disclosure on the QR page, scoped cycle-data wording on the period tracker, scoped date wording and a polite result on the pregnancy calculator, and set every affected review date to December 7, 2026. Accessibility: of the 70 tool pages, 59 lacked an `aria-live` attribute at preflight (57 lacked any live/status semantics; two had only `role="alert"`/`role="status"`); added concise polite status regions to the VIN result, currency rate, bio/cold-email/resume outputs, date-difference, sleep, pregnancy and typing results, without adding regions to keystroke-driven calculators where every result update would be repeated. Added `aria-pressed` state to the QR content-type buttons, fixed the VIN invalid-input branch that left `aria-busy="true"` on the hidden result, and kept the existing main landmarks, skip links, focus rings and labels. Regression coverage: `scripts/check_tool_validation.py` grew from 70 to 126 checks (56 new) covering the disclosure wording, live/status markup, tax own-versus-spouse W-2 handling, QR pressed state, VIN busy reset and guide corrections; the existing math suite remains 398/398. Guide fact-check: read all 22 guides and corrected seven — 1099 half-SE $5,087, 22.3% worked-example set-aside, QBI and Additional Medicare sections and IRS/SSA sources; home-upgrades legacy factors reframed as planning factors plus the verified 2025 Cost vs. Value national benchmark; BTU tall-ceiling example 10,000; scaling pan depth 57% shallower; concrete 12-inch auger 2.4 cu ft; Pennsylvania car-deal 8% as combined 6% state plus 2% local; and the PA new-tire fee as per tire. Remaining 15 guides were reviewed with no material correction; the home calculator's rates remain legacy planning factors and the 2025 benchmark is the current national reference. Verification: `check_counts.py` 70 tools/22 guides/89 sitemap URLs/57 cards; 398 math checks; 126 validation checks; 106 pages with 0 duplicate IDs, 0 broken local links, 172 inline scripts parsing with `node --check`, one main and one skip link each; final build 151 files, 3,336,260 bytes, content SHA-256 `43ea3963d5854d3804211391468f91e24b6601ab7bcff416115241e44442a39a`, manifest `3229d5bf…`, `--check` and credential gate clean (108 public tokens, 0 findings), 151/151 manifest and 89/89 sitemap HTTP 200, outside-manifest paths 404. Browser checks used the existing preview browser at 1280×900 and 390×844: privacy, currency, VIN, QR, tax, home-ROI, 1099, resume and period pages had no console errors or horizontal overflow; the currency request contained only base and symbols, and the VIN valid request returned a 2003 Honda Accord. Limitations: Playwright is absent, so no automated end-to-end run, screen-reader or Safari check; the 48 remaining tool pages intentionally have no live region because their results update per keystroke; live Google Form submission and provider retention beyond published policies were not tested. Nothing staged, committed, pushed, uploaded, deployed or published; the manifest, builder boundary, restricted Money Tools page and IndexNow key were untouched.
- **P3.69** — Focused correction and closeout of the P3.68 cycle; local candidate only. Corrected the recipe-pan arithmetic in `guides/scaling-a-recipe.html`: a 9 by 13 pan is 117 sq in and an 8 by 8 pan is 64 sq in, so equal batter stands at 64 ÷ 117 = 54.7% of its original depth and is 45.3% shallower, not the inverted 43%/57% sentence left by P3.68; the pan table gained an 8 by 8 row and the 8-inch-round comparison (50.3 sq in) remains as the larger change. Rechecked every P3.68 numerical correction against its source text: the 1099 half-SE deduction ($5,087), 22.3% set-aside, QBI result ($4,630, limited to 20% of pre-QBI taxable income), Additional Medicare ($693) and own-versus-spouse W-2 Social Security room reconcile, but the W-2 section's suggestion that a $70,000 salary sits in the 12% bracket was wrong for a single filer in 2026 (the 22% bracket starts at $66,500 of gross income) and now states the 22% bracket explicitly; SSA confirms the $184,500 2026 and $192,300 2027 wage bases. Re-verified the 2025 Cost vs. Value national table (28 projects, 119 markets; garage door 267.7%, steel entry 216.4%, stone veneer 207.9%, minor kitchen 112.9%, basement 71%, major kitchen 50.9%, bath 80%, bath addition 53.3%; five projects above 100%), the 8,250 BTU rounding, the 12-inch/3-foot auger at 2.36 cu ft rounded to 2.4, the $30,430/$30,990 car-deal totals with a $560 tax difference, and Pennsylvania's $1-per-new-tire fee. Privacy wording: the homepage hero now names analytics and ads beside the three tool services and its device card names the VIN and base-currency requests instead of implying the rate request uploads typed input; `privacy.html` distinguishes sending data from loading code; `period-tracker.html` no longer says nothing is transmitted, `password-checker.html` scopes that claim to what is typed, and `case-converter.html` scopes it to pasted text; `guides/which-home-upgrades-pay-back.html` calls 91 cents the highest planning factor. Regression coverage: `scripts/check_tool_validation.py` replaced the string-only 57% assertion with four ratio checks (8x8 = 64, 9x13 = 117, 54.7% depth, 45.3% shallower, and no 43%/57% regression) and added five claim checks, growing from 126 to 135; the math suite remains 398/398 and counts 70 tools/22 guides/89 sitemap URLs/57 cards. Verification: build 151 files, 3,336,845 bytes, manifest `3229d5bf…` unchanged, content SHA-256 `d32ca9d4…`, `--check` and credential gate clean (108 public tokens, 0 findings); 151/151 manifest and 89/89 sitemap paths HTTP 200 with an outside path 404; 106 pages with 0 duplicate IDs, 0 broken local refs, 172 inline scripts parsing, one main and skip link each and 0 unlabeled controls; seven affected pages rendered at 1280 and 390 px with no horizontal overflow, no console output and the corrected text present. Limitations: Playwright remains absent, so `verify_site.py` cannot run and there is no automated end-to-end, screen-reader or Safari/WebKit check; `guides/which-home-upgrades-pay-back.html` had no separate pre-edit backup, though its LF style, zero CR bytes and final newline were unchanged. Nothing staged, committed, pushed, uploaded, deployed or published; the manifest, builder boundary, restricted Money Tools page and IndexNow key were untouched.

- **P3.66** — Release finalization and deployment-candidate verification. Fixed the candidate inventory: 151 manifest files are deployed, of which 110 are modified tracked pages and 41 are unchanged; the only modified tracked files outside the manifest are `scripts/check_counts.py` and `scripts/verify_site.py`, and the project files that stay out of the output are `AGENTS.md`, `ROADMAP.md`, `PROJECT_LOG.md`, the manifest, builder and gate, the math checker, and the new ignore file. Created `.gitignore` covering local secrets (`.env`, `.env.*` with `.env.example` allowed, `*.pem`, `*.key`, `*.p12`, `*.pfx`), tool metadata (`.freebuff/`, `.cloud-attachments/`, `.vercel/`, editor and OS files), generated or temporary artifacts (`__pycache__/`, `*.py[cod]`, `*.log`, `*.tmp`, `deploy-out/`, `diy9lives-deploy-*/`, `dist/`, `build/`, `tmp/`) and the internal QA evidence folders; verified with `git check-ignore` that `ads.txt`, `robots.txt`, `sitemap.xml`, the screenshots, `money-tools.html`, the docs, the manifest, builder and gate all remain version-control eligible, and the untracked set fell from 9 to 8 while the three QA folders and two tool-metadata folders became ignored. Added `scripts/check_deploy_secrets.py`, an output-only gate that refuses to scan inside the project tree, requires the output set to equal the manifest, rejects forbidden file types and key-shaped filenames, and detects secret prefixes, assignments, bearer tokens and private-key blocks while masking seven public ownership-token meta names through either `content=` or `value=`; it prints path, line, category and length, never a matched value, and never reads the repository, the IndexNow file or the restricted original page. Gate tests: clean output passes with 108 public tokens allowed (105 Google, one Bing, two Impact); a tampered copy with a fake OpenAI key, an assigned key, a private-key block, an `.env` file and a key-shaped filename exits 1 with every expected category and no value in stdout or stderr; a copy with only verification metas passes; `--output .` exits 2. Rebuilt twice outside the repository: byte-identical, 151 files, 3,319,088 bytes, content `f0a84c19…`, independent tree digest `d7c88642…`, `--check` exit 0. Validation: `check_counts.py` exit 0; all 89 sitemap URLs map to output files; 106/106 output pages carry the main landmark and skip link; all 151 paths return 200 from a server rooted at the output while `scripts/check_counts.py`, `ROADMAP.md`, `.env` and `deploy-out/x.log` return 404. Vercel procedure reviewed without uploading: the remaining steps are owner installation and authentication of the CLI, confirmation of the existing project name, scope and link, Hobby-versus-Pro eligibility, Root Directory and build/output settings, Deployment Protection scope and a verified unauthenticated block, written exposure approval, the preview command itself, post-deploy route and source-list verification, and a rollback rehearsal against the plan's retention limits; no step was executed and no Vercel setting was read or changed. Template findings are retained without installation or architecture change. Only `.gitignore`, the new gate, `ROADMAP.md` and `PROJECT_LOG.md` changed this phase; no page, manifest, builder, credential, hosting or Git state was altered, and nothing was staged, committed, pushed, uploaded, deployed, published or indexed.
- **P3.30** — PartScout development `noindex` implemented with owner approval.
  `partscout.html` gains exactly one `<meta name="robots" content="noindex, follow">`;
  its canonical, metadata, content and scripts are unchanged. It remains
  publicly accessible, out of `sitemap.xml`, and linked from the homepage
  development card. `scripts/check_counts.py` replaces `PENDING_INDEXATION`
  with `DEVELOPMENT_NOINDEX`, expects 17 noindex pages (15 tools + 404 +
  PartScout), and checks the sitemap against all remaining indexable pages.
  `scripts/verify_site.py` no longer has a pending-indexation exception.
  `AGENTS.md` records the policy. `sitemap.xml`, `robots.txt` and `index.html`
  are untouched. Verified: exactly one robots directive; canonical unchanged;
  PartScout absent from sitemap; `robots.txt` has no PartScout disallow; the
  homepage link remains; `check_counts.py` exit 0:
  `tools: 70 (55 featured + 15 noindex) | product pages: 1 | guides: 22 |
  sitemap URLs: 89 | homepage cards: 57`; `check_calculator_math.py`
  398 passed, 0 failed; target `git diff --check` exit 0. `verify_site.py`
  compiles but cannot run here (`ModuleNotFoundError: playwright`).
- **P3.15** — six ordinary resource links (`compound-interest.html`,
  `drywall-calculator.html`, `gas-calculator.html`,
  `home-renovation-roi.html`, `paint-calculator.html`,
  `resume-bullets.html`) moved from `.aff` / `.aff-btn` styling to
  neutral `.resource` / `.resource-t` / `.resource-btn`. Destinations,
  `rel="noopener"`, link text, layout and all nine sponsored links are
  unchanged. `.aff` anchors: 13 before, 7 after; sponsored anchors: 9;
  ordinary resource links: 6; affiliate disclosures: 7. `check_counts.py`
  exit 0; `check_calculator_math.py` 398 passed, 0 failed; six-file
  `git diff --check` exit 0. Browser/Playwright verification unavailable;
  no visual run. HEAD `41800d9`, 112 modified, 6 untracked.
- **P2.9** — 11 files: six affiliate disclosures, four `sponsored` links,
  policy wording, privacy "Affiliate links" section, mobile category fade,
  focus `scrollIntoView`, `scroll-margin-top:110px`, hero exception removed,
  CTA spacing, `All (55 tools + 2 links)`, `<main>`, nav/region labels.
  Browser checks passed in five viewports: no overflow, no console/page errors,
  search works, Escape restores, Finance shows 9 tools, mobile bar and keyboard
  focus work. `index.html` hash `575dee86…` (git blob `15b16dac…`).
  **P2.22 clarification (2026-12-04):** "six affiliate disclosures, four
  `sponsored` links" describes the P2.9 change set (11 files), not a
  site-wide census, and the method behind those two figures cannot be
  reconstructed from today's tree. The current re-measurement (P2.22) is a
  different count and must not be compared with it directly: 13 `.aff`
  anchors in 11 files (`index.html` 3, ten pages 1 each), 7 of them
  carrying `rel="sponsored"`; 9 anchors carry `rel="sponsored"` in 7 files
  (`index.html` 3, six calculator pages 1 each); `disclaimer.html`,
  `privacy.html` and `terms.html` mention `rel="sponsored"` in prose only;
  `partscout.html` has disclosure prose and no `sponsored` anchor. Anchor
  counts are not necessarily unique external destinations.
- **P2.10** — read-only layout study (directory-first, compact trust bar,
  tighter spacing, collapsed intro) in five viewports plus A/B/B2 simulations.
  Conclusion: keep the current P2.9 layout; no source edit.
- **P2.11** — this workflow: `AGENTS.md` (rules, commands, A–G process,
  report template) and `ROADMAP.md` (this file). No source page changed.
- **P2.12** — QA count model + verifier maintenance; no page, CSS, copy or
  indexation changed. `check_counts.py` now models 70 tool pages = 55 featured
  + 15 `noindex`, classifies `partscout.html` as a product page, keeps it out
  of the sitemap through an explicit `PENDING_INDEXATION` constant, and checks
  the homepage counters (55 featured + 2 support links) and the search/`All`
  labels. `verify_site.py` excludes site pages, `404.html` and
  `partscout.html` from its tool list, expects 35 screenshots, accepts the two
  real lastmod dates, skips the pending page in the sitemap check, and
  normalizes Windows `guides\` path separators to `/` before building URLs
  (pre-existing bug that would have failed the sitemap check on Windows).
  `python scripts/check_counts.py` exits 0: `tools: 70 (55 featured + 15
  noindex) | product pages: 1 | guides: 22 | sitemap URLs: 89 | homepage
  cards: 57`. `verify_site.py` compiles but still cannot run here (no
  Playwright).
- **P2.13** — 72 pages' `og:image:alt` corrected (metadata only). The
  shared social card `og-image.png` (1200x630) prints "55 tools · No login ·
  No paywall", so the 69 tool pages plus `about.html`, `privacy.html` and
  `terms.html` that said "70 free tools" now say "55 featured free tools",
  matching `index.html`. Exactly one line changed per file, proved against
  per-file backups (line-by-line comparison: 72/72 files, one intended line
  each); no formula, layout, link, canonical or indexation change.
  `check_counts.py` now validates both claim kinds (70 tool pages vs 55
  featured) and refuses an `og:image:alt` count that the image does not show.
- **P2.15** — social metadata completed on 105 pages (metadata only, no CSS,
  copy, canonical or indexation change), 29 of them on the 22 guides +
  `guides.html` + the 6 hub/legal pages and 99 gaining `twitter:image:alt`
  (each matching that page's own `og:image:alt`; all 99 `twitter:image`
  pages now have one). 29 pages gained `og:image:alt` and
  `og:image:width/height` 1200x630, the dimensions verified against
  `og-image.png` (1200x630 PNG). The six hub/legal pages (`car-tools`, `home-tools`,
  `kitchen-tools`, `money-tools`, `editorial`, `disclaimer`) gained the
  shared image after their canonical tag. `partscout.html`'s alt no longer
  describes PartScout on the DIY9lives card: it now describes the actual
  image. `404.html` was intentionally left preview-free. Proved against
  per-file backups: 105 files edited, only whitelisted inserted lines, one
  corrected line (partscout), line endings unchanged, 404 byte-identical.
  `check_counts.py` now also checks the social-preview metadata matrix.

- **P2.20** — explicit placeholder contrast implemented and verified in
  three browsers: Chrome **158.0.8127.89**, Firefox **161.0.1** and Edge
  **158.0.4370.45**. Safari/WebKit remains unverified (no macOS or WebKit
  runtime on this machine), so this is not a universal cross-browser
  result. 23 pages edited.
  `index.html` already had the identical `.search-input::placeholder` rule,
  so it was left untouched to avoid a duplicate declaration. One line per
  page, `input::placeholder,textarea::placeholder{color:#a3a3a3;opacity:1}`,
  appended at the end of each page's first `<style>` block; no other CSS,
  markup, metadata or config changed. Contrast: Chrome/Edge went from
  `rgb(117,117,117)` **4.10** on `#111` and **4.30** on `#0a0a0a` to
  `#a3a3a3` **7.49 / 7.85**; Firefox from **5.83** to **7.49**; the index
  search stays **7.30** on `#141414`. Re-rendered in Chrome
  **158.0.8127.89**, Firefox **161.0.1** and Edge **158.0.4370.45**: all
  six representative controls (bio `#bName`, invoice `#yourName`, invoice
  `#notes` textarea, gpa input, case-converter textarea, index
  `#searchInput`) compute `rgb(163,163,163)` at opacity 1, focused and
  unfocused. Verified: exact reconstruction of every edit (removing the one
  inserted line restores the backup byte-for-byte), 0 structural problems,
  `check_counts.py` exit 0, metadata 105/105 and 99/99, canonical 106,
  noindex 16, sitemap 89, `robots.txt` untouched.

- **P2.21** — read-only consolidated checkpoint; no source, CSS, metadata,
  configuration or indexation file changed, and nothing was committed or
  published. Chrome **158.0.8127.89**, Firefox **161.0.1**, Edge
  **158.0.4370.45**, desktop 1280x800 and mobile 390x844 (mobile Chrome
  only).
  - Aliases: **54/54** search aliases resolve to their matching card in all
    three browsers.
  - Search: `mortgage` → 2 cards and `2 featured tools match`; `zzzz` →
    `No tools match. Suggest one →` with `No featured tools match` and 0
    cards; Escape clears the field and restores all 57 homepage cards with
    `all` active.
  - Categories: Finance → 9 cards and `9 featured tools shown`; real
    keyboard Tab+Enter filters, Health Enter gives 5 cards and
    `5 featured tools shown`; All restores.
  - Keyboard: real Tab from the search input (past four card links) reaches
    `button.cat-tab` with `:focus-visible` true; Enter applies the filter.
  - Affiliate markup (P2.22 re-measurement): 13 `.aff` anchors in 11 files,
    7 carrying `rel="sponsored"`; 9 anchors carry `rel="sponsored"` in 7
    files; the three policy pages mention `rel="sponsored"` in prose only;
    PartScout keeps its disclosure prose.
  - Placeholder: the six representative controls compute
    `rgb(163,163,163)` at opacity 1, focused and unfocused, in all three
    browsers, so the P2.20 fix holds.
  - Contrast: placeholder **7.49** on `#111`, **7.85** on `#0a0a0a`, index
    **7.30** on `#141414`; affiliate disclosure **7.85**; PartScout
    `.fineprint` **7.48**; guide footer link **5.58**; mortgage
    `.result-sub` **7.04**.
  - Layout: 0 px horizontal overflow on 11 desktop pages, 0 px on mobile
    index, scrollable mobile category bar with fade hint and focus scroll;
    guide mobile padding `32px 18px`; PartScout text 507/507 desktop and
    358/390 mobile.
  - Integrity: 106 pages with 0 doctype/style/brace problems; metadata
    105/105 and 99/99; canonical 106; noindex 16; sitemap 89; `robots.txt`
    SHA-256 `0852f988…` unchanged.
  - **No verified functional regressions** in the tested range. Not tested
    or blocked: Safari/WebKit (no macOS runtime), real screen-reader
    output, clipboard content after Copy (headless read is empty), the print
    dialog (deliberately not opened), and Firefox/Edge mobile.

- **P2.24** — five financial/conversion defects fixed in five tool pages,
  plus a new regression checker. No formula that P2.23 verified as correct
  was rewritten; no indexation, metadata, CSS design-system, navigation or
  affiliate change.
  - `debt-payoff-planner.html`: `simulate()` no longer reports a plan that
    never clears its interest as paid off at the 600-month cap. It returns
    `paidOff` plus a `shortfall` list (a debt whose minimum is at or below
    its monthly interest); cards show "Not debt-free within 600 months",
    replace the payoff interest with `—`, name the shortfall debt in dollars
    and award no "Saves more" badge. Reproduced $1,000 / 30% APR / $10
    minimum / $0 extra: before "Debt-free in 600 months" and "Total
    interest paid $1,631,067,459"; after "Not debt-free within 600
    months", interest `—`, "minimum payment $10 a month against $25 of
    monthly interest". The default three debts with $200 extra still pay
    off (55 months, $5,089 avalanche).
  - `unit-converter.html`: a US short ton is now `1/907.18474` (2,000 lb)
    and a metric tonne stays `0.001` (2,204.62 lb), with distinct
    "ton (US)" / "tonne (metric)" labels and updated references. Before,
    both read 2,204.62 lb. Other weight, length and volume factors are
    unchanged.
  - `rate-calculator.html`: the hours slider is labelled "Working hours per
    week", which is what the formula already does when it applies the
    non-billable overhead. Six copy locations aligned (label; two
    explanatory paragraphs; worked-example heading and lead; overhead
    paragraph; common-mistake bullet; FAQ question and answer plus its
    JSON-LD copy). A 100% tax buffer now shows `—` and a validation
    message instead of `$Infinity`. Arithmetic otherwise unchanged: worked
    example $111/$139, page default $123/$154, 40 hours $77, 0% buffer $86.
  - `retirement-calculator.html`: the income card is split into "Est.
    monthly income, future $ (4% rule)" (nominal) and "Est. monthly income,
    today's $" (realValue × 4%/12), so nominal dollars are never presented
    as today's buying power. Future-value and real-value math untouched;
    0% inflation makes the two equal.
  - `ev-vs-gas-cost-calculator.html`: blank, zero or negative MPG now shows
    `—` with a validation message instead of being treated as 1 MPG (which
    reported $42,000 of gas and fabricated savings). A negative saving is
    labelled "Extra yearly fuel cost with the EV", shown at its real value
    (never `Math.abs`) with a note that the premium never pays back; a
    difference within $0.50 shows a $0 "Fuel cost difference".
  - `scripts/check_calculator_math.py` (new): 103 regression checks that
    extract the pages' real `simulate()`/`calc()` functions and factor
    tables and run them in Node with a DOM stub, covering the reproduced
    defects, ordinary valid inputs, blank/zero/negative and boundary inputs,
    NaN/Infinity and label-vs-number agreement. Verified:
    `python scripts/check_calculator_math.py` exit 0 (103/103);
    `python scripts/check_counts.py` exit 0 (70 = 55 + 15, 89 sitemap URLs,
    57 cards).
  - Not checked: no browser was used, so focus, mobile layout, the rendered
    appearance, Safari/WebKit, screen readers and the print view were not
    re-tested for these pages. Colour values in the two diffs shown below
    are earlier phases' edits, not P2.24.

- **P2.25** — EV vs gas electricity-price validation. One tool page, its
  regression checker and this file; no other page touched, no CSS system or
  indexation change.
  - `ev-vs-gas-cost-calculator.html`: added an explicit free-charging
    checkbox (`freeCharge`) and a validation gate before any number is
    written. A blank home price, a negative home price, a typed `$0` with
    the box unticked, and a blank/zero/negative public price while the
    public share is above 0 now show `—` for gas/year, EV/year, both
    per-mile figures and the saving, each with one specific message that
    names the input. None of the messages contains a dollar amount.
  - Zero is no longer silently an ordinary paid rate: typing `0` asks the
    user to confirm free charging, and ticking the box is the supported
    free-charging scenario. Ticked, the home rate is `$0/kWh` and the
    result text says so; if a positive price is also entered, the text
    says that price is ignored.
  - Reproduced blank price: before, an empty home price printed `$0` of EV
    fuel a year, `$1,400` of savings and a "3.6 years" payback; after,
    all four cost cells and the saving are `—` with "Enter your home
    electricity price per kWh, or tick “My home charging is free”…". Free
    charging ticked with a blank price: `$0` EV/year, `$1,400` saving,
    3.6-year payback, "counted at $0/kWh, as you selected". Invalid MPG
    together with an invalid electricity price: the MPG message wins.
  - Unchanged: the MPG gate and message, the three result branches, the
    negative-saving wording and its extra-cost label, and the `Math.abs`
    removal from P2.24. Valid defaults still `$1,400` / `$612` / `$788` /
    6.3 years / `$0.12` / `$0.05`; 100% public charging at `$0.45` still
    the honest `$220` extra cost; equal costs still the `$0` "Fuel cost
    difference".
  - `scripts/check_calculator_math.py`: the DOM stub models `checked`, and
    eight cases were added — blank, zero and negative home price; blank
    and negative public price; invalid MPG with invalid electricity;
    free charging with a blank price and with a conflicting positive
    price — plus source guards for the checkbox, its copy and the absence
    of a dollar amount in the messages.
  - Verified: `python scripts/check_calculator_math.py` exit 0 (147/147);
    `python scripts/check_counts.py` exit 0 (70 = 55 + 15, 89 sitemap
    URLs, 57 cards).
  - Not checked: no browser, so the checkbox rendering, focus order,
    mobile layout and the live page were not re-tested; Safari/WebKit,
    screen readers and the print view were not tested. A blank kWh per 100
    miles, a blank gas price and blank miles still read as 0 (item 6,
    fixed in P2.26).

- **P2.26** — EV vs gas required-input validation. The same three files
  (`ev-vs-gas-cost-calculator.html`, its regression checker and this file);
  no other page, CSS system or indexation change.
  - `ev-vs-gas-cost-calculator.html`: blank, zero and negative annual
    miles, a blank/zero/negative gas price, a blank/zero/negative kWh per
    100 miles and a blank/negative/above-100 public share now stop the
    calculation with one specific message and `—` in every result cell; no
    number is ever written from a missing input. The MPG gate stays first,
    so an invalid MPG still wins over an invalid electricity price.
  - Charging mix: a price is required only when its source is used. 100%
    home or 100% public charging needs only that price; a missing public
    price no longer blocks all-home charging and a missing home price no
    longer blocks all-public charging. Mixed charging validates both. The
    share is rejected outside 0–100 instead of being silently clamped.
  - Free charging: ticking the box now disables the home price input, and
    the page says the entered rate is ignored. Unticking it re-enables the
    field and its validation. Free home charging never makes public
    charging free: the public price is still required while the share is
    above 0, and the result text says so.
  - Copy: an inline hint under the checkbox and two paragraphs in
    "Setting up both cars honestly" explain the 100% share, the irrelevant
    price and the disabled field.
  - `scripts/check_calculator_math.py`: the DOM stub models `disabled`,
    `runEv` reports the disabled state and the preserved home value, and
    19 new cases were added — blank, zero and negative miles; blank and
    negative gas price; blank and zero kWh per 100 miles; blank, negative
    and above-100 share; 100% public without a home price; all-home
    without a public price; 100% public without a public price; mixed
    without a home price; mixed without a public price; valid mixed
    charging; free home charging with public charging still priced; free
    charging ticked then unticked — plus source guards for the disabled
    field and the new copy.
  - Verified: `python scripts/check_calculator_math.py` exit 0;
    `python scripts/check_counts.py` exit 0.
  - Not checked: no browser was used, so the disabled field's rendering,
    focus order, mobile layout, Safari/WebKit, screen readers and the
    print view were not re-tested.

- **P2.27** — fractional-year cost accuracy in rent vs. buy and true cost
  of ownership. Four files only (`rent-vs-buy-calculator.html`,
  `true-cost-of-ownership-calculator.html`, `scripts/check_calculator_math.py`
  and this file); no other page, CSS system, metadata or indexation
  change. It closes the P2.23 fractional-year finding; P2.23 has no entry
  of its own in this file (the only mention was inside P2.24), so there
  is no separate finding to re-label.
  - `rent-vs-buy-calculator.html`: recurring annual charges were looped
    with `y<years`, which runs **once per year rounded up** — at 7.5
    years that charged eight full years of property tax, maintenance,
    home insurance and rent — and the mortgage loop ran ceil(months) full
    payments while `totalMortgagePaid` used the fractional months. The
    period is now split into whole years plus a fraction: the fraction is
    charged that share of the year's own amount (year-index value ×
    fraction), and a partial month adds interest `balance × monthlyRate ×
    fraction` and principal `payment × fraction − interest`. One-time
    closing (3% of price) and selling (6% of the future value) costs are
    unchanged and never prorated. Integer years are identical: 7 years
    still buys for $150,097 against $153,826 to rent (buying by $3,730),
    8 years $164,519 / $177,303, 30 years $263,327 / $727,011.
  - Measured before → after at 7.5 years: net cost to buy **$163,688 →
    $157,426**, net cost to rent **$181,875 → $165,641**; the extra
    year alone was $6,263 of tax/maintenance/insurance and $16,234 of
    rent. At 7.3 years: $163,104 → $154,522 and $183,661 → $160,933
    (the old month loop also ran 88 payments). At 0.5 years: $49,853 →
    $44,853 and $23,647 → $10,447. At 29.5 years: $281,098 → $268,288
    and $747,267 → $716,161.
  - `true-cost-of-ownership-calculator.html`: depreciation used
    `y<years`, so 5.5 years applied **six** full years of the curve, and
    the loan loop ran ceil(months) payments, which took an extra month
    of interest. Depreciation now multiplies by `1 − rate × fraction`
    for the partial year (half a year takes half of that year's
    percentage) and a partial month adds only its interest. Insurance,
    maintenance and fuel were already linear in the period and are
    unchanged, so the yearly figure divides by the real period (5.5, not
    6). Integer years are identical: 5 years is still $44,320 in total,
    $8,864 a year and $739 a month, matching the worked example's
    $18,601 / $5,219 / $7,000 / $4,500 / $9,000 table; 6 years
    $49,896 / $8,316; 1 year $12,895.
  - Measured before → after at 5.5 years: **$47,846 / $8,699 a year →
    $47,108 / $8,565**, depreciation $3,650/yr → $3,516/yr. At 1.25
    years: $18,515 / $14,812 → $15,365 / $12,292 (the old curve
    applied two full depreciation years). At 4.75 years: $43,276 / $9,111
    → $42,820 / $9,015. At 10 years the 60-month interest cap still
    holds.
  - Modeling assumptions, now stated in a "part-year" tip on both pages:
    within a partial year the applicable year's percentage is applied in
    proportion; a partial month carries interest only on the opening
    balance at the monthly rate; one-time costs are never prorated; rent
    is still paid annually in advance per the existing
    `rent × 12 × (1 + increase)^y` model.
  - `scripts/check_calculator_math.py`: both pages were added to the
    page list and to the Node harness (their real `calc()` with the DOM
    stub), plus source guards. Sections 6 and 7 assert hand-derived
    values: 7, 8, 7.5, 7.3, 0.5, 29.5 and 30 years for rent vs. buy,
    and 1, 1.25, 4.75, 5, 5.5, 6, 10 and a blank period for ownership
    cost, including that the five "/yr" rows sum to the yearly figure and
    that the total equals the yearly figure times the real period. All
    P2.24–P2.26 checks are untouched.
  - Verified: `python scripts/check_calculator_math.py` exit 0
    (311/311, up from 235); `python scripts/check_counts.py` exit 0
    (70 = 55 + 15, 89 sitemap URLs, 57 cards). The same checker was
    also run against copies of the pre-edit pages in `%TEMP%`, where the
    new checks failed as intended.
  - Not checked: no browser was used, so the new tip's rendering, focus
    order, mobile layout, Safari/WebKit, screen readers and the print
    view were not re-tested; non-numeric years, and a period that ends
    inside a partial month after the loan term, are outside this phase.

- **P2.29** — fractional-period cost accuracy in lease vs. buy. Three files
  only (`lease-vs-buy-calculator.html`, `scripts/check_calculator_math.py`
  and this file); no other page, CSS system, metadata or indexation change.
  It closes both P2.28 defects on that page. P2.28 was a read-only audit
  and has no entry of its own in this file, so its findings are recorded
  here.
  - `lease-vs-buy-calculator.html`: with a blank resale field the automatic
    curve looped `for(var y=0;y<years;y++)`, which runs **once per year
    rounded up** — at 3.5 years that applied four full years (20%, 15%,
    13%, 12%) and valued the car at **$18,221** instead of the 3.5-year
    **$19,464** — so the buy side lost $1,242 of equity it would still
    own. The period is now split into whole years plus a fraction, and the
    fraction is charged that share of the next year's rate
    (`1 − rate × fraction`), matching P2.27's convention. The loan loop
    also ran `m<monthsHeld` and so took one extra monthly principal
    payment while `totalLoanPaid` used the fractional months (at 3.3 years:
    40 payments of principal, 39.6 payments charged, balance $11,653
    instead of $11,873); a partial month now adds interest
    `balance × rate × fraction` and principal
    `payment × fraction − interest`, and no full extra payment is taken.
    One-time lease signing (`leaseDown`) and purchase (`buyDown`) money is
    still never prorated, and the lease side keeps the proportional
    `leasePayment × 12 × years` model, now stated in the copy.
  - The verdict changes at 3.5 years on the page's defaults ($35,000 car,
    $3,500 down, 6.5% over 60 months, $450 a month and $2,000 at
    signing): leasing **$20,900** against buying **$21,708 → $20,466**, so
    "Leasing saves about $808" becomes "Buying saves about $434". Half a
    year moves from $7,987 → **$4,487** to buy (half of the first year's
    20% instead of all of it). Whole periods are unchanged: 3 years
    $18,818 to buy / $18,200 to lease (leasing by $618), 1 year
    $8,885 / $7,400, 5 years with the loan paid off $24,081 / $29,000,
    6 years $25,557, and a blank period $8,885. A manual resale at 3.3
    years moves $19,559 → **$19,780**, which is the balance correction
    alone.
  - Copy: a new "part-year" tip states that at 3.5 years the lease cost
    covers 3.5 years of payments, the loan is paid down over 42 months and
    the last partial month is prorated rather than charged as a full
    monthly payment.
  - `scripts/check_calculator_math.py`: the page was added to the page list
    and to the Node harness (its real `calc()` with the DOM stub); section
    8 asserts 3, 1, 3.5, 0.5, 3.3, 5, 6 and blank years for the
    automatic and the manual resale paths, the unprorated one-time costs,
    the proportional lease cost, the verdict flip and source guards. All
    P2.24–P2.27 checks are untouched.
  - Verified: `python scripts/check_calculator_math.py` exit 0
    (**350/350**, up from 311); `python scripts/check_counts.py` exit 0
    (70 = 55 + 15, 89 sitemap URLs, 57 cards). The same checker against
    the pre-edit page in `%TEMP%/p229/prefix-check-p229` exits 1 with
    **17 failures**, all P2.29, **0** P2.24–P2.27 failures and no
    traceback.
  - Not checked: no browser was used, so the new tip's rendering, focus
    order, mobile layout, Safari/WebKit, screen readers and the print
    view were not re-tested. The page defines no minimum or maximum
    holding period, so negative periods and periods above 15 years are
    outside this phase.

- **P2.31** — car payment: the tax copy and the over-funded deal. Two files
  only (`car-payment-calculator.html` and
  `scripts/check_calculator_math.py`), plus this log entry. It closes both
  P2.30 defects. P2.30 was a read-only audit and has no entry of its own in
  this file, so its findings are recorded here. The tax formula itself is
  unchanged: sales tax is still charged on the full vehicle price.
  - Copy: step 1 of "Building a car payment you can live with" said "the
    amount financed is the price minus both, plus sales tax on the
    difference", which describes a net-of-trade tax basis that the script
    has never used (`var taxAmt=price*(taxR/100)`). Under
    $30,000 / $2,000 down / $5,000 trade / 8%, the sentence promises
    $1,840 of tax and a $24,840 loan ($491 a month at 6%), while the page
    charges $2,400 and finances $25,400 ($491 a month at 6%, $502 at the
    6.9% default rate). The step now says the tax is charged on the full
    price and that the loan is the price plus tax minus the down payment
    and the trade-in, which matches the other four places on the page
    (the how-to note, the FAQ, the last-reviewed note and the worked
    example) and the out-the-door calculator's separate treatment.
  - Guard: `calcCar()` computed `loan=price+taxAmt-down-trade` and went on
    to print `$-75/mo` for a $20,000 car with $15,000 down and a $10,000
    trade (a −$3,800 balance) or $25,000 down on the same car, with a
    negative total interest and a "total cost" that excluded the money
    already paid. A balance below zero is now rejected: the payment, loan,
    interest and total cost read "—", the sub-line names the down payment
    plus trade-in and the price plus tax, and the true-cost card says it is
    paused instead of adding the running costs to a stale or negative
    payment. The page stays usable: correcting an input recalculates.
  - Kept: a balance of exactly zero is still a valid deal and is not
    rejected. $20,000 with $21,200 down, or $20,000 down plus a $1,200
    trade at 6% tax, shows $0/mo, $0 of interest, a $21,200 total and a
    true monthly cost of $353 (insurance, fuel, maintenance and
    registration only). A 0% rate still divides the balance by the term
    ($333/mo on $20,000 over 60 months, $0 of interest).
  - `scripts/check_calculator_math.py`: the page was added to the page list
    and to the Node harness (its real `calcCar()` with the DOM stub);
    section 9 asserts the $634 default, the $28,000 worked example (tax
    $1,680, loan $26,680, $527 at the 6.9% default rate and $516 at 6%,
    interest $4,942 and $4,268), the $30,000 / $5,000-trade case (tax
    $2,400, loan $25,400, $491 at 6%, $502 at 6.9%), both rejected
    deals, the two zero-balance deals, a 0% rate, a 24-month term, a valid
    deal after an invalid one, and source guards for the tax sentence and
    the guard. All P2.24–P2.29 checks are untouched.
  - Verified: `python scripts/check_calculator_math.py` exit 0
    (**398/398**, up from 350, of which 48 are new car checks);
    `python scripts/check_counts.py` exit 0 (70 = 55 + 15, 89 sitemap
    URLs, 57 cards). The same checker against the pre-edit page in
    `%TEMP%/p231/prefix-check-p231` exits 1 with **16 failures**, all
    P2.31, **0** P2.24–P2.29 failures and no traceback.
  - Not checked: no browser was used, so the new "—" placeholder and the
    paused true-cost card were not seen rendered, and the focus order,
    mobile layout, Safari/WebKit, screen readers and print view were not
    re-tested. The section 9 checks run the page's own script against a
    DOM stub: they establish the arithmetic and the strings it writes,
    not a browser test. `scripts/verify_site.py` (line 103, which still
    pins $634) and `scripts/capture_screens.py` both need Playwright,
    which is not installed.
  - Proposed follow-up, not changed: the result line labels the entered
    rate "Interest rate: 6.9% APR" and the monthly payment is computed
    from rate ÷ 12, which is the nominal note rate, not the contract APR
    that includes fees. If that wording is worth changing, label the field
    and the result as the note rate, or ask for the APR and disclose the
    fees it includes; no formula change was made in P2.31.

- **P3.1** — the paint guide's first inline SVG diagram. One file
  (`guides/how-much-paint-do-i-need.html`) plus this entry. It follows the
  P2.32A exploration (keep the near-black/yellow identity, restrained
  line-art SVG, no framework or dependencies).
  - Purpose: draw the guide's own example once — the 12 by 10 room as a plan
    with a dashed 44 ft perimeter, then its four walls unfolded into a strip of
    44 ft × 9 ft = 396 sq ft, with one door (20 sq ft) and two windows
    (15 sq ft each) drawn dashed in coral, and gross 396 − openings 50 = net
    346 sq ft underneath. No measurement, formula or example value was added or
    changed: every number is the guide's own.
  - Accessibility: `role="img"` with one `<title>` and one `<desc>`
    referenced by `aria-labelledby`; figure with a single `<figcaption>`;
    openings named in text ("door 20 sq ft", "two windows 15 sq ft each") and
    drawn dashed, so colour is never the only cue; labels are 13–15 SVG units
    so the figure stays readable at narrow widths.
  - Style: inline SVG, viewBox `0 0 320 340`, `width:100%;max-width:520px`,
    system font, near-black panel, yellow measurements, coral openings,
    1–1.6 px strokes. No gradients, shadows, filters, images or external
    references.
  - Verified: the SVG parses as XML (`xml.etree`), its ids resolve, it has no
    external references, and removing the figure block leaves the file
    byte-identical to the pre-edit backup (so no existing wording changed);
    `python scripts/check_counts.py` exit 0 (70 = 55 + 15, 89 sitemap URLs,
    57 cards, 22 guides); the diff is 33 added lines and 0 removed content
    lines. Script and style tag counts are unchanged (4 and 3).
  - Not checked: no browser was used, so the figure's rendering, mobile
    scaling, Safari/WebKit, zoom, screen-reader announcement and print view
    were not seen. `scripts/verify_site.py` and `scripts/capture_screens.py`
    still need Playwright, which is not installed. The diagram has not been
    visually verified.
  - The matching `paint-calculator.html` was unchanged in P3.1; P3.2 added
    its live diagram.

- **P3.2** — the paint calculator's matching live diagram. One file
  (`paint-calculator.html`) plus this entry. It reuses P3.1's visual language
  (near-black panel, yellow measurements, coral openings, restrained line art)
  and the P2.32A direction.
  - Purpose: draw the first room row from the calculator's own live values.
    Plan view: the footprint as a dashed yellow outline scaled to its length
    and width, with both dimensions labelled and "dashed outline = perimeter".
    Below it the four walls unfold into one strip, 270 units wide and
    proportional to perimeter and ceiling height where it fits (clamped
    30–96 units), labelled "perimeter × height = gross sq ft". Under the
    strip a bar shows the deducted opening area in coral against the yellow
    net area, labelled with the door and window counts and their 20 and
    15 sq ft allowances, the net square feet, and the room's gallons at the
    selected coats and coverage including the 10% buffer.
  - Live values: every number comes from `rooms[0]`'s length, width, height,
    door and window counts plus the global coats and coverage selects. A new
    `dgNum` formatter and `renderDiagram(room)` rebuild the SVG inside
    `recalc()`. The gallons line matches the materials table's per-room
    figure (`r.gals * 1.1`), and the caption names the room ("1 of N" when
    several rooms exist) and says opening positions and widths are not drawn
    because the calculator collects counts, not locations. Openings are drawn
    as a proportional area, never as placed spans.
  - States: hidden with empty markup and caption when no room exists, when a
    room is invalid, or while the results show "—" (the figure is called
    with `null` on that path). Openings larger than the gross wall area
    clamp the net to 0 and the coral bar to full width instead of showing a
    negative or impossible proportion; blank door or window counts are 0, as
    in the calculator itself.
  - Accessibility: `role="img"` with one `<title>` and one `<desc>`
    referenced by `aria-labelledby`; one `<figcaption>`; each segment and
    opening is named in text, so colour is never the only cue. Entities are
    numeric (`&#215;`, `&#8776;`) so the generated markup is XML-valid as
    well as HTML-valid.
  - Style: inline SVG, viewBox `0 0 320 428`, `width:100%;max-width:520px`,
    system font, yellow measurements, coral openings, 1–1.6 px strokes. No
    gradients, shadows, filters, images or external references.
  - Verified: a temp Node harness (stub DOM) ran the page's own script and
    passed 34 checks at the default room (12 × 10 × 9, 1 door, 2 windows →
    44 ft perimeter, 396 gross, 50 openings, 346 net, 1.90 gal), a live edit
    to 14 × 12 (52 ft, 468 gross, 418 net, 2.30 gal), a blank door count
    (30 sq ft deducted, 438 net), the clamped case (1 × 1 × 2 with one door:
    net 0, bar 270 of 270), the invalid case (figure hidden and cleared),
    two rooms ("1 of 2"), the 3-coat / 350 sq ft settings (3.26 gal), and a
    216-state sweep with no NaN, no negative net, and the coral bar always
    between 0 and 270; the gallons line equals the materials table's number.
    A temp Python validator parsed the static `<svg>` and the generated SVG at
    three states as XML (one `<title>`, one `<desc>`, both ids resolve, no
    href/src, finite geometry), confirmed the script/style tag counts are
    unchanged (4 and 3), and proved addition-only: removing the figure
    block, the helper and the two `recalc()` calls leaves the file
    byte-identical to the pre-edit backup (SHA-256 `c3be1cbc…`). The diff
    against the backup is 90 added lines and 0 removed content lines.
    `python scripts/check_counts.py` exit 0 (70 = 55 featured + 15 noindex,
    89 sitemap URLs, 57 cards, 22 guides); `python
    scripts/check_calculator_math.py` exit 0 (398 checks passed, 0 failed).
  - Not checked: no browser was used, so the figure's rendering, mobile
    scaling, Safari/WebKit, zoom, screen-reader announcement and print view
    were not seen. `scripts/verify_site.py` and `scripts/capture_screens.py`
    still need Playwright, which is not installed. The diagram has not been
    visually verified.

- **P3.3** — drywall calculator typography, focus and touch-target pass.
  One file (`drywall-calculator.html`) plus this entry. Page-local CSS and
  three heading tags only; no wording, formula, default, validation, result
  text, canonical, JSON-LD, navigation or analytics changed.
  - Typography: `font-variant-numeric:tabular-nums` on `.result-val` (the
    56 px sheet count), `.bk-v` (breakdown values), and a new
    `.mat-table tbody,.dy9-info table,.mat-cost` rule, so digits keep their
    column width while numbers change. Section titles are real headings now:
    "The Room" and "Materials to Buy" changed from `div.card-title` to
    `h2.card-title`, and "Before you order" from a styled `div` to an `h2`
    with the same inline style. Styles are unchanged, so the look is the
    same; the page now has one `h1` and three more `h2` (13 total), giving
    screen readers a document outline for the first time.
  - Focus: all four existing rules are preserved. Added
    `.mat-btn-primary:focus-visible,.aff-btn:focus-visible` with a 3 px
    white ring at 2 px offset, because the filled yellow primary button and
    the purple affiliate button previously carried the same yellow ring as
    the page accent; white against the dark gap is 17.7:1. Verified
    coverage: the page's only interactive types are `a`, `button`, `input`
    and `select`, each covered by a `:focus-visible` rule; no control is
    clipped by an overflow ancestor and none uses a negative offset.
  - Touch targets: `.aff-btn` grew from about 37 px to 44 px
    (`display:inline-flex;align-items:center;min-height:44px`; same
    padding, same href and rel). `.dy9-info .dy9-rel a` grew from about
    35 px to 44 px the same way (display `inline-block` → `inline-flex`).
    Inputs, selects, `.mat-btn`, and every nav/footer link already had
    `min-height:44px`. Inline links in flowing guide prose (Gypsum
    Association, USG, related tools) are not enlarged: a 44 px box would
    break the paragraph's line rhythm, and WCAG 2.5.8 exempts inline
    links. Recorded, not changed.
  - Responsive: no media query, `@page` or print rule changed; the 680 px
    single-column grids, two-column breakdown, stacked materials table,
    600 px nav/footer wrap and the print sheet remain exactly as before.
    The taller affiliate and related pills still sit inside `flex-wrap`
    containers, so no new overflow was introduced in the authored CSS.
  - Verified: `python scripts/check_counts.py` exit 0 (70 = 55 featured +
    15 noindex, 89 sitemap URLs, 57 cards, 22 guides); `python
    scripts/check_calculator_math.py` exit 0 (398 checks passed, 0 failed).
    A temp Python validator confirmed all four `<style>` blocks are
    brace-balanced; `:focus-visible` exists for `a`, `button`, `input` and
    `select`; the 44 px declarations exist for all five target groups; the
    three tabular rules are present; there is one `h1` and the `h2` count
    is the backup's + 3; no `div.card-title` remains; media queries and
    `@page` are identical to the backup; visible body text is identical
    with styles and scripts stripped; canonical, JSON-LD and analytics
    markers are unchanged. The diff against the backup is exactly 7
    removed and 9 added lines, each one of the edits above.
  - Not checked: no browser was used, so the rendered typography, the
    focus ring at real zoom, 320/360/390 px layouts, keyboard traversal
    order, screen-reader announcement, Safari/WebKit and print output were
    not seen. `scripts/verify_site.py` and `scripts/capture_screens.py`
    still need Playwright, which is not installed.

- **P3.4** — homepage card and category polish. One file (`index.html`)
  plus this entry. CSS-only, apart from one markup line whose only change
  is removing an invalid inline colour declaration. No cards, categories,
  order, labels, text, links, metadata or JavaScript changed.
  - Typography: `.tc-name` 14 → 15 px and `.tc-desc` 12 → 13 px
    (line-height 1.45 → 1.5), so the tool name reads above its
    description; `.tc-cat` (the card's category label) 10 → 11 px. Cards
    grow by a few pixels; nothing was removed or reordered.
  - Invalid CSS removed: `.b-hot` declared `background:#f97316,20`, an
    invalid colour, and the calorie card's icon declared the same pattern
    inline (`#f97316,18`). Both invalid declarations were dropped and the
    existing valid `#f9731620` / `#f9731618` values kept, so the rendered
    colour is unchanged and the stylesheet no longer carries dead code.
  - Keyboard focus: the page had no `:focus-visible` styling at all and the
    search input set `outline:none`, so keyboard focus was only a border
    colour change. Added `a:focus-visible,button:focus-visible` with a 2 px
    yellow ring at 3 px offset, `input:focus-visible` at 2 px offset,
    `.cat-tab:focus-visible` with a 3 px inset ring (the tab strip is a
    horizontal scroll container, so an outer ring would be clipped), and
    `.cta-band a:focus-visible` with a 3 px near-black ring because that
    link sits on the yellow band where a yellow ring would be invisible.
  - Touch targets: `.aff-link` (~32 px), footer links (~19 px) and
    `.hero-links a` (~19 px) now use
    `display:inline-flex;align-items:center;min-height:44px`; the
    affiliate link keeps the same href and rel, and the footer and hero
    links keep the same destinations. Not changed: the fixed 57 px
    header's links and logo (~35 px) — a 44 px target would push the
    header to 68 px and require re-coupling `.cat-bar{top:57px}` and the
    `.tools-wrap`/`.why-section` scroll margins, which is structural, so it
    is documented rather than forced. Already adequate: 13 category tabs
    (~45 px), the share and CTA buttons (~45 px), the search field
    (~56 px), and all 57 cards plus the guide and project cards.
  - Hover: only clickable guide cards (`a.why-card`) gained a border
    transition and a yellow border on hover, matching the existing `.tc`
    and `.project-card` hover; the four non-link `.why-card` tiles were not
    given hover so they do not falsely suggest interactivity.
  - Preserved: 57 cards with identical destinations, names and descriptions
    in order; 12 category sections, 13 tabs, and category counts and titles;
    inline JavaScript byte-identical; canonical, OG/Twitter, JSON-LD,
    analytics, ad code, sitemap and robots untouched; media queries
    unchanged.
  - Verified: `check_counts.py` exit 0 (70 = 55 + 15, 89 URLs, 57 cards,
    22 guides); `check_calculator_math.py` exit 0 (398 passed, 0 failed);
    a temp validator confirmed balanced style blocks, the 57 cards and
    their destinations/names/descriptions in order, 12 sections / 13 tabs /
    counts / titles unchanged, inline scripts byte-identical, protected
    markers unchanged, no `#hex,comma` declaration left, the four focus
    rules and three 44 px rules present, exactly three 44 px declarations,
    media queries unchanged, and a diff of exactly 10 removed and 10 added
    lines.
  - Not checked: no browser was used, so rendered card heights, focus rings
    at real zoom, 320/360/390/768 px layouts, keyboard traversal order,
    screen-reader output, Safari/WebKit and print were not seen. Playwright
    is not installed and was not installed.

- **P3.5** — measured propagation to three more calculators. Three files
  (`mortgage-calculator.html`, `car-payment-calculator.html`,
  `salary-calculator.html`) plus this entry. CSS-only: no markup, text,
  JavaScript, formula, default or validation change.
  - Selection evidence (all 59 calculator-like pages surveyed): the three
    chosen pages share the exact result-card structure (`.result-big`,
    `.result-label`/`.rl`, 56 px money value, `.breakdown`/`.bkd`), the
    same `input,select` rule with `outline:none` and 10/12 padding, and
    the same lone `input:focus{border-color}` treatment. None had any
    `:focus-visible` rule, none set `min-height:44px` and none used
    tabular numerals. Mortgage and car payment also shared the drywall
    affiliate CTA (`.aff-btn`) and related-tools links (`.dy9-rel a`).
    Concrete gap in inputs: 10 px padding over a 14 px/1.5 line box plus
    borders computed to 43 px — just under the 44 px target.
  - Focus: added `a:focus-visible,button:focus-visible` with a 2 px
    yellow ring at 3 px offset and `input:focus-visible,select:focus-visible`
    at 2 px offset on all three pages. Mortgage's amortization-year
    disclosure (`.am-btn`) sits inside `.am-scroll{overflow-x:auto}`, so its
    ring is drawn inset (`outline-offset:-2px`) to avoid clipping.
  - Numeric alignment: `font-variant-numeric:tabular-nums` on
    `.result-val`, `.bk-v` (mortgage, car payment), `.rv` and `.bkv`
    (salary), and the amortization/true-cost `.table` rule, so money
    figures stop shifting as values change. Salary's `.job-total` money
    line was aligned too.
  - Touch targets: `input,select` now `min-height:44px` (43 → 44 px) on all
    three pages; `.aff-btn` (~32 px) and `.dy9-rel a` (~35 px) on mortgage
    and car payment use `display:inline-flex;align-items:center;min-height:44px`
    with identical hrefs/rel values; salary's `.add-job-btn` (~41.5 px) and
    `.rm` remove-job button (fixed 38 px) reach 44 px (`height:auto;
    min-height:44px;min-width:44px`), and its job rows keep the same
    one/two-column grid.
  - Dense schedule exception (documented, not forced): mortgage's
    `.am-btn` is a per-year disclosure inside a 30-row amortization
    table. Growing every row to 44 px would add roughly 780 px, so it was
    raised to the WCAG 2.5.8 24 px floor (`padding:3px 0;min-height:24px`)
    with the inset focus ring; 44 px was judged impractical there.
  - Preserved: input/select/button/form/label counts, every element id,
    every `value` default, inline scripts (formulas, validation, result
    wording) byte-identical, canonical, JSON-LD, analytics and ad markers
    untouched, and all media queries unchanged.
  - Verified: `check_counts.py` exit 0 (70 = 55 + 15, 89 URLs, 57 cards,
    22 guides); `check_calculator_math.py` exit 0 (398/398); temp
    validator passed per page with balanced style blocks, byte-identical
    scripts, identical ids/defaults/metadata/media queries, the focus rules,
    the four 44 px declarations on salary and three each on mortgage/car
    payment, and diffs of exactly 8/8, 7/7 and 7/7 lines.
  - Not checked: no browser was used, so the rings at real zoom, 320/360 px
    layouts, keyboard traversal order, screen-reader output, Safari/WebKit
    and print were not seen. Playwright is not installed and was not
    installed.

- **P3.8** — three presentation corrections found by P3.7 browser QA. Three
  files (`paint-calculator.html`, `mortgage-calculator.html`,
  `car-payment-calculator.html`) plus this entry. No formula, default,
  validation, wording, id, metadata or media query changed.
  - Paint SVG clipping (root cause): `viewBox="0 0 320 428"` was narrower
    than its own content. The "openings deducted: 1 door at 20 sq ft +
    2 windows at 15 sq ft = 50 sq ft" line needs ~351 SVG units at 11 px
    (right edge 387) and the rotated "9 ft" height label sat ~4 units left
    of x=0, so `overflow:hidden` on the SVG clipped both at every width.
    Corrected: viewBox widened to `-8 0 336 462` (8 units each side keeps
    the 160 plan centre, right bound 328 still clears the strip at 306; the
    34 extra height accommodates the wrapped annotation) and the annotation
    is now three 11 px lines — "openings deducted:", the door/window
    breakdown, and "= X sq ft". The deduction bar, net and gallon labels
    moved down 28 px accordingly. No explanatory text was shortened: the
    full sentence stays in `<desc>` and in the figure caption, and the
    no-openings case reads "no doors or windows deducted".
  - Mortgage 320 px overflow (root cause): `.result-val` was a fixed
    56 px, so "$2,255/mo" measured 281 px inside a 204 px box (box right
    296, content right ~339) and grew the document to 339 px — 19 px of
    page-level horizontal scrolling. Corrected with
    `font-size:min(56px,12.5vw)` on that rule only: 40 px at 320
    (content 204 = box), 45 px at 360, 48.75 px at 390, unchanged 56 px
    from 448 px and at 768/1280. The full value, " /mo" suffix and
    `tabular-nums` are unchanged.
  - Car payment 320 px spill (root cause): same fixed 56 px rule made
    "$634/mo" 235 px inside the 204 px box at 320, spilling past the
    result card's inner edge without pushing the page. Same narrow-scoped
    `min(56px,12.5vw)` cap, desktop unchanged.
  - Before (P3.7, reproduced at 320): paint SVG 35..285 with "9 ft" at
    32..46 and the deduction line at 63..337, both outside the SVG box;
    mortgage result box 58..262 (204 px), scrollWidth 281, document
    overflow 19 px; car same box, scrollWidth 235, page overflow 0.
  - After (Chrome 158, 320/360/390/768/1280): document overflow 0 on all
    three pages at every width; paint SVG text outside its box 0 at every
    width; mortgage and car result scrollWidth equals clientWidth (204 at
    320, 244 at 360, 274 at 390, desktop 56 px).
  - Interactions unchanged: paint default 2 gal / 346 sq ft / $90 and second
    configuration (20x15, 8 ft, 2 doors, 3 windows) 3 gal / 475 sq ft /
    $135 match independent arithmetic (`ceil(475*2/400*1.1)=3`); invalid
    input clears the SVG, all four results to em dash and flags 5 inputs
    `aria-invalid="true"`. Mortgage still shows $2,255/mo, P&amp;I $1,863,
    interest $390,622, total $811,622, 30 schedule rows, and the
    amortization disclosure toggles `aria-expanded` true/false with the year
    rows. Car still shows $634/mo normal (loan $32,100), the $12/mo
    fully-taxed zero-down case, and the em-dash paused state for a
    down+trade above price.
  - Keyboard: 12 synthetic Tab stops per page, 0 not `:focus-visible`, 0
    with no outline; inputs/selects 2 px at 1-2 px offset, links/buttons
    3 px at 3 px; mortgage's dense 24 px amortization disclosure keeps
    its 2 px inset ring. Unchanged.
  - Verified: `check_counts.py` exit 0 (70 = 55 + 15, 89 URLs, 57 cards,
    22 guides); `check_calculator_math.py` exit 0 (398/398); temp validator
    confirmed only the 3 intended corrections — paint diff 4 removed / 8
    added lines, mortgage and car 1/1 each, all other inline JS
    byte-identical, ids/defaults/canonical/JSON-LD/analytics/media queries
    unchanged.
  - Evidence outside the repo: `%TEMP%/p38-20261205T053200Z/before/`
    (3 screenshots at 320) and `after/` (15, 3 pages x 5 widths), plus
    `before.json`/`after.json` and per-page logs.
  - Console: only `net::ERR_FAILED` from the deliberately blocked
    pagead2/googletagmanager requests (2 per navigation); 0 page errors.
  - Not checked: screenshots were captured, not visually reviewed; no
    physical keyboard, screen reader, Safari/WebKit, or PDF/print pass (print
    CSS untouched).

- **P3.10** — closes the P3.9 read-only findings. Four pages
  (`paint-calculator.html`, `mortgage-calculator.html`,
  `car-payment-calculator.html`, `guides/how-much-paint-do-i-need.html`)
  plus this entry. No formula, default, copy, canonical, JSON-LD,
  analytics, ad code, sitemap or `noindex` tag changed.
  - Paint duplicate deduction total (P3.9 defect): the P3.8 third line
    repeated `= 50 sq ft` because `openBarText` already ended with the
    total. `openBarText` is now the door/window breakdown only and the
    existing third line supplies `= X sq ft` once. One line changed;
    geometry, title/desc, caption, no-openings branch and all other text
    unchanged. Verified at 320/360/390/768/1280: one `= 50 sq ft` line
    in the default room and one `= 85 sq ft` line in the 20x15, 8 ft,
    2-door, 3-window configuration; 0 SVG text outside the viewBox;
    page overflow 0. Invalid input hides the diagram and shows five em
    dashes; restoring 12 by 10 brings the diagram back.
  - Mortgage labels (P3.9 Level A): six `<label>`s now pair with
    `mPrice`, `mDown`, `mRate`, `mTerm`, `mTax`, `mIns` via `for`/`id`
    (IDs already existed; no duplicates). Chrome's accessibility tree
    reports each control's visible label as its name (uppercase via the
    existing CSS).
  - Mortgage validation: home price must be > $0; down payment must be
    >= $0 and <= home price; rate, tax and insurance must be >= $0.
    Blank down, rate, tax and insurance remain 0 (legitimate for 0%
    down, 0% rate and no escrow); down == price remains valid at a $0
    loan. Negative or impossible values show one visible
    `#mError` (`role="alert"`), set `aria-invalid="true"` and
    `aria-describedby="mError"` on the affected control, replace the
    four result values with em dashes and clear the schedule until
    fixed. Valid default still $2,255/mo, $280,000 principal,
    $390,622 interest, $811,622 total and 30 schedule rows; errors
    clear when corrected. No maximum invented.
  - Car labels (P3.9 Level A): ten `<label>`s now pair with `cPrice`,
    `cDown`, `cTrade`, `cTax`, `cRate`, `cTerm`, `cIns`, `cGas`,
    `cMaint`, `cReg` via `for`/`id`; accessibility tree names match
    the visible labels.
  - Car paused state: the existing over-funded explanation is now
    exposed as a status region (`role="status"`, `aria-live="polite"`)
    only while paused, with `aria-invalid="true"` and
    `aria-describedby="ownResult"` on the down payment and trade-in
    inputs. The attributes are removed when the deal is valid; normal
    true-cost recalculations are not live-announced. Default remains
    $634/mo, $32,100 loan; $0-financed stays valid at $0/mo; over-funded
    remains the paused state.
  - Header/footer targets: `nav a,footer a{display:inline-flex;
    align-items:center;min-height:24px}` added to the guide, mortgage
    and car pages (drywall and paint already had a 44 px height rule).
    At 320/390/1280 every header/footer link is >= 24x24 (min 32x24;
    footer/header widths 32-59), page overflow 0. 44x44 was not applied:
    forcing 44 px widths would reflow the eight-link footer and change
    the sticky header; 24x24 meets WCAG 2.2 AA 2.5.8 without that
    layout change.
  - New P3.10 verification finding (not a P3.9 correction, deferred):
    the paint guide's 12 tabbable links still use Chrome's default
    `outline: auto 1px` with a near-black `outline-color`; the
    paint/mortgage/car pages use the 2 px yellow `:focus-visible` ring.
    Added no focus CSS to the guide because P3.10 only authorised the
    header/footer target-size change there. P3.11 added that guide ring;
    the rest of the guides remain unchecked.
  - Verified: `check_counts.py` exit 0 (70 tools = 55 + 15, 89 URLs,
    57 cards, 22 guides); `check_calculator_math.py` exit 0
    (398 checks passed, 0 failed). P3.10 added no calculator checks.
  - Browser checks (Chrome 158, cached puppeteer-core outside the repo):
    default results match P3.8 at all five widths; paint default 2 gal /
    346 sq ft / $90 and second 3 gal / 475 sq ft / $135; mortgage and
    car result `scrollWidth == clientWidth` (204/244/274/652/784) and
    34 px right clearance; all labels present in the AX tree; target
    sizes and dark states as above. Console: 0 page errors; only the
    deliberately blocked ad/gtag requests.
  - Evidence outside the repo: `%TEMP%/p310/` with `verify.json`,
    `verify.log`, `edges.json`, eight small screenshots (paint default,
    second, invalid; mortgage top, error; car top, paused; guide top);
    the full-page shots exceed 8192 px per side and were not attached.
  - Not checked: no real screen reader, physical keyboard, touch,
    Safari/WebKit, Firefox, PDF/print; no `capture_screens.py` or
    Playwright install; focus probe is synthetic Tab only; the guide
    focus indicator was addressed in P3.11, while the rest of the guides
    remain unvalidated/deferred.

- **P3.10A** — completes the car-payment validation follow-up left by
  P3.10. One page plus this entry.
  - Rules: `cPrice` must be >0; blank, `0` and negative show "Enter a
    vehicle price greater than $0." `cDown`, `cTrade`, `cTax`, `cRate`,
    `cIns`, `cGas`, `cMaint` and `cReg` must be >=0; blanks remain 0 for
    every money field except price, so 0% down and no trade-in stay
    legitimate. Negative trade-in is rejected: the visible copy says the
    down payment and trade-in both reduce what is financed, and the page
    has no negative-equity explanation; supporting a roll-in would be a
    separate product decision. No maximum was invented.
  - One `#carError` (`role="alert"`) was added under Car Loan Details.
    Invalid controls get `aria-invalid="true"` and
    `aria-describedby="carError"`; the payment, loan, interest and total
    become em dashes, `ownResult` pauses, and all clear when corrected.
    The existing over-funded paused state keeps its `role="status"` and
    `aria-live="polite"` plus `ownResult` on `cDown`/`cTrade`; it is not
    treated as an error. The insurance, gas, maintenance and registration
    `oninput` handlers now call `calcCar()` so those cost fields are
    validated too.
  - Verified synthetically in Chrome 158 with cached `puppeteer-core`:
    **188 checks at 320/360/390/768/1280**, 0 failures, 0 page errors,
    no unblocked console errors; only deliberately blocked ad/gtag
    requests. Covers default `$634/mo`, `$32,100` loan, `$5,946`
    interest, `$43,046` total; two zero-financed cases at `$0/mo`;
    over-funded pause; nine negative fields plus blank/zero price and
    recovery; uppercase AX names, invalid associations, `role="alert"`,
    status role, 24x24 header/footer targets, focus ring and zero page
    overflow. Default, error and over-funded 390 px element screenshots
    were reviewed.
  - `check_counts.py` and `check_calculator_math.py` exit 0 (70 tools,
    89 URLs, 57 cards, 22 guides; 398 math checks, 0 failed). P3.10A
    added no calculator-math checks.
  - Backups outside the repo:
    `%TEMP%/p310a/pre-edit-20261205T080000Z/` (pre-edit car and
    ROADMAP). Before hashes: car `c6f06e60…6c9a9698`, ROADMAP
    `f6350a78…37ef53d`. After: car `4ac67f68…477a8c`; ROADMAP recorded
    on completion.
  - Not checked: real screen reader, physical keyboard/touch,
    Safari/WebKit, Firefox, PDF/print; full-page screenshots exceeded
    the attachment limit, so only 390 px element screenshots were
    inspected.

- **P3.11** — adds the missing focus indicator to
  `guides/how-much-paint-do-i-need.html`; one page plus this entry.
  - One CSS line, `a:focus-visible{outline:2px solid
    var(--yellow);outline-offset:3px}`, gives the guide the same yellow
    2 px ring already used by the paint, mortgage and car calculators.
    It applies to the guide's own links only, leaves pointer clicks
    alone (`:focus-visible`), and does not change link colour, size,
    layout, navigation, content, SVG or the existing header/footer
    target-size rule.
  - Verified synthetically in Chrome 158 with cached `puppeteer-core` at
    320, 390, 768 and 1280 px: 15 focusable links per width, 60 Tab
    stops, every one reached by real keyboard Tab. Each got a solid 2 px
    `rgb(255, 229, 0)` ring with a 3 px offset; every ring was inside
    the viewport, with no clipping ancestor and no sticky-nav overlap.
    `386 checks passed, 0 failed`. Page overflow was 0 before and after
    at every width. A 390 px mouse click focused a prose link with
    `:focus-visible` false and `outline-style: none`. Default, error-free
    page errors: 0; unblocked console errors: 0; only deliberately
    blocked ad/gtag requests. The 390 px focused screenshot was
    reviewed.
  - `check_counts.py` and `check_calculator_math.py` exit 0 (70 tools,
    89 URLs, 57 cards, 22 guides; 398 math checks, 0 failed). P3.11 added
    no calculator checks and changed no calculator page.
  - Backups outside the repo:
    `%TEMP%/p311/pre-edit-20261205T090000Z/` (guide and ROADMAP).
    Before hashes: guide `cb2f5b8b…47bff4ee`, ROADMAP
    `ebf21fd2…ad8a9fe1`. After: guide `c9766ea7…844edca2`; ROADMAP
    recorded on completion. The backup-vs-current guide diff is exactly
    one inserted CSS line; the diff against HEAD also contains earlier
    P2.15/P3.10 guide changes and their CRLF whitespace, not P3.11.
  - Not checked: real screen reader, physical keyboard/touch,
    Safari/WebKit, Firefox, PDF/print; no before/after layout geometry
    diff (the only change is a non-layout outline), so screenshots and
    overflow checks are the layout evidence. Only the 390 px focused
    screenshot was visually inspected; 320/768/1280 were checked
    geometrically, not visually.

## Recorded as complete, report unavailable

- **P3.32** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.33** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.34** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.35** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.36** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.37** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.38** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.39** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.40** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

- **P3.41** — Completed per the P3.43 checkpoint; its detailed phase report
  is unavailable, so no result or test outcome is asserted here.

## Implemented, not fully re-verified

- Tool and guide pages shipped before P2.8: present and working in the
  P2.8–P2.9 browser runs, not re-audited in P2.11.
- P2.7 search label/live regions/contrast and P2.8 fixes: markers present in
  the tree; only the items listed under Verified above were re-tested.
- Remaining P2.8 items: single-letter search announcement and real
  screen-reader behavior. Minor, deferred (no screen reader available).

- **P2.17** — muted-text contrast corrections, colour values only (no
  formula, markup, copy, metadata, sitemap, layout or typography change).
  **524 replacements in 106 files**: `#666` → `#9a9a9a` (458, incl. 310
  inline footer/link styles), `#666666` → `#9a9a9a` (3), `#777` → `#9a9a9a`
  (14), `#555` → `#9a9a9a` (15, incl. 3 JS-generated `style='…'` rows),
  `#444` → `#9a9a9a` (27 breadcrumb `/` separators), `#444` → `#8a8a8a`
  (4 dismiss/empty-state rules), `--muted` #666/#666666 on 71 pages (93
  declarations), PartScout `--dim #5f6b7c → #93a0b3` (1), invoice coral
  `.step-num`/`.btn-r` ink `#fff → #0a0a0a` (2). Measured after: #9a9a9a =
  7.04 on `#0a0a0a`, 6.55 on `#141414`; #8a8a8a = 5.73 / 5.34; #93a0b3 =
  7.48 on `#070a0f`, 7.15 on `#0b1119`; coral ink 6.05.
  Deliberately unchanged: `#888` (7 pages), `#a3a3a3` (index), PartScout
  `#8b97a8`, `.tc-arr` #444 decorative arrow, tire-size white comparison
  table `#444!important`, `.doc` white preview (passes), gradients, winner
  badge, hover/focus/disabled states, borders. Verified: `check_counts.py`
  exit 0, metadata 105/105 and 99/99, canonical 106, noindex 16, sitemap
  89, 0 structural diffs, 0 unexpected edits against the backup.

- **P2.18** — PartScout `.fineprint` contrast fix, colour value only. One
  selector, one page: `.fineprint` `#657182 → #93a0b3` in `partscout.html`
  (11.5 px disclosure under the partner grid; transparent section over the
  page body). Before **4.00:1** on `#070a0f` and **3.82:1** on the
  `#0b1119` panel; after **7.48:1** / **7.15:1** (**7.51:1** on
  `#060910`). It now matches the page's existing accessible `--dim`;
  layout, copy and the other palette values (`--muted #8b97a8`,
  `--body #b7c2d0`, `--dim #93a0b3`) are unchanged.
  Placeholder investigation (read-only): only `index.html` declares
  `::placeholder` (`#a3a3a3` on `#141414` = **7.30:1**); 69 pages carry
  inputs/textareas with browser-default placeholders over `#111` (60
  pages), `var(--black)` = `#0a0a0a` (10) and `#141414` (1). One explicit
  `#a3a3a3` would pass on all three (**7.49 / 7.85 / 7.30**), but UA
  defaults cannot be verified without rendering, so nothing was changed.
  Verified: token-sequence diff = exactly one substitution, 0 other edits;
  `check_counts.py` exit 0; metadata 105/105 and 99/99; canonical 106;
  noindex 16; sitemap 89; 0 structural diffs.

## Blocked — awaiting owner approval

- **AdSense review / publishing hold**: no commit, push, deploy, publish,
  indexing request, or external submission until the owner lifts it.
- **Page-specific social cards**: all 105 non-404 pages share one
  `og-image.png`, so a Mortgage Calculator or guide link previews the same
  generic card. Per-tool/per-guide cards need new images (design work, no
  code-only path); PartScout also has no card of its own.
- **Full Twitter block on 6 hub pages**: `car-tools`, `home-tools`,
  `kitchen-tools`, `money-tools`, `editorial` and `disclaimer` carry the OG
  image, alt and dimensions but no `twitter:*` tags; X falls back to the OG
  tags. Adding `twitter:card`/title/description is a P2.16 option.
- **Muted-text contrast (measured in P2.16)**: `--muted:#666` is on **93
  pages**, and `#666` text appears on **104 pages**: **3.45:1** on
  `#0a0a0a`, **3.21:1** on `#141414`. A CSS change, so it needs Stage C
  and owner approval.
- **Search Console plan**: `qa-p26/url-inspections.txt` is a manual 11-day
  plan, deferred by the publishing hold; the 15 `noindex` tools are never to
  be inspected or submitted.

## Confirmed inconsistencies (evidence, not guesses)

1. The "70 free tools" vs 56 mismatch was a checker bug, not a page bug: the
   claim counts all 70 tool pages (55 featured + 15 `noindex`), while the
   homepage counts featured only (55 tools + 2 support links, search counter,
   `All (55 tools + 2 links)`). `check_counts.py` now checks both sets
   separately and exits 0.
2. `partscout.html` is classified as a product page, not a 56th tool, and is
   kept out of the sitemap through an explicit `DEVELOPMENT_NOINDEX` constant
   instead of being reported as an error. Its owner-approved `noindex, follow`
   policy is recorded in P3.30.
3. `check_counts.py` no longer expects the old "N free tools" homepage copy or
   `All (55)`; it reads the current "featured" labels and the section counts.
4. `scripts/verify_site.py` still cannot run here (`ModuleNotFoundError:
   playwright`, not installed, not installed by this phase). Its stale
   assumptions are updated: 35 screenshots, both real lastmod dates
   (`2026-11-09` ×19, `2026-11-26` ×70), site/`404`/product pages excluded
   from the tool list, and `partscout.html` skipped in the sitemap check.
5. P2.8 minor: a single-letter search announces all 55 results; real
   screen-reader verification is unavailable (low value, optional).
6. EV vs gas (resolved in P2.25 and P2.26): a blank home price was read
   as `$0/kWh` and printed a fabricated saving and payback. P2.25 validates
   the home price and the public price whenever the public share is above 0;
   P2.26 also validates blank/zero/negative miles, a blank/zero/negative gas
   price, a blank/zero/negative kWh per 100 miles and the share, requires a
   price only for the charging source in use, and disables the home price
   while free charging is ticked. Nothing in this list is still open.

## Audited, not implemented

- P2.10 layout alternatives A/B/C1/C2: audited, recommendation is to keep the
  current design. No file changed.
- QA-tool alignment with the current site model: see P2.12 below.
- **P2.16** — read-only design-system and contrast audit; no source file
  changed. Ratios computed with the WCAG 2.2 sRGB formula over every CSS
  rule in all 106 pages (print-only rules, gradient-backed rules and
  interaction states excluded from the static pass):
  - `--muted` is `#666` on **93 pages** (90 `#666` + 3 `#666666`), `#888` on
    7, `#9a9a9a` on 4, `#a3a3a3` on 1 (`index.html`), `#8b97a8` on 1
    (`partscout.html`).
  - `#666` text is **3.45:1** on `#0a0a0a` and **3.21:1** on `#141414`:
    below AA 4.5 for normal text, yet used for small text (`label` 11 px
    uppercase, `th`, `.rl`, `.rs`, `.bkl`, footer 12–13 px). **104 pages**
    use `#666` text; 81 use it through `var(--muted)`.
  - `#777` **4.42:1**, `#64748b` **4.16**, `#555` **2.66** (`.game-note`),
    `#444` **2.03** (`.remove-btn`, `.rm-btn`, empty `.output`/`.result`,
    5 pages), `#475569` **2.43**, white on coral **3.27**.
  - PartScout `--dim #5f6b7c` **3.66** on `#070a0f` / **3.50** on `#0b1119`
    at 9.5–11.5 px; `#657182` **3.88**; its `--muted #8b97a8` **6.69** and
    body **10.99** pass.
  - Ruled out as false positives by context: `#0f172a` sits on the white
    document preview (`#fff`), `.winner-badge` is black on `--green`, and
    PartScout's `.cta` is a yellow gradient (7.74–11.44:1). Disabled text
    (opacity 0.42/0.45 → 3.94/4.36) is exempt under WCAG 1.4.3.
  - Inconsistent: three muted values; 10+ radii (7–20 px plus pills); four
    H1 scales (28–48 tools, 26–46 some tools/guides, 34–70 index, 36–68
    PartScout); body 15 px on calculators/guides vs 16 px on index and
    PartScout; max widths 860/1120/1200; focus is an `outline` on 8 pages
    but only a border colour on 59.
  - Recommendation: one token `--muted:#666 → #9a9a9a` (7.04 on `#0a0a0a`,
    6.55 on `#141414`) plus the literal `#666`/`#777` rules, `#555`, `#444`
    and PartScout's `--dim`; CSS-only, needs Stage C and owner approval.
  - **P2.22 clarification (2026-12-04):** the "outline on 8 pages but only
    a border colour on 59" figures above are the P2.16 phase sample; whether
    they were a census under a different selector definition cannot be
    established from the tree, so they are kept as historical measurements,
    not current counts. P2.21 measured differently and the two are not
    directly comparable: 5 pages author an `outline:2px` rule, 6 files
    mention `:focus-visible` (one is a JavaScript listener), and 73 pages
    have `:focus{…border-color…}` rules. Re-measured read-only in P2.22:
    the same 5 / 6 / 73.
- **P2.19** — browser-verified placeholder audit; read-only for the site (no
  page, CSS, metadata or config file changed). Chrome **158.0.8127.89** and Edge **158.0.4370.45** paint the
  UA placeholder as `rgb(117,117,117)` on the dark inputs: **4.10:1** on
  `#111` (17,17,17) and **4.30:1** on `#0a0a0a` (10,10,10) — below AA.
  Screenshot pixels confirm `(117,117,117)` = 4.10, not just the computed
  value. Firefox **161.0.1** paints white at 0.54 alpha, composited
  `rgb(143,143,143)` → **5.83:1** on `#111`, **5.86:1** on `#0a0a0a`;
  painted `(142,142,142)` = 5.76. The one explicit rule (`index.html`
  search field, `#a3a3a3`) is **7.30:1** in all three browsers, unchanged
  on focus. Controls measured: invoice/proposal/bio-generator/resume/qr
  inputs and textareas, gpa and unit-price text fields, salary, debt;
  number/currency fields hold values (no placeholder rendered). 24 pages
  carry placeholder attributes (20 with inputs + 4 textarea-only:
  case-converter, readability-checker, typing-speed-test, word-counter); Safari is unavailable on Windows, Edge's
  normal launch failed (headless debug-port connect worked), and the
  search-field pixel sample is unreliable because of subpixel antialiasing.
  One explicit `#a3a3a3` rule would pass every measured background
  (`#111` 7.49, `#0a0a0a` 7.85, `#141414` 7.30): recommendation below.

## Outstanding blocked checks (no next phase proposed)

P2.22 completed the P2.16–P2.21 documentation reconciliation and proposes
no further implementation phase. P2.20 closed the Chrome/Edge/Firefox
placeholder failure; Safari/WebKit is still unverified. What remains:

- **A. Safari/WebKit check (blocked).** No macOS or WebKit runtime exists
  on this Windows machine. Run the same computed check (placeholder
  `rgb(163,163,163)`, opacity 1, focused and unfocused) on an Apple device
  before calling the fix fully cross-browser.
- **B. Edge launch quirk (recorded).** Direct `puppeteer.launch` of
  `msedge.exe` fails; start it headless with
  `--remote-debugging-port` and use `puppeteer.connect`.
- **C. Remaining findings (outside placeholder scope).** Disabled opacity
  0.42/0.45 on 4 pages (exempt); 14 `border-color` hover values (non-text);
  `.tc-arr` decorative arrow and tire-size white table `#444!important`.

No page count or indexation change; `check_counts.py` must exit 0; back up
every edited file; never regenerate `img/screens/*.webp` or `og-image.png`.

Not in scope: typography, spacing, radii, navigation, focus or template
work, calculator formulas, affiliate copy, analytics, ads, indexation,
screenshots, ad code, or Freebuff templates.

