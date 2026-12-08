/* DIY9LIVES shared enhancements: sitewide search + debounced result announcements.
   No dependencies, no server. Public tool and guide data only. */
(function () {
  "use strict";
  var DATA = [{"t":"BMI Calculator","u":"/bmi-calculator.html","c":"Health","d":"Calculate your Body Mass Index and see your healthy weight range instantly.","k":"bmi body mass index weight health","p":false},{"t":"Calorie & TDEE Calculator","u":"/calorie-calculator.html","c":"Health","d":"Find your daily calorie needs for weight loss, maintenance, or muscle gain. With macro targets.","k":"calorie tdee calculator weight loss diet nutrition","p":false},{"t":"Macro Split Calculator","u":"/macro-split-calculator.html","c":"Health","d":"Get exact protein, carb, and fat grams for balanced, high-protein, low-carb, or keto diets.","k":"macro split calculator protein carbs fat diet keto","p":false},{"t":"Race Pace Calculator","u":"/race-pace-calculator.html","c":"Health","d":"Pace, finish time, or mile splits for 5K, 10K, half, or full marathon.","k":"race pace calculator 5k 10k marathon splits","p":false},{"t":"Sleep Calculator","u":"/sleep-calculator.html","c":"Health","d":"Bedtimes that end a 90-minute sleep cycle, or the best time to wake up from now.","k":"sleep calculator bedtime wake up sleep cycle tired","p":false},{"t":"Tip Calculator","u":"/tip-calculator.html","c":"Everyday","d":"Calculate tips and split the bill. Adjustable percentage with per-person breakdown.","k":"tip calculator restaurant bill split","p":false},{"t":"Percentage Calculator","u":"/percentage-calculator.html","c":"Everyday","d":"4 types of percentage math solved instantly. What is X% of Y? Percentage change? And more.","k":"percentage calculator math percent change","p":false},{"t":"Age Calculator","u":"/age-calculator.html","c":"Everyday","d":"Your exact age in years, months, days, and hours. Plus days until your next birthday.","k":"age calculator birthday how old years months days","p":false},{"t":"Unit Converter","u":"/unit-converter.html","c":"Everyday","d":"Length, weight, temperature, volume, speed, area — all conversions in one place.","k":"unit converter length weight temperature volume speed","p":false},{"t":"GPA Calculator","u":"/gpa-calculator.html","c":"Everyday","d":"Add your courses and credit hours to calculate weighted or cumulative GPA.","k":"gpa calculator weighted cumulative grade","p":false},{"t":"Date Calculator","u":"/date-difference-calculator.html","c":"Everyday","d":"Days, weeks, months, and business days between dates, or add and subtract time.","k":"date calculator days between dates business days add subtract","p":false},{"t":"Time Zone Converter","u":"/timezone-converter.html","c":"Everyday","d":"See the same moment in cities worldwide, with daylight saving handled.","k":"time zone converter world clock meeting planner","p":false},{"t":"Mortgage Calculator","u":"/mortgage-calculator.html","c":"Finance","d":"Monthly payment, total interest, and full amortization schedule. Includes tax and insurance.","k":"mortgage calculator home loan payment amortization","p":true},{"t":"Personal Loan Calculator","u":"/loan-calculator.html","c":"Finance","d":"Any loan type. See monthly payments and total interest. Compare different term lengths.","k":"loan calculator personal payment interest","p":false},{"t":"Compound Interest Calculator","u":"/compound-interest.html","c":"Finance","d":"See how money grows over time. Year-by-year growth table with monthly contributions.","k":"compound interest calculator savings investment retirement","p":false},{"t":"Salary & Take-Home Pay","u":"/salary-calculator.html","c":"Finance","d":"Calculate your real paycheck after federal taxes, state, Social Security, 401k, and insurance.","k":"salary take home pay calculator taxes paycheck income","p":true},{"t":"Home Affordability Calculator","u":"/home-affordability-calculator.html","c":"Finance","d":"See the maximum home price you can afford using the standard 28/36 debt-to-income rule.","k":"home affordability calculator how much house can I afford mortgage","p":false},{"t":"Debt Payoff Planner","u":"/debt-payoff-planner.html","c":"Finance","d":"Compare the snowball and avalanche methods to see which pays off your debt faster.","k":"debt payoff planner snowball avalanche calculator","p":false},{"t":"Student Loan Payoff Calculator","u":"/student-loan-calculator.html","c":"Finance","d":"See when you will be debt-free and how much extra payments save you.","k":"student loan payoff calculator debt free date","p":false},{"t":"Retirement Calculator","u":"/retirement-calculator.html","c":"Finance","d":"Project your retirement savings growth, adjusted for inflation, plus estimated monthly income.","k":"retirement calculator savings projection 4 percent rule","p":false},{"t":"Net Worth Calculator","u":"/net-worth-calculator.html","c":"Finance","d":"Add up your assets and liabilities to see your total net worth, privately.","k":"net worth calculator assets liabilities","p":false},{"t":"Proposal Generator","u":"/proposal.html","c":"Freelance","d":"Polished project proposal in 2 minutes. Fill, live preview, download as PDF.","k":"proposal generator freelance client","p":false},{"t":"Invoice Builder","u":"/invoice.html","c":"Freelance","d":"Professional invoices with line items, tax, and due dates. Print or save as PDF.","k":"invoice builder generator freelance","p":false},{"t":"Hourly Rate Calculator","u":"/rate-calculator.html","c":"Freelance","d":"Stop undercharging. Get the exact hourly rate you need to hit your income goals.","k":"hourly rate calculator freelance pricing","p":false},{"t":"Freelance & 1099 Tax Estimator","u":"/freelance-tax-estimator.html","c":"Freelance","d":"See your self-employment tax, federal tax, and what to set aside each quarter.","k":"freelance 1099 tax estimator self employment quarterly","p":false},{"t":"Car Payment Calculator","u":"/car-payment-calculator.html","c":"Cars","d":"Monthly payments, total interest, and true ownership costs including gas and insurance.","k":"car payment calculator auto loan monthly","p":true},{"t":"Gas & MPG Calculator","u":"/gas-calculator.html","c":"Cars","d":"Real monthly fuel cost and how much a more efficient car would save you per year.","k":"gas mpg fuel cost savings calculator","p":false},{"t":"Tire Size Calculator","u":"/tire-size-calculator.html","c":"Cars","d":"Find equivalent tire sizes for any wheel diameter and see the exact speedometer error.","k":"tire size calculator equivalent wheel speedometer","p":false},{"t":"VIN Decoder","u":"/vin-decoder.html","c":"Cars","d":"Decode any 17-character VIN to see the make, model, year, engine, and plant of origin.","k":"vin decoder vehicle identification number lookup","p":false},{"t":"Car Depreciation Calculator","u":"/car-depreciation-calculator.html","c":"Cars","d":"See what a new or used car will be worth 1, 5, or 10 years from now.","k":"car depreciation calculator resale value future worth","p":false},{"t":"Lease vs. Buy Calculator","u":"/lease-vs-buy-calculator.html","c":"Cars","d":"Compares true net cost of leasing vs buying over the same time period.","k":"lease vs buy car calculator should I lease or buy","p":false},{"t":"True Cost of Ownership","u":"/true-cost-of-ownership-calculator.html","c":"Cars","d":"Depreciation, fuel, insurance, maintenance, and interest — combined into one annual number.","k":"true cost of ownership calculator car annual","p":false},{"t":"Out-the-Door Price Calculator","u":"/out-the-door-price-calculator.html","c":"Cars","d":"Real total price with sales tax by state, trade-in credit, and dealer fees included.","k":"out the door price calculator car sales tax fees","p":false},{"t":"EV vs. Gas Cost Calculator","u":"/ev-vs-gas-cost-calculator.html","c":"Cars","d":"Compare yearly fuel costs and see how long an EV's higher price takes to pay back.","k":"ev vs gas cost calculator electric car savings fuel","p":false},{"t":"Road Trip Cost Calculator","u":"/road-trip-cost-calculator.html","c":"Cars","d":"Fuel, tolls, and lodging for the whole drive, plus what each traveler owes.","k":"road trip cost calculator gas tolls hotel split","p":false},{"t":"Home Renovation ROI","u":"/home-renovation-roi.html","c":"Home","d":"Which renovations pay off? Return rates for kitchens, baths, roofs, decks, and 14 more.","k":"home renovation roi return investment remodel","p":false},{"t":"Paint Calculator","u":"/paint-calculator.html","c":"Home","d":"Exact gallons for any room. Multi-room support with automatic shopping list generator.","k":"paint calculator gallons room walls","p":true},{"t":"Drywall Calculator","u":"/drywall-calculator.html","c":"Home","d":"Sheets, joint compound, tape and screws for a room, from its dimensions and the sheet size you can buy.","k":"drywall calculator sheets joint compound tape screws","p":false},{"t":"Solar Panel Savings Calculator","u":"/solar-savings-calculator.html","c":"Home","d":"Estimate system size, cost after incentives, and payback period based on your electric bill.","k":"solar panel savings calculator payback roi","p":true},{"t":"Rent vs. Buy Calculator","u":"/rent-vs-buy-calculator.html","c":"Home","d":"See the true net cost of renting vs buying over time, including opportunity cost.","k":"rent vs buy calculator should I rent or buy a home","p":false},{"t":"Concrete Calculator","u":"/concrete-calculator.html","c":"Home","d":"Cubic yards and bag counts for slabs, patios, footings, and round pads.","k":"concrete calculator cubic yards bags slab patio footing","p":true},{"t":"Mulch, Soil & Gravel Calculator","u":"/mulch-soil-gravel-calculator.html","c":"Home","d":"How many yards, bags, and tons you need for beds, paths, and driveways.","k":"mulch soil gravel calculator cubic yards bags tons garden","p":false},{"t":"Flooring Calculator","u":"/flooring-calculator.html","c":"Home","d":"Add your rooms, pick a layout for waste, and see how many boxes to buy.","k":"flooring calculator boxes square feet waste laminate hardwood tile","p":true},{"t":"AC Size (BTU) Calculator","u":"/btu-calculator.html","c":"Home","d":"Find the right air conditioner BTU rating for your room.","k":"btu calculator ac size air conditioner room cooling","p":false},{"t":"Recipe Scaler","u":"/recipe-scaler.html","c":"Cooking","d":"Scale any recipe up or down to a new serving size, with fractions handled automatically.","k":"recipe scaler converter multiply divide servings","p":false},{"t":"Cooking Measurement Converter","u":"/cooking-measurement-converter.html","c":"Cooking","d":"Convert cups, tablespoons, and grams for real ingredients, each with correct density.","k":"cooking measurement converter cups grams ounces ingredient","p":false},{"t":"Recipe Cost Calculator","u":"/recipe-cost-calculator.html","c":"Cooking","d":"Add ingredient prices and see exactly what a recipe costs per serving.","k":"recipe cost calculator per serving ingredient price","p":false},{"t":"Word & Character Counter","u":"/word-counter.html","c":"Writing","d":"Words, characters, sentences, paragraphs, and reading time — updated live as you type.","k":"word counter character count reading time","p":true},{"t":"Readability Checker","u":"/readability-checker.html","c":"Writing","d":"Get a Flesch Reading Ease score and estimated grade level for any text.","k":"readability checker flesch score grade level","p":false},{"t":"Typing Speed Test","u":"/typing-speed-test.html","c":"Writing","d":"Words per minute and accuracy as you type, with the error-adjusted figure and ranges to compare.","k":"typing speed test wpm words per minute accuracy keyboard","p":false},{"t":"QR Code Generator","u":"/qr-code-generator.html","c":"Utilities","d":"Turn a URL, text or Wi-Fi login into a downloadable PNG, with the print size worked out for you.","k":"qr code generator url wifi menu png download","p":false},{"t":"Password Strength Checker","u":"/password-checker.html","c":"Utilities","d":"How long a password would take to guess, plus a generator. Runs locally; your password is not sent.","k":"password strength checker generator secure random","p":false},{"t":"Discount Calculator","u":"/discount-calculator.html","c":"Shopping","d":"Stack multiple discounts and see the real final price — it's not just addition.","k":"discount calculator stacked sales percent off","p":false},{"t":"Unit Price Comparator","u":"/unit-price-comparator.html","c":"Shopping","d":"Compare price per unit across package sizes to find the actual better deal.","k":"unit price comparator which size cheaper per ounce","p":false},{"t":"Dog & Cat Age Calculator","u":"/pet-age-calculator.html","c":"Pets","d":"Real human-equivalent age using modern non-linear formulas, not the outdated ×7 myth.","k":"dog cat age calculator human years","p":false},{"t":"Pennsylvania paycheck and car tax","u":"/guides/pennsylvania-paycheck-and-car-tax.html","c":"Guides","d":"Why a Pennsylvania paycheck is smaller than the salary suggests, where the local earned income tax line goes, and how 6% state sales tax behaves on a car compared with Philadelphia and Allegheny County. Includes the take-home comparison that shows what a 1% local tax actually costs per month.","k":"guide","p":false},{"t":"How to read a car deal","u":"/guides/reading-a-car-deal.html","c":"Guides","d":"The out-the-door price, the loan term, the trade-in, and the four numbers a dealer quotes that are not the price of the car. Walks through what a longer term really costs, and why the monthly payment is the least informative figure on the contract.","k":"guide","p":false},{"t":"Freelance taxes and what to charge","u":"/guides/freelance-taxes-and-rates.html","c":"Guides","d":"A 1099 year, the self-employment tax that arrives with it, and the quarterly set-aside that keeps April from being a surprise. Then the other direction: the hourly rate that has to cover the tax, the unbilled hours, and the expenses before it pays a salary.","k":"guide","p":false},{"t":"Household money","u":"/guides/household-money.html","c":"Guides","d":"How a mortgage payment, an affordable purchase price, a debt payoff order, and a retirement balance fit into one picture. Shows why the housing number is a ceiling rather than a target, and which debt deserves the extra payment first.","k":"guide","p":false},{"t":"Home project quantities","u":"/guides/home-project-quantities.html","c":"Guides","d":"Paint, concrete, mulch, flooring, and a room air conditioner, with the quantities the calculators produce and the manufacturer's chart they are not. The point of each section is the second trip to the store that the arithmetic prevents.","k":"guide","p":false},{"t":"Solar payback after the federal credit","u":"/guides/solar-payback.html","c":"Guides","d":"Why the incentive box starts at zero, what a payback year does and does not include, and when to stop trusting a bill-based estimate and get a production model for the actual roof. Includes what a lease does to the credit.","k":"guide","p":false},{"t":"How much paint do I need for a room?","u":"/guides/how-much-paint-do-i-need.html","c":"Guides","d":"Wall area rather than floor area, the door and window subtraction, why two coats changes the order, and the pre-1978 lead question that comes first.","k":"guide","p":false},{"t":"How many 80 lb bags of concrete for a slab?","u":"/guides/concrete-bags-for-a-slab.html","c":"Guides","d":"Cubic feet to cubic yards to bags, the 0.60 cubic foot yield per bag, and the point where a delivery truck beats 74 bags.","k":"guide","p":false},{"t":"How much house can I afford on $60,000?","u":"/guides/how-much-house-can-i-afford-on-60k.html","c":"Guides","d":"A $5,000 monthly gross turned into a housing ceiling, then into three purchase prices at different down payments, with tax and insurance inside the payment.","k":"guide","p":false},{"t":"1099 quarterly taxes explained","u":"/guides/1099-quarterly-taxes.html","c":"Guides","d":"The four payment dates, the 15.3% self-employment tax, the safe harbour that stops the penalty, and an $80,000 year split into quarters.","k":"guide","p":false},{"t":"How much mulch do I need?","u":"/guides/how-much-mulch-do-i-need.html","c":"Guides","d":"Bags, cubic feet and bulk yards at two and three inches, plus the depth rules that decide whether the bed benefits or suffers.","k":"guide","p":false},{"t":"How much flooring should I buy?","u":"/guides/how-much-flooring-should-i-buy.html","c":"Guides","d":"Square footage, the waste factor by layout, and how 295 square feet becomes 15 boxes — with the three details that decide whether the last row fits.","k":"guide","p":false},{"t":"Tire size and speedometer error","u":"/guides/tire-size-and-speedometer-error.html","c":"Guides","d":"Reading 205/55R16, working out the diameter by hand, and the exact percentage a different size puts on your speedometer and odometer.","k":"guide","p":false},{"t":"Why your paycheck is smaller than your salary","u":"/guides/why-your-paycheck-is-smaller.html","c":"Guides","d":"Six deductions in the order they come off a $60,000 salary, from the 401(k) line to state tax, with the arithmetic for each one.","k":"guide","p":false},{"t":"Rent vs buy: the break-even year","u":"/guides/rent-vs-buy-break-even-year.html","c":"Guides","d":"Which costs never come back, a worked $300,000 example, and why the honest answer is a range rather than one year.","k":"guide","p":false},{"t":"How many BTUs do I need for my room?","u":"/guides/how-many-btus-for-my-room.html","c":"Guides","d":"The 20 BTU baseline, the ceiling and sun adjustments, and why an oversized unit cools the air but leaves the room damp.","k":"guide","p":false},{"t":"Snowball vs avalanche: which debt first?","u":"/guides/snowball-vs-avalanche.html","c":"Guides","d":"The same three debts run in both orders, and the honest trade between the least total interest and the earliest win.","k":"guide","p":false},{"t":"Scaling a recipe: pans, batches and oven temperature","u":"/guides/scaling-a-recipe.html","c":"Guides","d":"Why a pan is area rather than diameter, which ingredients do not scale linearly, and how depth decides the baking time.","k":"guide","p":false},{"t":"What a 4% withdrawal rate actually assumes","u":"/guides/four-percent-withdrawal-rate.html","c":"Guides","d":"Bengen, the Trinity study, the five assumptions inside the number, and what sequence risk does to a plan that looks safe on paper.","k":"guide","p":false},{"t":"Unit price math at the grocery store","u":"/guides/unit-price-math.html","c":"Guides","d":"One division per package, the conversions that make comparisons fair, and the three cases where the cheapest unit price is the wrong buy.","k":"guide","p":false},{"t":"What a car really costs you per year","u":"/guides/what-a-car-costs-per-year.html","c":"Guides","d":"Depreciation, interest, fuel and insurance on one $34,000 sedan, in dollars per year and per mile, plus where the EV and lease arguments actually break. Every figure comes from the calculators on this site, so you can reproduce it with your own numbers.","k":"guide","p":false},{"t":"Which home upgrades actually pay back","u":"/guides/which-home-upgrades-pay-back.html","c":"Guides","d":"All thirteen projects from the ROI calculator, ranked by return, with typical costs and the net loss in dollars. Why the cheapest visible work beats the kitchen, and where the neighbourhood ceiling sits.","k":"guide","p":false}];
  function norm(s) { return String(s == null ? "" : s).toLowerCase().replace(/\s+/g, " ").trim(); }
  function injectStyle() {
    if (document.getElementById("dy9-enhance-css")) return;
    var css = [
      ".dy9-sr-only{position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important}",
      ".dy9-search-trigger{display:inline-flex;align-items:center;gap:7px;background:#141414;border:1px solid #333;color:#ddd;border-radius:8px;padding:7px 10px;font:inherit;font-size:12px;font-weight:700;cursor:pointer;white-space:nowrap;margin-left:8px}",
      ".dy9-search-trigger:hover{border-color:#FFE500;color:#fff}",
      ".dy9-search-trigger:focus-visible{outline:2px solid #FFE500;outline-offset:2px}",
      ".dy9-search-trigger kbd{font:inherit;font-size:10px;color:#888;border:1px solid #333;border-radius:4px;padding:1px 4px;background:#0a0a0a}",
      "[hidden]{display:none!important}",
      ".dy9-search{position:fixed;inset:0;z-index:2000;display:flex;align-items:flex-start;justify-content:center;padding:10vh 18px 24px;font-family:system-ui,-apple-system,'Segoe UI',sans-serif}",
      ".dy9-search-backdrop{position:absolute;inset:0;background:rgba(0,0,0,.78);backdrop-filter:blur(4px)}",
      ".dy9-search-panel{position:relative;width:100%;max-width:680px;max-height:80vh;overflow:auto;background:#111;border:1px solid #3a3a3a;border-radius:16px;box-shadow:0 24px 80px rgba(0,0,0,.65);padding:18px}",
      ".dy9-search-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px}",
      ".dy9-search-head h2{font-size:16px;font-weight:900;color:#fff;margin:0;line-height:1.3}",
      ".dy9-search-close{background:transparent;border:1px solid #333;color:#bbb;border-radius:8px;width:36px;height:36px;font-size:22px;line-height:1;cursor:pointer}",
      ".dy9-search-close:hover{border-color:#FFE500;color:#fff}",
      ".dy9-search-input{width:100%;box-sizing:border-box;background:#0a0a0a;border:2px solid #3a3a3a;border-radius:10px;color:#fff;font:inherit;font-size:16px;padding:12px 14px;outline:none}",
      ".dy9-search-input:focus{border-color:#FFE500}",
      ".dy9-search-help{font-size:11px;color:#888;line-height:1.5;margin:8px 0 10px}",
      ".dy9-search-results{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:4px}",
      ".dy9-search-results li{margin:0}",
      ".dy9-search-results a{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:10px 12px;border:1px solid transparent;border-radius:10px;text-decoration:none;color:#eee}",
      ".dy9-search-results a:hover,.dy9-search-results li[aria-selected='true'] a{background:#1a1a1a;border-color:#333}",
      ".dy9-search-results .dy9-sr-t{font-size:14px;font-weight:800;color:#fff}",
      ".dy9-search-results .dy9-sr-c{font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.08em;color:#FFE500;align-self:center}",
      ".dy9-search-results .dy9-sr-d{grid-column:1 / -1;font-size:12px;color:#999;line-height:1.45}",
      ".dy9-search-empty{font-size:13px;color:#bbb;line-height:1.6;margin:8px 0 0}",
      ".dy9-method-link{font-size:12px;margin:10px 0 0;text-align:center}",
      ".dy9-method-link a{color:#FFE500;text-decoration:none}",
      ".dy9-method-link a:hover{text-decoration:underline}",
      ".dy9-report-link{font-size:12px;margin:4px 0 0;text-align:center}",
      ".dy9-report-link a{color:#999;text-decoration:underline}",
      ".dy9-report-link a:hover{color:#FFE500}",
      "#methodology{scroll-margin-top:90px}",
      ".dy9-table-scroll{max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch}",
      "@media print{.dy9-table-scroll{overflow:visible!important}}",
      "@media(max-width:600px){.dy9-search{padding:0}.dy9-search-panel{max-height:100vh;border-radius:0;padding:16px}.dy9-search-trigger kbd{display:none}.dy9-search-trigger{padding:6px 9px;margin-left:4px}}",
      "@media(prefers-reduced-motion:reduce){.dy9-search-backdrop{backdrop-filter:none}.dy9-search-panel{box-shadow:none}}"
    ].join("");
    var st = document.createElement("style"); st.id = "dy9-enhance-css"; st.textContent = css;
    document.head.appendChild(st);
  }
  function buildDialog() {
    var wrap = document.createElement("div");
    wrap.className = "dy9-search"; wrap.id = "dy9-search-dialog";
    wrap.setAttribute("role", "dialog"); wrap.setAttribute("aria-modal", "true");
    wrap.setAttribute("aria-labelledby", "dy9-search-title"); wrap.hidden = true;
    wrap.innerHTML = '<div class="dy9-search-backdrop" data-dy9-close></div><div class="dy9-search-panel" role="document"><div class="dy9-search-head"><h2 id="dy9-search-title">Search tools and guides</h2><button type="button" class="dy9-search-close" data-dy9-close aria-label="Close search">&times;</button></div><label class="dy9-sr-only" for="dy9-search-input">Search tools and guides</label><input class="dy9-search-input" id="dy9-search-input" type="search" role="combobox" aria-autocomplete="list" aria-expanded="true" aria-controls="dy9-search-results" aria-describedby="dy9-search-help" placeholder="Search 55 tools and 22 guides..." autocomplete="off" spellcheck="false"/><p class="dy9-search-help" id="dy9-search-help">Type a tool, guide, or category. Use Up and Down, then Enter. Escape closes.</p><ul class="dy9-search-results" id="dy9-search-results" role="listbox" aria-labelledby="dy9-search-title"></ul><p class="dy9-search-empty" id="dy9-search-empty" hidden>No matches. Try paint, mortgage, solar, tax, or car.</p></div>';
    document.body.appendChild(wrap);
    return wrap;
  }
  function mountSearch() {
    injectStyle();
    var nav = document.querySelector('nav[aria-label="Primary"]') || document.querySelector("nav");
    var trigger = document.createElement("button");
    trigger.type = "button"; trigger.className = "dy9-search-trigger";
    trigger.setAttribute("aria-haspopup", "dialog"); trigger.setAttribute("aria-controls", "dy9-search-dialog");
    trigger.setAttribute("aria-label", "Search all tools and guides");
    trigger.innerHTML = 'Search <kbd>' + (/Mac|iPhone|iPad/.test(navigator.platform || "") ? "⌘K" : "Ctrl K") + '</kbd>';
    if (nav) { (nav.querySelector(".nav-r, .navlinks") || nav).appendChild(trigger); }
    else { trigger.style.position = "fixed"; trigger.style.top = "10px"; trigger.style.right = "12px"; trigger.style.zIndex = "1500"; document.body.appendChild(trigger); }
    var dialog = buildDialog();
    var input = dialog.querySelector("#dy9-search-input");
    input.setAttribute("placeholder", "Search " + DATA.filter(function (e) { return e.c !== "Guides"; }).length + " tools and " + DATA.filter(function (e) { return e.c === "Guides"; }).length + " guides...");
    var list = dialog.querySelector("#dy9-search-results");
    var empty = dialog.querySelector("#dy9-search-empty");
    var active = -1, lastFocus = null;
    function render(q) {
      q = norm(q);
      var matches;
      if (!q) { matches = DATA.filter(function (e) { return e.p; }).slice(0, 8); }
      else {
        var toks = q.split(" ").filter(Boolean);
        matches = DATA.filter(function (e) {
          var hay = norm(e.t + " " + e.c + " " + e.d + " " + e.k);
          return toks.every(function (t) { return hay.indexOf(t) !== -1; });
        }).sort(function (a, b) {
          function score(e) {
            var t = norm(e.t), s = 0;
            if (t.indexOf(q) === 0) s += 50; else if (t.indexOf(q) !== -1) s += 30;
            if (norm(e.c).indexOf(q) !== -1) s += 15;
            if (norm(e.k).indexOf(q) !== -1) s += 5;
            return s;
          }
          return score(b) - score(a) || a.t.localeCompare(b.t);
        }).slice(0, 12);
      }
      list.innerHTML = ""; active = -1; empty.hidden = !!matches.length;
      matches.forEach(function (e, i) {
        var li = document.createElement("li"); li.id = "dy9-sr-" + i; li.setAttribute("role", "option"); li.setAttribute("aria-selected", "false");
        var a = document.createElement("a"); a.href = e.u;
        var t = document.createElement("span"); t.className = "dy9-sr-t"; t.textContent = e.t;
        var c = document.createElement("span"); c.className = "dy9-sr-c"; c.textContent = e.c;
        var d = document.createElement("span"); d.className = "dy9-sr-d"; d.textContent = e.d;
        a.appendChild(t); a.appendChild(c); a.appendChild(d); li.appendChild(a); list.appendChild(li);
        a.addEventListener("click", function () { close(); });
        li.addEventListener("mouseenter", function () { setActive(i); });
      });
      input.removeAttribute("aria-activedescendant");
    }
    function setActive(i) {
      var items = list.querySelectorAll("li");
      if (!items.length) return;
      if (i < 0) i = items.length - 1; if (i >= items.length) i = 0;
      active = i;
      for (var k = 0; k < items.length; k++) items[k].setAttribute("aria-selected", k === i ? "true" : "false");
      input.setAttribute("aria-activedescendant", items[i].id);
      items[i].scrollIntoView({ block: "nearest" });
    }
    function open() {
      lastFocus = document.activeElement;
      dialog.hidden = false; document.body.style.overflow = "hidden";
      input.value = ""; render(""); input.focus();
    }
    function close() {
      dialog.hidden = true; document.body.style.overflow = "";
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    trigger.addEventListener("click", open);
    dialog.querySelectorAll("[data-dy9-close]").forEach(function (el) { el.addEventListener("click", close); });
    input.addEventListener("input", function () { render(input.value); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); setActive(active + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); setActive(active - 1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        var item = (active >= 0 ? list.querySelectorAll("li")[active] : list.querySelector("li"));
        if (item) item.querySelector("a").click();
      } else if (e.key === "Escape") { e.preventDefault(); close(); }
      else if (e.key === "Tab") {
        var f = [input, dialog.querySelector(".dy9-search-close")].concat(Array.prototype.slice.call(list.querySelectorAll("a")));
        var idx = f.indexOf(document.activeElement);
        if (e.shiftKey && idx <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && idx === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });
    document.addEventListener("keydown", function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); if (dialog.hidden) open(); else close(); }
      else if (e.key === "Escape" && !dialog.hidden) { e.preventDefault(); close(); }
    });
  }
  function mountResultAnnouncer() {
    var status = document.getElementById("dy9-result-status");
    if (!status) return;
    var byPage = {
      "/tire-size-calculator.html": ["#results"],
      "/debt-payoff-planner.html": ["#compareGrid"],
      "/student-loan-calculator.html": [".method-card", "#savingsSummary"],
      "/percentage-calculator.html": ["#res1b", "#res2b", "#res3b", "#res4add", "#res4sub"],
      "/timezone-converter.html": ["#tzBody"],
      "/unit-converter.html": ["#toVal"],
      "/rate-calculator.html": [".result-card"],
      "/invoice.html": ["#tTotal"],
      "/proposal.html": ["#tTotal"],
      "/recipe-scaler.html": ["#resultText"],
      "/typing-speed-test.html": ["#resultsCard"],
      "/word-counter.html": ["#statsGrid"],
      "/password-checker.html": ["#strengthLabel", "#crackTime"],
      "/unit-price-comparator.html": ["#prod1-result", "#prod2-result"]
    };
    var selectors = byPage[location.pathname] || [".result-big, .result-hero"];
    var first = document.querySelector(selectors.join(","));
    if (!first) return;
    if (first.hasAttribute("aria-live") || first.closest("[aria-live]")) return;
    var armed = false, timer = null, last = "";
    function arm() { armed = true; }
    ["input", "change", "click"].forEach(function (ev) { document.addEventListener(ev, arm, true); });
    function read() {
      var parts = [];
      selectors.forEach(function (sel) {
        var nodes;
        try { nodes = document.querySelectorAll(sel); } catch (e) { return; }
        Array.prototype.forEach.call(nodes, function (el) {
          if (el.hidden || !el.getClientRects().length) return;
          var t = (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim();
          if (t) parts.push(t);
        });
      });
      return parts.join(" · ");
    }
    function announce() {
      var text = read();
      if (!text || text === last) return;
      if (text.length > 240) text = text.slice(0, 237) + "…";
      last = text; status.textContent = "Result: " + text;
    }
    var obs = new MutationObserver(function () {
      if (!armed) return;
      clearTimeout(timer); timer = setTimeout(announce, 900);
    });
    var target = document.querySelector("main") || document.body;
    obs.observe(target, { subtree: true, childList: true, characterData: true });
  }
  function resultAnchor() {
    return document.querySelector(".result-big, .result-hero, .result-card, .total-box, .result-box, #results, #compareGrid, #toVal, #statsGrid, #strengthLabel, #savingsSummary, #resultsCard, .size-readout");
  }
  function mountMethodLink() {
    if (document.querySelector(".dy9-method-link")) return;
    var heads = Array.prototype.slice.call(document.querySelectorAll("main h2, .dy9-info h2"));
    var head = null;
    for (var i = 0; i < heads.length; i++) {
      if (/how (it|this|the numbers) works|formula|assumptions|methodology|how this is calculated|the math/i.test(heads[i].textContent)) { head = heads[i]; break; }
    }
    var info = document.querySelector(".dy9-info");
    if (!head && !info) return;
    if (!document.getElementById("methodology")) {
      if (head) {
        if (head.id) { var s = document.createElement("span"); s.id = "methodology"; head.parentNode.insertBefore(s, head); }
        else head.id = "methodology";
      } else {
        var marker = document.createElement("span"); marker.id = "methodology"; info.insertBefore(marker, info.firstChild);
      }
    }
    var p = document.createElement("p"); p.className = "dy9-method-link";
    var a = document.createElement("a"); a.href = "#methodology"; a.textContent = "How we calculate this";
    p.appendChild(a);
    var anchor = resultAnchor() || document.querySelector("main .card") || document.querySelector("main h1");
    if (anchor) anchor.insertAdjacentElement("afterend", p);
    else document.querySelector("main").appendChild(p);
  }
  function mountReportLink() {
    if (document.querySelector(".dy9-report-link")) return;
    var p = document.createElement("p"); p.className = "dy9-report-link";
    var a = document.createElement("a");
    a.href = "mailto:diy9lives@gmail.com?subject=" + encodeURIComponent("Error on " + (document.title || location.pathname));
    a.textContent = "Report an error on this page";
    p.appendChild(a);
    var anchor = document.querySelector(".dy9-method-link") || resultAnchor() || document.querySelector("main .card") || document.querySelector("main h1");
    if (anchor) anchor.insertAdjacentElement("afterend", p);
    else document.querySelector("main").appendChild(p);
  }
  function wrapTables() {
    var tables = document.querySelectorAll("main table, .dy9-info table");
    Array.prototype.forEach.call(tables, function (table) {
      var parent = table.parentNode;
      if (!parent || (parent.classList && parent.classList.contains("dy9-table-scroll"))) return;
      var wrap = document.createElement("div");
      wrap.className = "dy9-table-scroll";
      parent.insertBefore(wrap, table);
      wrap.appendChild(table);
    });
  }
  function ready(fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); }
  ready(function () { mountSearch(); wrapTables(); mountResultAnnouncer(); mountMethodLink(); mountReportLink(); });
})();
