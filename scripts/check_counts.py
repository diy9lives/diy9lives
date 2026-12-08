#!/usr/bin/env python3
"""Check the numbers that go stale when a tool, guide or page is added or removed.

Run from the project root before every push:

    python scripts/check_counts.py

The site has four different kinds of page, and a count means something
different for each one:

  1. Featured tools: indexable calculators with a homepage card (55).
  2. Hidden tools: `noindex` tools reachable only by direct URL (15).
     Every tool page = featured + hidden (70), which is what the
     "N free tools" claim is talking about.
  3. Product landing pages: `partscout.html` is a real page, not a
     calculator. It is `noindex, follow` while PartScout is under development
     and is deliberately kept out of sitemap.xml.
  4. Site/legal pages, the 404 page, and the 22 guides.

So the script answers:

  1. Does every "N free tools" claim match the number of tool pages (70)?
  2. Do the homepage section labels ("5 tools") match their cards, and does
     every internal homepage card point at a featured tool page?
  3. Is every featured tool linked from the homepage, and is no `noindex`
     tool linked from it?
  4. Do the homepage counters (search, "All (...)") agree with 55 featured?
  5. Does sitemap.xml contain exactly the indexable pages?
  6. Does the guide count sentence on guides.html match the guides folder?
  7. Does every social-image alt text describe the 55 tools drawn on
     og-image.png (and not the 70 internal tool pages)?
  8. Does every page that shares `og-image.png` also describe it and give its
     real 1200x630 size, with `twitter:image` always paired with an alt?
     (`404.html` intentionally has no social preview.)

When you add a featured tool:
  - create the page without <meta name="robots" content="noindex">
  - add a card to index.html inside the right data-cat section
  - bump that section's cat-count, the search placeholder, the search count,
    the "All (...)" tab, and the og:image:alt line on the pages
  - add the URL to sitemap.xml
Then run this script; it names whatever you missed.

The social preview image (og-image.png) has the count drawn into it by hand,
so the script cannot read it: regenerate it when the number changes.
"""

import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# Pages that are neither tools nor products: site pages and the error page.
SITE_PAGES = {
    "index.html", "about.html", "contact.html", "privacy.html", "terms.html",
    "disclaimer.html", "editorial.html", "guides.html", "home-tools.html",
    "money-tools.html", "car-tools.html", "kitchen-tools.html", "tools.html", "404.html",
}

# Product landing pages: real pages, but not calculators or tools.
PRODUCT_PAGES = {"partscout.html"}

# `noindex` development page: PartScout is publicly reachable but kept out
# of search results until launch. Its homepage development link is intentional.
DEVELOPMENT_NOINDEX = {"partscout.html"}

# `noindex` tool pages: reachable by direct URL, never linked from the
# homepage. Adding or removing one is a policy decision, not a page edit.
NOINDEX_TOOLS = {
    "bio-generator.html", "butter-converter.html", "case-converter.html",
    "cold-email.html", "currency-converter.html",
    "gambling-odds-calculator.html", "headline-analyzer.html",
    "one-rep-max-calculator.html", "oven-temperature-converter.html",
    "period-tracker.html", "poker-odds-calculator.html",
    "pregnancy-due-date-calculator.html", "resume-bullets.html",
    "target-heart-rate-calculator.html", "text-diff-checker.html",
}

# Support links on the homepage (bug form, tool request form), not tools.
SUPPORT_LINKS = 2

WORDS = {20: "Twenty", 21: "Twenty-one", 22: "Twenty-two", 23: "Twenty-three",
         24: "Twenty-four", 25: "Twenty-five", 26: "Twenty-six", 27: "Twenty-seven",
         28: "Twenty-eight", 29: "Twenty-nine", 30: "Thirty"}

problems = []
checks = 0


def fail(msg):
    problems.append(msg)


def ok(msg):
    global checks
    checks += 1


def read(path):
    return open(path, encoding="utf-8", errors="ignore").read()


pages = [x.replace(os.sep, "/") for x in sorted(glob.glob("*.html")) + sorted(glob.glob("guides/*.html"))]
noindex = {p for p in pages if re.search(r'name="robots"[^>]*noindex', read(p)[:6000], re.I)}
guides = sorted(p for p in pages if p.startswith("guides/"))
guide_count = len(guides)

# Tools: every root page that is not a site page or a product page.
all_tools = sorted(p for p in pages
                   if "/" not in p and p not in SITE_PAGES and p not in PRODUCT_PAGES)
featured = [t for t in all_tools if t not in noindex]
hidden = [t for t in all_tools if t in noindex]

expected_noindex = NOINDEX_TOOLS | {"404.html"} | DEVELOPMENT_NOINDEX
if noindex != expected_noindex:
    fail("noindex pages changed: unexpected %s, missing %s"
         % (sorted(noindex - expected_noindex), sorted(expected_noindex - noindex)))
else:
    ok("%d noindex pages match the policy list" % len(noindex))

# 1. "N free tools" counts all tool pages (hidden ones included);
#    "N featured free tools" counts the featured ones. Neither may swap.
claims = {"all": {}, "featured": {}}
for p in pages:
    for m in re.finditer(r"(\d+)\s+(featured\s+)?free tools", read(p)):
        claims["featured" if m.group(2) else "all"].setdefault(int(m.group(1)), set()).add(p)
for kind, total in (("all", len(all_tools)), ("featured", len(featured))):
    for n, where in claims[kind].items():
        if n != total:
            sample = ", ".join(sorted(where)[:4])
            fail('"%d %sfree tools" appears in %d files but there are %d %s tools '
                 '(e.g. %s)' % (n, "featured " if kind == "featured" else "",
                                len(where), total, kind, sample))
if claims["all"]:
    ok("free-tool claims match %d tool pages" % len(all_tools))
if claims["featured"]:
    ok("featured claims match %d featured tools" % len(featured))

# og-image.png prints "55 tools", so its alt text must describe that number.
bad_alt = []
for p in pages:
    for m in re.finditer(r'<meta property="og:image:alt" content="([^"]*)"', read(p)):
        n = re.search(r"(\d+)\s+(?:featured\s+)?free tools", m.group(1))
        if n and int(n.group(1)) != len(featured):
            bad_alt.append((p, m.group(1)))
if bad_alt:
    fail("social image alt text claims a count the image does not show: %s" % str(bad_alt[:3]))
else:
    ok("social image alt text agrees with the %d tools drawn on it" % len(featured))

# Every page sharing og-image.png needs a description and its real 1200x630
# size; `twitter:image` is always paired with an alt. 404 is intentionally
# preview-free (noindex error page that is never shared).
missing_social = []
for p in pages:
    t = read(p)
    has_og = 'property="og:image"' in t
    if p == "404.html":
        if has_og or 'property="og:image:alt"' in t:
            missing_social.append((p, "404 should not carry a social image"))
        continue
    if not has_og:
        missing_social.append((p, "no og:image"))
        continue
    for tag in ('og:image:width" content="1200', 'og:image:height" content="630"',
                'property="og:image:alt"'):
        if tag not in t:
            missing_social.append((p, "missing " + tag))
    if 'name="twitter:image"' in t and 'name="twitter:image:alt"' not in t:
        missing_social.append((p, "twitter:image without twitter:image:alt"))
if missing_social:
    fail("incomplete social preview metadata: %s" % str(missing_social[:5]))
else:
    ok("social preview metadata complete on %d pages (404 exempt)" % (len(pages) - 1))

# 2. homepage section labels, cards and card targets
idx = read("index.html")
sections = re.findall(
    r'<div class="cat-section" data-cat="([a-z]+)">(.*?)\n</div>\n</div>', idx, re.S)
section_total = 0
for cat, body in sections:
    cards = len(re.findall(r'class="tc"', body))
    section_total += cards
    label = re.search(r'cat-count">(\d+)', body)
    if label and int(label.group(1)) != cards:
        fail("homepage section '%s' says %s but holds %d cards" % (cat, label.group(1), cards))
    cats = set(re.findall(r'data-cat="([a-z]+)"', body))
    if cats - {cat}:
        fail("card inside '%s' declares data-cat %s" % (cat, cats - {cat}))
ok("homepage sections parsed")

internal_cards = 0
for href in re.findall(r'<a class="tc" href="(/[^"]+)"', idx):
    target = href.lstrip("/").split("#")[0].split("?")[0]
    internal_cards += 1
    if target not in featured:
        fail("homepage card points at %s, which is not a featured tool page" % href)
if internal_cards != len(featured):
    fail("homepage links %d featured tools, but %d are featured"
         % (internal_cards, len(featured)))
else:
    ok("homepage links all %d featured tools" % len(featured))

# 3. every featured tool has a card; no hidden tool has one
for t in featured:
    if 'href="/%s"' % t not in idx:
        fail("%s is featured but has no homepage card" % t)
for t in hidden:
    if 'href="/%s"' % t in idx:
        fail("%s is noindex but is linked from the homepage" % t)

# 4. homepage counters speak about featured tools
search_n = re.search(r'>(\d+) featured tools and (\d+) support links available<', idx)
if search_n and (int(search_n.group(1)), int(search_n.group(2))) != (len(featured), SUPPORT_LINKS):
    fail('search counter says "%s featured tools and %s support links", the site has %d + %d'
         % (search_n.group(1), search_n.group(2), len(featured), SUPPORT_LINKS))
placeholder = re.search(r'placeholder="Search (\d+) featured tools', idx)
if placeholder and int(placeholder.group(1)) != len(featured):
    fail("search placeholder says %s, there are %d featured tools"
         % (placeholder.group(1), len(featured)))
all_tab = re.search(r'All \((\d+) tools \+ (\d+) links\)', idx)
if all_tab and (int(all_tab.group(1)), int(all_tab.group(2))) != (len(featured), SUPPORT_LINKS):
    fail('"All (%s tools + %s links)" does not match %d featured + %d support links'
         % (all_tab.group(1), all_tab.group(2), len(featured), SUPPORT_LINKS))
cards_total = len(re.findall(r'class="tc"', idx))

# 5. sitemap = indexable pages, minus those held out pending owner approval
sitemap = read("sitemap.xml")
locs = re.findall(r"<loc>([^<]+)</loc>", sitemap)
listed = {u.split("diy9lives.com")[-1].lstrip("/") or "index.html" for u in locs}
expected = {p for p in pages if p not in noindex}
for missing in sorted(expected - listed):
    fail("indexable page missing from sitemap: %s" % missing)
for extra in sorted(listed - expected):
    fail("sitemap lists a page that is missing or noindexed: %s" % extra)
if len(locs) != len(listed):
    fail("sitemap has duplicate URLs (%d entries, %d unique)" % (len(locs), len(listed)))
if not (expected - listed) and not (listed - expected):
    ok("sitemap lists exactly the %d indexable pages" % len(expected))

# 6. guides sentence on guides.html
g = read("guides.html")
m = re.search(r"<p class=\"sub\">([A-Za-z-]+) guides", g)
if m:
    expected_word = WORDS.get(guide_count)
    if expected_word and m.group(1) != expected_word:
        fail('guides.html says "%s guides" but there are %d' % (m.group(1), guide_count))
    elif expected_word:
        ok("guides.html says %d guides" % guide_count)
tw = re.search(r'content="([A-Za-z-]+) guides that take', g)
if tw and WORDS.get(guide_count) and tw.group(1) != WORDS[guide_count]:
    fail('guides.html twitter description says "%s guides", there are %d'
         % (tw.group(1), guide_count))

print("tools: %d (%d featured + %d noindex) | product pages: %d | guides: %d "
      "| sitemap URLs: %d | homepage cards: %d"
      % (len(all_tools), len(featured), len(hidden), len(PRODUCT_PAGES), guide_count,
         len(locs), cards_total))
if problems:
    print("\n%d problem(s):" % len(problems))
    for p in problems:
        print("  - " + p)
    print("\nReminder: og-image.png has the tool count drawn into it. Regenerate it if the number changed.")
    sys.exit(1)
print("All counts consistent.")
