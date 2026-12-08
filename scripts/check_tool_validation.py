#!/usr/bin/env python3
"""Regression checks for the P3.67-P3.68 tool-validation fixes.

Run from the project root:

    python scripts/check_tool_validation.py

The defects under test are arithmetic and DOM behaviour, so the script
extracts the real functions from the pages and runs them in Node with a
small DOM stub. Node is already used by scripts/check_calculator_math.py;
nothing is installed.

Covered:
  1. percentage-calculator.html — dividing by a zero total, or taking a
     percentage change from a zero starting value, used to print a
     fabricated percentage (30 / 0 read as 3,000%). It now shows an em
     dash and a specific message.
  2. race-pace-calculator.html — a blank distance was read as 1 mile, so
     a time with no distance produced a pace for a mile. A blank or zero
     distance is now rejected with its own message.
  3. discount-calculator.html — a discount over 100% or a negative
     price/tax produced a negative final price. Those inputs now stop the
     result with a message.
  4. invoice.html / proposal.html — a quantity of 0 was coerced to 1, so
     a zero line still charged one unit. Zero is now preserved, blank
     reads as zero, and each generated line control has an aria-label.

Also checks the static fixes: the contact page no longer claims nothing
is sent anywhere while two tools send input, the disclaimer has one
Editorial link, three long meta descriptions are within 160 characters,
the generated row controls carry aria-labels, the twelve guides gained
related-guide links, and the homepage empty-search state offers categories.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

FAILURES = []
PASSES = []


def check(label, condition, detail=""):
    if condition:
        PASSES.append(label)
    else:
        FAILURES.append(label + (": " + detail if detail else ""))


def read(path):
    return open(path, encoding="utf-8", errors="replace").read()


def function(page, name):
    src = read(page)
    m = re.search(r"function\s+" + re.escape(name) + r"\s*\([^)]*\)\s*\{", src)
    if not m:
        raise SystemExit("missing function %s in %s" % (name, page))
    i = src.index("{", m.start())
    depth = 0
    for k in range(i, len(src)):
        if src[k] == "{":
            depth += 1
        elif src[k] == "}":
            depth -= 1
            if depth == 0:
                return src[m.start():k + 1]
    raise SystemExit("unbalanced function %s in %s" % (name, page))


JS = r"""
const out = {};

out.percentage = (function(){
  const els = {};
  function el(id){ return els[id] || (els[id] = {value:'', textContent:'', style:{}}); }
  global.document = {getElementById: el};
  %s
  %s
  %s
      function run2(a,b){ el('p2a').value=String(a); el('p2b').value=String(b); calc2();
    return {r: el('res2').textContent, s: el('res2b').textContent}; }
  function run4(a,b){ el('p4a').value=String(a); el('p4b').value=String(b); calc4();
    return {sub: el('res4sub').textContent, add: el('res4add').textContent}; }
  function run3(a,b){ el('p3a').value=String(a); el('p3b').value=String(b); calc3();
    return {r: el('res3').textContent, s: el('res3b').textContent, color: el('res3').style.color}; }
  return {
    normal: run2(30,200), zeroTotal: run2(30,0), blankTotal: run2(30,''),
    change: run3(80,100), zeroStart: run3(0,100), blankStart: run3('',100),
    removeMoreThanAll: run4(100,150)
  };
})();

out.race = (function(){
  const els = {};
  function el(id){ return els[id] || (els[id] = {value:'', textContent:'', innerHTML:''}); }
  global.document = {getElementById: el};
  %s
  %s
  function run(d,h,m,s){ el('distance').value=String(d); el('hours').value=String(h);
    el('minutes').value=String(m); el('seconds').value=String(s); calc();
    return {pace: el('paceVal').textContent, sub: el('paceSub').textContent,
            rows: el('splitTable').innerHTML}; }
  return {blankDistance: run('',0,25,0), zeroDistance: run(0,0,25,0),
          noTime: run(3.10686,0,0,0), valid: run(3.10686,0,25,0)};
})();

out.discount = (function(){
  const els = {};
  function el(id){ return els[id] || (els[id] = {value:'', textContent:''}); }
  global.__rows = [];
  global.document = {
    getElementById: el,
    querySelectorAll: function(){ return global.__rows; }
  };
  %s
  %s
  function run(price,tax,discounts){
    el('price').value=String(price); el('taxRate').value=String(tax);
    global.__rows = discounts.map(function(v){ return {value:String(v)}; });
    calc();
    return {final: el('finalVal').textContent, sub: el('finalSub').textContent,
            save: el('saveVal').textContent, eff: el('effVal').textContent};
  }
  return {plain: run(100,0,[20,10]), taxed: run(100,10,[20,10]), zeroDiscount: run(100,0,[0]),
          overHundred: run(100,0,[101]), negativeDiscount: run(100,0,[-5]),
          negativePrice: run(-5,0,[20]), negativeTax: run(100,-1,[])};
})();

out.invoice = (function(){
  let html='';
  global.document = {getElementById: function(){
    return {set innerHTML(v){html=v;}, get innerHTML(){return html;}};}};
  var lines = [{desc:'Zero line', qty:0, rate:10}];
  %s
  %s
  %s
  renderLines();
  return {html: html};
})();

out.proposal = (function(){
  let html='';
  global.document = {getElementById: function(){
    return {set innerHTML(v){html=v;}, get innerHTML(){return html;}};}};
  var lines = [{desc:'Zero line', qty:0, rate:10}];
  %s
  %s
  %s
  renderLines();
  return {html: html};
})();

console.log(JSON.stringify(out));
"""


GAS_JS = r"""
const out = {};
out.gas = (function(){
  const els = {};
  function el(id){ return els[id] || (els[id] = {value:'', textContent:'', checked:false}); }
  global.document = {getElementById: el};
  %s
  %s
  function run(miles,price,a,b){
    el('gMiles').value=String(miles); el('gPrice').value=String(price);
    el('gMPG').value=String(a); el('gMPG2').value=String(b); calcGas();
    return {result: el('gResult').textContent, annual: el('gAnnual').textContent,
            gallons: el('gGallons').textContent, perMile: el('gPerMile').textContent,
            sub: el('gSub').textContent};
  }
  return {blank: run(1200,3.5,'',42), zero: run(1200,3.5,0,42),
          negative: run(-1,3.5,28,42), valid: run(1200,3.5,28,42)};
})();
out.road = (function(){
  const els = {};
  function el(id){ return els[id] || (els[id] = {value:'', textContent:'', checked:false}); }
  global.document = {getElementById: el};
  %s
  %s
  %s
  function run(dist,mpg,gas,tolls,nights,rate,other,people,round){
    el('dist').value=String(dist); el('mpg').value=String(mpg); el('gas').value=String(gas);
    el('round').checked=!!round; el('tolls').value=String(tolls); el('nights').value=String(nights);
    el('rate').value=String(rate); el('other').value=String(other); el('people').value=String(people);
    calc();
    return {total: el('totalVal').textContent, sub: el('totalSub').textContent,
            fuel: el('fuelVal').textContent};
  }
  return {blank: run(350,'',3.5,0,2,120,150,2,true),
          zero: run(350,0,3.5,0,2,120,150,2,true),
          negative: run(350,28,-1,0,2,120,150,2,true),
          valid: run(350,28,3.5,0,2,120,150,2,true)};
})();
console.log(JSON.stringify(out));
"""


def run_gas_harness():
    js = GAS_JS % (
        function("gas-calculator.html", "fmt"),
        function("gas-calculator.html", "calcGas"),
        function("road-trip-cost-calculator.html", "num"),
        function("road-trip-cost-calculator.html", "money"),
        function("road-trip-cost-calculator.html", "calc"),
    )
    handle, path = tempfile.mkstemp(prefix="dy9-fuel-", suffix=".js")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(js)
        proc = subprocess.run(["node", path], capture_output=True, text=True,
                              encoding="utf-8")
        if proc.returncode != 0:
            print("CANNOT RUN: fuel harness failed")
            print(proc.stderr.strip())
            sys.exit(2)
        return json.loads(proc.stdout)
    finally:
        os.remove(path)


def run_harness():
    js = JS % (
        function("percentage-calculator.html", "calc2"),
        function("percentage-calculator.html", "calc3"),
        function("percentage-calculator.html", "calc4"),
        function("race-pace-calculator.html", "fmtTime"),
        function("race-pace-calculator.html", "calc"),
        function("discount-calculator.html", "fmt"),
        function("discount-calculator.html", "calc"),
        function("invoice.html", "esc"),
        function("invoice.html", "lineAmount"),
        function("invoice.html", "renderLines"),
        function("proposal.html", "esc"),
        function("proposal.html", "lineAmount"),
        function("proposal.html", "renderLines"),
    )
    handle, path = tempfile.mkstemp(prefix="dy9-validation-", suffix=".js")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(js)
        proc = subprocess.run(["node", path], capture_output=True, text=True,
                              encoding="utf-8")
        if proc.returncode != 0:
            print("CANNOT RUN: Node harness failed")
            print(proc.stderr.strip())
            sys.exit(2)
        return json.loads(proc.stdout)
    finally:
        os.remove(path)


def num(text):
    return float(text.replace("$", "").replace(",", ""))



TAX_JS = r"""
const out = {};
%s
out.tax = {
  worked: estimate(72000,0,'single',0,0,false),
  spouse: estimate(72000,0,'mfj',0,150000,false),
  ownWages: estimate(72000,0,'single',150000,0,false),
  addl: estimate(300000,0,'single',0,0,false),
  mfjAddl: estimate(100000,0,'mfj',0,200000,false),
  qbi: estimate(72000,0,'single',0,0,true)
};
console.log(JSON.stringify(out));
"""


def run_tax_harness():
    src = read("freelance-tax-estimator.html")
    prelude = src[src.index("var STD="):src.index("function calc()")]
    js = TAX_JS % prelude
    handle, path = tempfile.mkstemp(prefix="dy9-tax-", suffix=".js")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(js)
        proc = subprocess.run(["node", path], capture_output=True, text=True,
                              encoding="utf-8")
        if proc.returncode != 0:
            print("CANNOT RUN: tax harness failed")
            print(proc.stderr.strip())
            sys.exit(2)
        return json.loads(proc.stdout)
    finally:
        os.remove(path)


data = run_harness()
fuel = run_gas_harness()
tax = run_tax_harness()

# 1. Percentage
p = data["percentage"]
check("percentage: 30 is 15% of 200", p["normal"]["r"] == "15.00%", p["normal"]["r"])
check("percentage: zero total shows an em dash", p["zeroTotal"]["r"] == "\u2014", p["zeroTotal"]["r"])
check("percentage: zero total explains the problem", "zero" in p["zeroTotal"]["s"].lower(), p["zeroTotal"]["s"])
check("percentage: blank total shows an em dash", p["blankTotal"]["r"] == "\u2014", p["blankTotal"]["r"])
check("percentage: 80 to 100 is +25%", p["change"]["r"] == "+25.00%", p["change"]["r"])
check("percentage: zero start shows an em dash", p["zeroStart"]["r"] == "\u2014", p["zeroStart"]["r"])
check("percentage: zero start explains the problem", "non-zero" in p["zeroStart"]["s"].lower(), p["zeroStart"]["s"])
check("percentage: blank start shows an em dash", p["blankStart"]["r"] == "\u2014", p["blankStart"]["r"])
check("percentage: removing more than 100% keeps the negative result", p["removeMoreThanAll"]["sub"] == "-50.00", p["removeMoreThanAll"]["sub"])

# 2. Race pace
r = data["race"]
check("race: blank distance is rejected", r["blankDistance"]["pace"] == "--", r["blankDistance"]["pace"])
check("race: blank distance names the distance", "distance" in r["blankDistance"]["sub"].lower(), r["blankDistance"]["sub"])
check("race: zero distance is rejected", r["zeroDistance"]["pace"] == "--", r["zeroDistance"]["pace"])
check("race: no time keeps the time message", "goal time" in r["noTime"]["sub"].lower(), r["noTime"]["sub"])
check("race: valid 5K returns a pace", r["valid"]["pace"].endswith("/mi") and r["valid"]["pace"] != "--", r["valid"]["pace"])
check("race: valid 5K builds mile splits", "Mile 1" in r["valid"]["rows"], r["valid"]["rows"][:80])

# 3. Discount
d = data["discount"]
check("discount: 20% then 10% on $100 is $72", num(d["plain"]["final"]) == 72.0, d["plain"]["final"])
check("discount: stacked saving is $28", num(d["plain"]["save"]) == 28.0, d["plain"]["save"])
check("discount: effective discount is 28%", d["plain"]["eff"] == "28.0%", d["plain"]["eff"])
check("discount: tax applies after discounts", num(d["taxed"]["final"]) == 79.2, d["taxed"]["final"])
check("discount: 0% is valid", num(d["zeroDiscount"]["final"]) == 100.0, d["zeroDiscount"]["final"])
check("discount: 101% is rejected", d["overHundred"]["final"] == "\u2014", d["overHundred"]["final"])
check("discount: over-100 message is specific", "between 0% and 100%" in d["overHundred"]["sub"], d["overHundred"]["sub"])
check("discount: negative discount is rejected", d["negativeDiscount"]["final"] == "\u2014", d["negativeDiscount"]["final"])
check("discount: negative price is rejected", d["negativePrice"]["final"] == "\u2014", d["negativePrice"]["final"])
check("discount: negative tax is rejected", d["negativeTax"]["final"] == "\u2014", d["negativeTax"]["final"])

# 4. Invoice / proposal quantity
for name in ("invoice", "proposal"):
    html = data[name]["html"]
    check(name + ": zero quantity stays zero", 'value="0"' in html, html[:120])
    check(name + ": zero quantity charges $0.00", "$0.00" in html, html[:200])
    check(name + ": line amount refreshes on edit", "paintAmounts();render()" in html, html[:200])
    check(name + ": line amount has a refresh target", 'id="amt0"' in html, html[:200])
    check(name + ": quantity is no longer floored at 1", 'min="1"' not in html, html[:160])
    check(name + ": line description has an aria-label", 'aria-label="Line 1 description"' in html)
    check(name + ": line quantity has an aria-label", 'aria-label="Line 1 quantity"' in html)
    check(name + ": line rate has an aria-label", 'aria-label="Line 1 rate"' in html)

# 5. Fuel calculators
f = fuel["gas"]
check("gas: blank MPG is rejected", f["blank"]["result"] == "\u2014", f["blank"]["result"])
check("gas: blank MPG names the problem", "MPG" in f["blank"]["sub"], f["blank"]["sub"])
check("gas: zero MPG is rejected", f["zero"]["result"] == "\u2014", f["zero"]["result"])
check("gas: negative miles are rejected", f["negative"]["result"] == "\u2014", f["negative"]["result"])
check("gas: 1,200 miles at 28 MPG is $150/month", f["valid"]["result"] == "$150", f["valid"]["result"])
check("gas: annual cost is $1,800", f["valid"]["annual"] == "$1,800", f["valid"]["annual"])
check("gas: cost per mile is $0.13", f["valid"]["perMile"] == "$0.13", f["valid"]["perMile"])
r = fuel["road"]
check("road trip: blank MPG is rejected", r["blank"]["total"] == "\u2014", r["blank"]["total"])
check("road trip: blank MPG names the problem", "MPG" in r["blank"]["sub"], r["blank"]["sub"])
check("road trip: zero MPG is rejected", r["zero"]["total"] == "\u2014", r["zero"]["total"])
check("road trip: negative gas price is rejected", r["negative"]["total"] == "\u2014", r["negative"]["total"])
check("road trip: 700 miles at 28 MPG totals $478", r["valid"]["total"] == "$478", r["valid"]["total"])
check("road trip: fuel line is $88", r["valid"]["fuel"] == "$88", r["valid"]["fuel"])
check("road trip: per-person share is $239", "$239 per person" in r["valid"]["sub"], r["valid"]["sub"])

# 6. Static trust, SEO, navigation and labels
check("contact: no longer says input is sent nowhere", "sent anywhere" not in read("contact.html"))
check("contact: names the VIN and currency requests", "NHTSA" in read("contact.html") and "currency" in read("contact.html"))
check("disclaimer: one Editorial link in the footer", read("disclaimer.html").count('href="/editorial.html"') == 1)

for page, limit in (("tire-size-calculator.html", 160), ("sleep-calculator.html", 160),
                    ("ev-vs-gas-cost-calculator.html", 160)):
    m = re.search(r'<meta name="description" content="([^"]*)"', read(page))
    ln = len(m.group(1)) if m else 999
    check(page + ": meta description <= 160", ln <= limit, "%d chars" % ln)

for page in ("debt-payoff-planner.html", "gpa-calculator.html", "recipe-cost-calculator.html",
             "salary-calculator.html", "unit-price-comparator.html", "discount-calculator.html"):
    check(page + ": generated controls carry aria-labels", read(page).count("aria-label") >= 2,
          str(read(page).count("aria-label")))

related = 0
for page in sorted(os.listdir("guides")):
    if page.endswith(".html") and "Related guides" in read(os.path.join("guides", page)):
        related += 1
check("at least 12 guides link related guides", related >= 12, str(related))

idx = read("index.html")
check("homepage: empty search offers a category", "No tools match. Try" in idx and "filterCat('finance')" in idx)
check("homepage: category fallback resolves the tab", "btn=btn||document.querySelector" in idx)


# 7. 1099 tax estimator: QBI, spouse wages and Additional Medicare
tx = tax["tax"]
check("tax: $72,000 profit has $10,173 of SE tax", round(tx["worked"]["seTax"]) == 10173, str(tx["worked"]["seTax"]))
check("tax: half SE tax is $5,087", round(tx["worked"]["halfSe"]) == 5087, str(tx["worked"]["halfSe"]))
check("tax: taxable income before QBI is $50,813", round(tx["worked"]["taxable"]) == 50813, str(tx["worked"]["taxable"]))
check("tax: no-QBI federal tax is $5,891", round(tx["worked"]["fedInc"]) == 5891, str(tx["worked"]["fedInc"]))
check("tax: no-QBI total is $16,064", round(tx["worked"]["total"]) == 16064, str(tx["worked"]["total"]))
check("tax: QBI lowers federal tax to $4,630", round(tx["qbi"]["fedInc"]) == 4630, str(tx["qbi"]["fedInc"]))
check("tax: spouse wages do not reduce the Social Security room", round(tx["spouse"]["ss"]) == 8245, str(tx["spouse"]["ss"]))
check("tax: own W-2 wages reduce the Social Security room", round(tx["ownWages"]["ss"]) == 4278, str(tx["ownWages"]["ss"]))
check("tax: Additional Medicare tax is $693 on $300,000", round(tx["addl"]["addl"]) == 693, str(tx["addl"]["addl"]))
check("tax: joint spouse wages count toward the Additional Medicare threshold", round(tx["mfjAddl"]["addl"]) == 381, str(tx["mfjAddl"]["addl"]))

# 8. Privacy, accessibility and fact-check static regressions
privacy = read("privacy.html")
check("privacy: names NHTSA, Frankfurter and cdnjs", all(x in privacy for x in ("NHTSA", "Frankfurter", "cdnjs")))
check("privacy: says analytics and ads load on every page", "load on every page" in privacy)
check("privacy: no broad claim that tool input is never sent", "what you type into them is not sent" not in privacy)
check("privacy: links NHTSA, Frankfurter and Cloudflare policies",
      all(x in privacy for x in ("nhtsa.gov/privacy-policy", "frankfurter.dev/docs", "cloudflare.com/privacypolicy")))

contact = read("contact.html")
check("contact: no contradictory nothing-is-sent claim", "Nothing you type is sent" not in contact)
check("contact: names all three outside services", all(x in contact for x in ("NHTSA", "currency", "QR")))
about = read("about.html")
check("about: scopes local calculation to most tools", "Most calculations run entirely in your browser" in about and "Almost every calculation" not in about)

vin = read("vin-decoder.html")
check("vin: action disclosure links NHTSA privacy", "vinPrivacy" in vin and "nhtsa.gov/privacy-policy" in vin)
check("vin: error is an alert", 'id="vinErr" role="alert"' in vin)
check("vin: result is a polite status region", 'id="resultBox" role="status" aria-live="polite"' in vin)
check("vin: invalid input clears aria-busy", 'result.setAttribute("aria-busy","false");\n    err.style.display="block";' in vin)

currency = read("currency-converter.html")
check("currency: no false no-ads claim", "no ads" not in currency.lower())
check("currency: says the amount stays local", "The amount stays in your browser" in currency)
check("currency: names the base currency request", "selected base currency" in currency and "not the amount" in currency)
check("currency: rate status is announced", 'id="rateDisplay" role="status"' in currency)

qr = read("qr-code-generator.html")
check("qr: no nothing-is-sent-anywhere hero claim", "nothing is sent anywhere" not in qr)
check("qr: no 100% client-side claim", "100% client-side" not in qr)
check("qr: discloses the cdnjs/Cloudflare request", "cdnjs" in qr and "cloudflare.com/privacypolicy" in qr)
check("qr: content-type buttons expose pressed state", 'id="tab-url" aria-pressed="true"' in qr and 'setAttribute("aria-pressed"' in qr)

period = read("period-tracker.html")
check("period: no unscoped no-data-stored claim", "no data stored anywhere" not in period)
check("period: scopes the claim to cycle data", "cycle data is not stored by this site" in period)

for page in ("bio-generator.html", "cold-email.html", "resume-bullets.html",
             "date-difference-calculator.html", "sleep-calculator.html",
             "typing-speed-test.html", "pregnancy-due-date-calculator.html"):
    check(page + ": discrete result has a live region", 'role="status"' in read(page), page)

live_pages = 0
for page in sorted(glob.glob("*.html")):
    if page in ("index.html", "about.html", "contact.html", "privacy.html", "terms.html",
                "disclaimer.html", "404.html", "partscout.html", "money-tools.html"):
        continue
    if re.search(r'aria-live=|role="status"|role="alert"', read(page)):
        live_pages += 1
check("at least 20 tool pages now expose live status or alert regions", live_pages >= 20, str(live_pages))

tax_guide = read("guides/1099-quarterly-taxes.html")
check("1099 guide: half SE tax is $5,087", "<td>$5,087</td>" in tax_guide and "<td>$5,086</td>" not in tax_guide)
check("1099 guide: no 20%-covers-federal claim", "The practical translation is 20% of net profit" not in tax_guide)
check("1099 guide: states the 22.3% effective rate", "22.3%" in tax_guide)
check("1099 guide: explains QBI", "qualified business income (QBI)" in tax_guide)
check("1099 guide: explains Additional Medicare Tax", "Additional Medicare Tax" in tax_guide)
check("1099 guide: lists primary sources", "irs.gov/pub/irs-drop/rp-25-32.pdf" in tax_guide and "ssa.gov/oact/cola/cbb.html" in tax_guide)

roi = read("home-renovation-roi.html")
check("ROI tool: no current-national-average claim", "national average return rates" not in roi)
check("ROI tool: labels its rates as planning factors", "conservative planning factors" in roi)
check("ROI tool: links the 2025 Cost vs. Value table", "jlconline.com/cost-vs-value/2025/national" in roi)
up = read("guides/which-home-upgrades-pay-back.html")
check("upgrade guide: no 91-cents-is-highest claim", "the highest of them still returns 91 cents" not in up)
check("upgrade guide: cites 2025 garage-door return", "267.7%" in up)
check("upgrade guide: explains the five-over-100 result", "five recovered more than their cost" in up)

btu = read("guides/how-many-btus-for-my-room.html")
check("BTU guide: tall-ceiling example rounds to 10,000", "with a tall ceiling and afternoon sun, it is 10,000" in btu)
scale = read("guides/scaling-a-recipe.html")
square_pan = 8 * 8
rect_pan = 9 * 13
depth_ratio = square_pan / rect_pan
check("scaling guide: 8x8 pan is 64 sq in and 9x13 is 117 sq in",
      square_pan == 64 and rect_pan == 117)
check("scaling guide: 9x13 batter is 54.7% as deep as an 8x8",
      abs(depth_ratio - 0.547) < 0.0005 and "54.7%" in scale, "%.4f" % depth_ratio)
check("scaling guide: that is 45.3% shallower",
      abs((1 - depth_ratio) - 0.453) < 0.0005 and "45.3%" in scale, "%.4f" % (1 - depth_ratio))
check("scaling guide: the inverted 43%/57% pan claim is gone",
      "43%" not in scale and "57%" not in scale)
conc = read("guides/concrete-bags-for-a-slab.html")
check("concrete guide: 12-inch auger is about 2.4 cu ft", "about 2.4 cubic feet" in conc)
car = read("guides/reading-a-car-deal.html")
check("car guide: 8% is state plus local, not on top", "combined 6% Pennsylvania rate plus 2% Philadelphia local tax" in car)
pa = read("guides/pennsylvania-paycheck-and-car-tax.html")
check("PA guide: tire fee is per tire", "$1-per-new-tire" in pa)
check("1099 guide: the salary bracket example is right for a single filer",
      "already in the 22% bracket" in tax_guide and "the 12% the salary alone might suggest" not in tax_guide)
check("period: FAQ does not claim nothing is transmitted", "nothing is saved or transmitted" not in period)
pw = read("password-checker.html")
check("password: scopes the no-transmission claim to the password",
      "it is not transmitted over the network" in pw and "nothing is transmitted over the network" not in pw)
casec = read("case-converter.html")
check("case converter: no-send claim scoped to pasted text",
      "Nothing you paste is sent anywhere" in casec and "Nothing is sent anywhere" not in casec)
check("index: names analytics and ads beside the tool services",
      "analytics and ads load site-wide" in read("index.html"))
check("privacy: distinguishes sending data from loading code",
      "send data to, or load code from" in privacy)


print("P3.69 tool validation: %d passed, %d failed" % (len(PASSES), len(FAILURES)))
for f in FAILURES:
    print("  FAIL " + f)
if FAILURES:
    sys.exit(1)
