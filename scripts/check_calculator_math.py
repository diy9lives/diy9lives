#!/usr/bin/env python3
"""Regression checks for the calculator fixes shipped in P2.24-P2.29.

Run from the project root:

    python scripts/check_calculator_math.py

Unlike scripts/check_counts.py, these checks must run the pages' own
JavaScript, because the defects are arithmetic, not copy or markup. The
script therefore extracts the real functions and data tables out of the
eight HTML pages and executes them in Node with a small DOM stub. Nothing
is installed; Node is already used by earlier phases for arithmetic.

Covered pages and the P2.23 defects they guard:

  1. debt-payoff-planner.html  — a plan that never clears its interest
     was reported as debt-free at the 600-month cap.
  2. unit-converter.html       — a US short ton and a metric tonne shared
     the same 0.001 factor, so 1 ton read as 2,204.62 lb.
  3. rate-calculator.html      — the hours input was labelled billable but
     used as total hours, and a 100% tax buffer divided by zero.
  4. retirement-calculator.html — one income card mixed future nominal
     dollars with today's purchasing power.
  5. ev-vs-gas-cost-calculator.html — a blank or zero MPG became 1 MPG and
     a negative saving was printed as an absolute positive number.
  6. rent-vs-buy-calculator.html — a fractional period charged a whole
     extra year of property tax, maintenance, insurance and rent, because
     the loops ran once per `y<years` step at 7.5 years.
  7. true-cost-of-ownership-calculator.html — a fractional period applied
     a whole extra depreciation year and one extra month of loan interest.
  8. lease-vs-buy-calculator.html — at 3.5 years the automatic resale
     curve took a whole fourth depreciation year, so leasing looked $808
     cheaper when the corrected arithmetic makes buying $434 cheaper, and
     the loan loop took one extra month of principal over the fractional
     months counted in the cost.
  9. car-payment-calculator.html — the how-to step said sales tax was
     charged on the amount after the down payment and trade-in, while the
     script has always taxed the full price, and an over-funded deal
     financed a negative amount and printed a negative payment.

P2.26 closed the remaining EV-page inputs: blank miles, a blank gas price,
blank kWh per 100 miles and a blank share used to read as 0, the share was
clamped instead of rejected, the public price was required even at 0% public
charging, and free charging left the home price enabled. Required inputs are
now validated in the order miles, gas price, MPG, share, home price, public
price, kWh.

P2.27 fixed the fractional-year arithmetic on both pages: the period is now
split into whole years plus a fraction, so a part-year is charged that share
of the year's own amount instead of a whole extra year, the mortgage is
amortized over whole months plus a partial month, and one-time closing and
selling costs are never prorated. Every whole-year result is unchanged, and
the cases below assert that alongside the fractional ones.

P2.29 applied the same conventions to lease vs. buy: the automatic resale
curve now takes whole years plus that share of the next year's rate (3.5
years is three full years and half of the fourth), and the loan balance is
amortized over whole months plus a prorated partial month instead of one
extra whole payment. One-time lease signing and purchase down payments
stay unprorated, and lease payments stay proportional to the period.

P2.31 corrected the car payment page without touching its tax formula: the
how-to sentence now says what the script does, charging sales tax on the
full price, and a deal whose down payment plus trade-in exceeds the price
plus tax is rejected with a message instead of financing a negative amount.
A balance of exactly zero stays a valid deal at $0 a month and $0 of
interest. Section 9 runs the page's own calcCar() with a DOM stub, so it
establishes the arithmetic and the text the script writes into its result
nodes; it does not render the page, and the browser-driven checks in
scripts/verify_site.py remain the only place a real layout is exercised.

Each case below also covers the ordinary valid inputs and the blank, zero,
negative or boundary case that the fix has to keep finite. The script
exits 0 only when every check passes, and exits 2 when it cannot run.
"""

import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = [
    "debt-payoff-planner.html",
    "unit-converter.html",
    "rate-calculator.html",
    "retirement-calculator.html",
    "ev-vs-gas-cost-calculator.html",
    "rent-vs-buy-calculator.html",
    "true-cost-of-ownership-calculator.html",
    "lease-vs-buy-calculator.html",
    "car-payment-calculator.html",
]

HARNESS = r'''
const fs = require('fs');
function read(f){ return fs.readFileSync(f, 'utf8'); }
function braceBlock(src, start){
  const i = src.indexOf(start);
  if(i < 0) throw new Error('missing ' + start);
  const open = src.indexOf('{', i);
  let depth = 0;
  for(let k = open; k < src.length; k++){
    if(src[k] === '{') depth++;
    else if(src[k] === '}'){
      depth--;
      if(depth === 0) return src.slice(i, k + 1);
    }
  }
  throw new Error('unbalanced ' + start);
}
function makeDom(){
  const v = {}, t = {}, d = {};
  global.document = {
    getElementById: function(id){
      return {
        get value(){ return id in v ? v[id] : ''; },
        set value(x){ v[id] = String(x); },
        get textContent(){ return id in t ? t[id] : ''; },
        set textContent(x){ t[id] = String(x); },
        get checked(){ return id in v ? v[id] === 'true' : false; },
        set checked(x){ v[id] = String(x); },
        get className(){ return (id + ':c') in t ? t[id + ':c'] : ''; },
        set className(x){ t[id + ':c'] = String(x); },
        get innerHTML(){ return (id + ':h') in t ? t[id + ':h'] : ''; },
        set innerHTML(x){ t[id + ':h'] = String(x); },
        get disabled(){ return !!d[id]; },
        set disabled(x){ d[id] = !!x; },
        appendChild: function(){},
        remove: function(){}
      };
    },
    querySelectorAll: function(){ return global.__rows || []; },
    createElement: function(){
      return { className: '', id: '', innerHTML: '', appendChild: function(){} };
    }
  };
  return { v: v, t: t, d: d };
}
function lastScript(src){
  return src.match(/<script>([\s\S]*?)<\/script>/g).pop()
    .replace(/^<script>/, '').replace(/<\/script>$/, '');
}
function row(name, balance, apr, min){
  return { querySelectorAll: function(){
    return [{ value: name }, { value: String(balance) },
            { value: String(apr) }, { value: String(min) }];
  } };
}
const out = {};

/* 1. Debt payoff planner: pure simulate() plus the rendered cards. */
const debtSrc = read('debt-payoff-planner.html');
const simulate = new Function(
  'return (' + braceBlock(debtSrc, 'function simulate(') + ')')();
const card = (name, balance, apr, min) =>
  ({ name: name, balance: balance, apr: apr, minPayment: min });
out.debt = {
  reproduced: simulate([card('Card', 1000, 30, 10)], 0, 'avalanche'),
  reproducedSnow: simulate([card('Card', 1000, 30, 10)], 0, 'snowball'),
  defaultPlan: simulate([
    card('Credit Card', 4000, 22, 100),
    card('Car Loan', 12000, 6, 250),
    card('Student Loan', 20000, 5, 200)
  ], 200, 'avalanche'),
  defaultSnow: simulate([
    card('Credit Card', 4000, 22, 100),
    card('Car Loan', 12000, 6, 250),
    card('Student Loan', 20000, 5, 200)
  ], 200, 'snowball'),
  coversInterest: simulate([card('Loan', 1000, 12, 100)], 0, 'avalanche'),
  noDebts: simulate([], 0, 'avalanche'),
  thinExtra: simulate([card('Big', 1000000, 6, 100)], 0, 'snowball')
};
const debtDom = makeDom();
const debtPage = new Function(
  'return (function(){' + lastScript(debtSrc) +
  '; return { calc: calc };})()')();
global.__rows = [row('Card', 1000, 30, 10)];
debtDom.v.inExtra = '0';
debtPage.calc();
out.debt.displayBroken = debtDom.t['compareGrid:h'];
global.__rows = [
  row('Credit Card', 4000, 22, 100),
  row('Car Loan', 12000, 6, 250),
  row('Student Loan', 20000, 5, 200)
];
debtDom.v.inExtra = '200';
debtPage.calc();
out.debt.displayValid = debtDom.t['compareGrid:h'];

/* 2. Unit converter: the real factor tables. */
const unitSrc = read('unit-converter.html');
function factorTable(category){
  const m = new RegExp(category + ':\\{units:\\{([^}]*)\\}').exec(unitSrc);
  if(!m) throw new Error('missing category ' + category);
  return new Function('return {' + m[1] + '}')();
}
const weight = factorTable('Weight');
const volume = factorTable('Volume');
out.unit = {
  weight: weight,
  volume: volume,
  weightRefs: (/Weight:\{units:\{[^}]*\},refs:\[([^\]]*)\]/.exec(unitSrc) || [])[1] || ''
};

/* 3. Rate calculator: the page's calc() with a stub DOM. */
const rateSrc = read('rate-calculator.html');
const rateDom = makeDom();
const rateCalc = new Function(
  'return (' + braceBlock(rateSrc, 'function calc(') + ')')();
function runRate(vals){
  Object.keys(vals).forEach(k => { rateDom.v[k] = String(vals[k]); });
  rateCalc();
  return {
    rate: rateDom.t.rateDisplay,
    monthly: rateDom.t.bkMonthly,
    hours: rateDom.t.bkHours,
    recommended: rateDom.t.bkRec,
    sub: rateDom.t.rateSub
  };
}
const baseRate = { takeHome: 5000, expenses: 500, taxBuffer: 30, buffer: 500,
                   hoursSlider: 25, vacSlider: 4, overSlider: 30 };
out.rate = {
  pageDefault: runRate(baseRate),
  workedExample: runRate({ takeHome: 5000, expenses: 800, taxBuffer: 25,
                           buffer: 0, hoursSlider: 25, vacSlider: 4,
                           overSlider: 30 }),
  fortyHours: runRate({ takeHome: 5000, expenses: 500, taxBuffer: 30,
                        buffer: 500, hoursSlider: 40, vacSlider: 4,
                        overSlider: 30 }),
  zeroBuffer: runRate({ takeHome: 5000, expenses: 500, taxBuffer: 0,
                        buffer: 500, hoursSlider: 25, vacSlider: 4,
                        overSlider: 30 }),
  hundredBuffer: runRate({ takeHome: 5000, expenses: 500, taxBuffer: 100,
                           buffer: 500, hoursSlider: 25, vacSlider: 4,
                           overSlider: 30 })
};

/* 4. Retirement calculator: the page's calc() with a stub DOM. */
const retSrc = read('retirement-calculator.html');
const retDom = makeDom();
const retCalc = new Function(
  'return (function(){' +
  braceBlock(retSrc, 'function fmtMoney(') + ';' +
  braceBlock(retSrc, 'function calc(') +
  '; return calc;})()')();
function runRet(vals){
  Object.keys(vals).forEach(k => { retDom.v[k] = String(vals[k]); });
  retCalc();
  return {
    nominal: retDom.t.fvNominal,
    real: retDom.t.fvReal,
    nominalIncome: retDom.t.monthlyIncome,
    realIncome: retDom.t.monthlyIncomeReal,
    contribution: retDom.t.totalContrib,
    growth: retDom.t.totalGrowth,
    rows: retDom.t['growthBody:h']
  };
}
const baseRet = { inAge: 30, inRetireAge: 65, inSavings: 20000,
                  inContrib: 500, inReturn: 7, inInfl: 3 };
out.ret = {
  pageDefault: runRet(baseRet),
  zeroInflation: runRet({ inAge: 30, inRetireAge: 65, inSavings: 20000,
                          inContrib: 500, inReturn: 7, inInfl: 0 }),
  alreadyRetired: runRet({ inAge: 65, inRetireAge: 65, inSavings: 20000,
                           inContrib: 500, inReturn: 7, inInfl: 3 }),
  blankInputs: runRet({ inAge: '', inRetireAge: '', inSavings: '',
                        inContrib: '', inReturn: '', inInfl: '' })
};

/* 5. EV vs gas: the page's calc() with a stub DOM. */
const evSrc = read('ev-vs-gas-cost-calculator.html');
const evDom = makeDom();
const evCalc = new Function(
  'return (function(){' +
  braceBlock(evSrc, 'function num(') + ';' +
  braceBlock(evSrc, 'function money(') + ';' +
  braceBlock(evSrc, 'function calc(') +
  '; return calc;})()')();
function runEv(vals){
  Object.keys(vals).forEach(k => { evDom.v[k] = String(vals[k]); });
  evCalc();
  return {
    label: evDom.t.saveLabel,
    savings: evDom.t.saveVal,
    gasYear: evDom.t.gasYear,
    evYear: evDom.t.evYear,
    gasMile: evDom.t.gasMile,
    evMile: evDom.t.evMile,
    sub: evDom.t.saveSub,
    savingsClass: evDom.t['saveVal:c'] || '',
    homeDisabled: evDom.d.elec === true,
    homeValue: evDom.v.elec
  };
}
const baseEv = { miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                 premium: 5000, pubShare: 0, pubPrice: 0.45 };
out.ev = {
  pageDefault: runEv(baseEv),
  blankMpg: runEv({ miles: 12000, gas: 3.5, mpg: '', elec: 0.17, kwh: 30,
                    premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  zeroMpg: runEv({ miles: 12000, gas: 3.5, mpg: 0, elec: 0.17, kwh: 30,
                   premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  negativeMpg: runEv({ miles: 12000, gas: 3.5, mpg: -5, elec: 0.17, kwh: 30,
                       premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  publicCharging: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17,
                          kwh: 30, premium: 5000, pubShare: 100,
                          pubPrice: 0.45 }),
  breakEven: runEv({ miles: 12000, gas: 3.5, mpg: 30,
                     elec: 0.3888888888888889, kwh: 30, premium: 5000,
                     pubShare: 0, pubPrice: 0.45 }),
  blankMiles: runEv({ miles: '', gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                      premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  zeroMiles: runEv({ miles: 0, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                     premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  negativeMiles: runEv({ miles: -100, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                         premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  blankGas: runEv({ miles: 12000, gas: '', mpg: 30, elec: 0.17, kwh: 30,
                    premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  negativeGas: runEv({ miles: 12000, gas: -1, mpg: 30, elec: 0.17, kwh: 30,
                       premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  blankKwh: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: '',
                    premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  zeroKwh: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 0,
                   premium: 5000, pubShare: 0, pubPrice: 0.45 }),
  shareBlank: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                      premium: 5000, pubShare: '', pubPrice: 0.45 }),
  shareNegative: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                         premium: 5000, pubShare: -10, pubPrice: 0.45 }),
  shareOver: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                     premium: 5000, pubShare: 150, pubPrice: 0.45 }),
  homeOnlyNoPublic: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                            premium: 5000, pubShare: 0, pubPrice: '' }),
  publicOnlyNoHomePrice: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '',
                                 kwh: 30, premium: 5000, pubShare: 100,
                                 pubPrice: 0.45 }),
  publicOnlyNoPublic: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17,
                              kwh: 30, premium: 5000, pubShare: 100,
                              pubPrice: '' }),
  mixedMissingHome: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '',
                            kwh: 30, premium: 5000, pubShare: 50,
                            pubPrice: 0.45 }),
  mixedMissingPublic: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.20,
                              kwh: 30, premium: 5000, pubShare: 50,
                              pubPrice: '' }),
  mixedValid: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.20, kwh: 30,
                      premium: 5000, pubShare: 50, pubPrice: 0.45 }),
  freeHomePublicCharged: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '',
                                 kwh: 30, premium: 5000, pubShare: 50,
                                 pubPrice: 0.45, freeCharge: true }),
  blankElec: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '', kwh: 30,
                     premium: 5000, pubShare: 0, pubPrice: 0.45,
                     freeCharge: false }),
  zeroElec: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0, kwh: 30,
                    premium: 5000, pubShare: 0, pubPrice: 0.45,
                    freeCharge: false }),
  negativeElec: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: -0.1, kwh: 30,
                        premium: 5000, pubShare: 0, pubPrice: 0.45,
                        freeCharge: false }),
  freeCharging: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '', kwh: 30,
                        premium: 5000, pubShare: 0, pubPrice: 0.45,
                        freeCharge: true }),
  freeChargingWithRate: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.3,
                                kwh: 30, premium: 5000, pubShare: 0,
                                pubPrice: 0.45, freeCharge: true }),
  invalidBoth: runEv({ miles: 12000, gas: 3.5, mpg: 0, elec: '', kwh: 30,
                       premium: 5000, pubShare: 0, pubPrice: 0.45,
                       freeCharge: false }),
  publicBlank: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                       premium: 5000, pubShare: 20, pubPrice: '',
                       freeCharge: false }),
  publicNegative: runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: 0.17, kwh: 30,
                          premium: 5000, pubShare: 20, pubPrice: -0.1,
                          freeCharge: false })
};
// Ticking free charging, then unticking it, is one sequence: the field must be
// disabled while ticked and enabled again with validation after unticking.
out.ev.freeTickOnly = runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '',
                              kwh: 30, premium: 5000, pubShare: 0,
                              pubPrice: 0.45, freeCharge: true });
out.ev.freeThenUnchecked = runEv({ miles: 12000, gas: 3.5, mpg: 30, elec: '',
                                   kwh: 30, premium: 5000, pubShare: 0,
                                   pubPrice: 0.45, freeCharge: false });

/* 6. Rent vs. buy: the page's calc() with a stub DOM. The page splits a
   fractional period into whole years plus a fraction, so a part-year is
   charged as a part of the year and one-time costs are never prorated. */
const rvbSrc = read('rent-vs-buy-calculator.html');
const rvbDom = makeDom();
const rvbPage = new Function(
  'return (function(){' + lastScript(rvbSrc) +
  '; return { calc: calc };})()')();
function runRvb(vals){
  Object.keys(vals).forEach(k => { rvbDom.v[k] = String(vals[k]); });
  rvbPage.calc();
  return {
    label: rvbDom.t.yearsLabel,
    rent: rvbDom.t.rentCost,
    buy: rvbDom.t.buyCost,
    winner: rvbDom.t.winnerVal,
    winnerClass: rvbDom.t['winnerVal:c'] || '',
    sub: rvbDom.t.winnerSub
  };
}
const baseRvb = { price: 400000, downPct: 20, rate: 6.5, term: 30,
                  taxRate: 1.1, maintRate: 1.0, insurance: 1600,
                  appreciation: 3.5, rent: 2200, rentIncrease: 3,
                  years: 7, invReturn: 7 };
const rvb = (over) => runRvb(Object.assign({}, baseRvb, over));
out.rentbuy = {
  wholeYear: rvb({}),
  eightYears: rvb({ years: 8 }),
  fractionalYear: rvb({ years: 7.5 }),
  fractionalMonths: rvb({ years: 7.3 }),
  halfYear: rvb({ years: 0.5 }),
  payOffTerm: rvb({ years: 30 }),
  nearPayOffTerm: rvb({ years: 29.5 })
};

/* 7. True cost of ownership: the page's calc() with a stub DOM. */
const tcoSrc = read('true-cost-of-ownership-calculator.html');
const tcoDom = makeDom();
const tcoPage = new Function(
  'return (function(){' + lastScript(tcoSrc) +
  '; return { calc: calc };})()')();
function runTco(vals){
  Object.keys(vals).forEach(k => { tcoDom.v[k] = String(vals[k]); });
  tcoPage.calc();
  return {
    perYear: tcoDom.t.perYearVal,
    perMonthSub: tcoDom.t.perMonthSub,
    rows: tcoDom.t['breakdownList:h']
  };
}
const baseTco = { price: 35000, down: 5000, rate: 6.5, term: 60, years: 5,
                  insurance: 1400, maintenance: 900, fuel: 1800 };
const tco = (over) => runTco(Object.assign({}, baseTco, over));
out.tco = {
  wholeYear: tco({}),
  sixYears: tco({ years: 6 }),
  fractionalYear: tco({ years: 5.5 }),
  fractionalMonths: tco({ years: 1.25 }),
  minimum: tco({ years: 1 }),
  fourThreeQuarter: tco({ years: 4.75 }),
  decade: tco({ years: 10 }),
  blankYears: tco({ years: '' })
};

/* 8. Lease vs. buy: the page's calc() with a stub DOM. A fractional
   holding period is split into whole years plus a fraction for the resale
   curve, and whole months plus a part-month for the loan balance, so a
   part-period is charged as that part of the period. */
const lvbSrc = read('lease-vs-buy-calculator.html');
const lvbDom = makeDom();
const lvbPage = new Function(
  'return (function(){' + lastScript(lvbSrc) +
  '; return { calc: calc };})()')();
function runLvb(vals){
  Object.keys(vals).forEach(k => { lvbDom.v[k] = String(vals[k]); });
  lvbPage.calc();
  return {
    label: lvbDom.t.yearsLabel,
    lease: lvbDom.t.leaseCost,
    buy: lvbDom.t.buyCost,
    winner: lvbDom.t.winnerVal,
    winnerClass: lvbDom.t['winnerVal:c'] || '',
    sub: lvbDom.t.winnerSub
  };
}
const baseLvb = { leasePayment: 450, leaseDown: 2000, price: 35000,
                  buyDown: 3500, rate: 6.5, loanTerm: 60, years: 3,
                  resale: '' };
const lvb = (over) => runLvb(Object.assign({}, baseLvb, over));
out.leasebuy = {
  wholeYear: lvb({}),
  oneYear: lvb({ years: 1 }),
  fractionalYear: lvb({ years: 3.5 }),
  shortFraction: lvb({ years: 0.5 }),
  shortNoSigning: lvb({ years: 0.5, leaseDown: 0 }),
  fractionalMonths: lvb({ years: 3.3 }),
  manualResaleFractionalMonths: lvb({ years: 3.3, resale: 20000 }),
  loanTermEnd: lvb({ years: 5 }),
  pastLoanTerm: lvb({ years: 6 }),
  blankYears: lvb({ years: '' })
};

/* 9. Car payment: the page's calcCar() with a stub DOM. Sales tax is
   charged on the full price, and a deal whose down payment plus trade-in
   comes to more than the price plus tax is rejected rather than financed
   as a negative amount. A balance of exactly zero stays valid. */
const carSrc = read('car-payment-calculator.html');
const carDom = makeDom();
const carPage = new Function(
  'return (function(){' + lastScript(carSrc) +
  '; return { calcCar: calcCar };})()')();
function runCar(vals){
  Object.keys(vals).forEach(k => { carDom.v[k] = String(vals[k]); });
  carPage.calcCar();
  return {
    payment: carDom.t.cPayment,
    sub: carDom.t.cSub,
    loan: carDom.t.cLoan,
    interest: carDom.t.cInt,
    total: carDom.t.cTotal,
    own: carDom.t['ownResult:h']
  };
}
const baseCar = { cPrice: 35000, cDown: 5000, cTrade: 0, cTax: 6,
                  cRate: 6.9, cTerm: 60, cIns: 120, cGas: 150,
                  cMaint: 800, cReg: 200 };
const car = (over) => runCar(Object.assign({}, baseCar, over));
out.carpayment = {
  defaults: car({}),
  workedExample: car({ cPrice: 28000, cDown: 3000, cTax: 6 }),
  workedExampleSixPct: car({ cPrice: 28000, cDown: 3000, cTax: 6, cRate: 6 }),
  taxBasis: car({ cPrice: 30000, cDown: 2000, cTrade: 5000, cTax: 8,
                  cRate: 6 }),
  taxBasisDefaultRate: car({ cPrice: 30000, cDown: 2000, cTrade: 5000,
                             cTax: 8 }),
  overFunded: car({ cPrice: 20000, cDown: 15000, cTrade: 10000, cTax: 6 }),
  bigDownPayment: car({ cPrice: 20000, cDown: 25000, cTax: 6 }),
  zeroFinanced: car({ cPrice: 20000, cDown: 21200, cTax: 6 }),
  zeroFinancedByTrade: car({ cPrice: 20000, cDown: 20000, cTrade: 1200,
                             cTax: 6 }),
  zeroRate: car({ cPrice: 20000, cDown: 0, cTrade: 0, cTax: 0, cRate: 0 }),
  shorterTerm: car({ cPrice: 30000, cDown: 5000, cTerm: 24 }),
  validAgain: car({})
};

console.log(JSON.stringify(out));
'''


def num(text):
    """Parse a rendered "$1,234" / "123" / "7,733" display into a float."""
    if isinstance(text, (int, float)):
        return float(text)
    if not isinstance(text, str):
        raise ValueError("not a display string: %r" % (text,))
    cleaned = text.replace("$", "").replace(",", "").replace("\u2014", "").strip()
    if not cleaned:
        raise ValueError("empty display: %r" % (text,))
    return float(cleaned)


def monthly(text):
    """Parse a rendered "$634/mo" payment display into a float."""
    return num(text.replace("/mo", ""))


def run_harness():
    missing = [p for p in PAGES if not os.path.isfile(os.path.join(ROOT, p))]
    if missing:
        print("FAIL missing page(s): " + ", ".join(missing))
        sys.exit(2)
    handle, path = tempfile.mkstemp(prefix="dy9-calcmath-", suffix=".js")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(HARNESS)
        try:
            proc = subprocess.run(
                ["node", path], cwd=ROOT, capture_output=True, text=True,
                encoding="utf-8"
            )
        except FileNotFoundError:
            print("CANNOT RUN: node is not available on PATH.")
            sys.exit(2)
        if proc.returncode != 0:
            print("CANNOT RUN: the Node harness failed.")
            print(proc.stderr.strip())
            sys.exit(2)
        return json.loads(proc.stdout)
    finally:
        os.remove(path)


FAILURES = []
PASSES = []


def check(label, condition, detail=""):
    if condition:
        PASSES.append(label)
    else:
        FAILURES.append(label + (": " + detail if detail else ""))


def section(title):
    print("\n== " + title + " ==")


def check_debt(data):
    section("1. Debt Payoff Planner")
    broken = data["reproduced"]
    check("reproduced plan is not reported as debt-free", broken["paidOff"] is False,
          "still reports a payoff")
    check("reproduced plan reports the 600-month limit", broken["months"] == 600,
          "months=%r" % (broken["months"],))
    check("minimum-below-interest is detected", len(broken["shortfall"]) == 1,
          "shortfall=%r" % (broken["shortfall"],))
    if broken["shortfall"]:
        gap = broken["shortfall"][0]
        check("shortfall names the debt", gap["name"] == "Card", gap["name"])
        check("shortfall interest is $25/month", abs(gap["monthlyInterest"] - 25) < 0.01,
              "%r" % (gap["monthlyInterest"],))
        check("shortfall minimum is $10/month", abs(gap["minPayment"] - 10) < 0.01,
              "%r" % (gap["minPayment"],))
    check("snowball agrees on the reproduced plan", data["reproducedSnow"]["paidOff"] is False)

    for name in ("defaultPlan", "defaultSnow"):
        res = data[name]
        check(name + " pays off", res["paidOff"] is True)
        check(name + " finishes inside the cap", 1 <= res["months"] < 600,
              "months=%r" % (res["months"],))
        check(name + " interest is finite and sane",
              0 < res["totalInterest"] < 100000,
              "interest=%r" % (res["totalInterest"],))
    check("both strategies pay off on the default debts",
          data["defaultPlan"]["months"] > 0 and data["defaultSnow"]["months"] > 0)

    covered = data["coversInterest"]
    check("minimum covering interest still pays off", covered["paidOff"] is True)
    check("minimum covering interest is not flagged", covered["shortfall"] == [])
    check("minimum covering interest finishes quickly", covered["months"] <= 24,
          "months=%r" % (covered["months"],))

    empty = data["noDebts"]
    check("no debts is a completed plan", empty["paidOff"] is True and empty["months"] == 0)

    thin = data["thinExtra"]
    check("a growing balance is not called debt-free", thin["paidOff"] is False)
    check("a growing balance is flagged as interest shortfall", len(thin["shortfall"]) == 1)

    broken_html = data["displayBroken"]
    check("broken card says it is not debt-free",
          "Not debt-free within 600 months" in broken_html)
    check("broken card does not print '600 months' as a payoff",
          "Debt-free in</span><b>600 months</b>" not in broken_html)
    check("broken card explains the interest shortfall",
          "minimum payment $10 a month against $25 of monthly interest" in broken_html,
          "note missing")
    check("broken card shows no misleading interest total",
          "Total interest paid</span><b>$" not in broken_html)
    check("broken card shows no billion-dollar interest figure",
          "1,631,067,459" not in broken_html)
    check("broken card awards no 'Saves more' badge", "Saves more" not in broken_html)

    valid_html = data["displayValid"]
    check("valid card still shows a debt-free month",
          re.search(r"Debt-free in</span><b>(\d+) months</b>", valid_html) is not None)
    months = [int(m) for m in
              re.findall(r"Debt-free in</span><b>(\d+) months</b>", valid_html)]
    check("valid card finishes both plans inside the cap",
          len(months) == 2 and all(1 <= m < 600 for m in months), "months=%r" % (months,))
    check("valid card still shows total interest paid",
          valid_html.count("Total interest paid</span><b>$") == 2)
    gap = abs(data["defaultPlan"]["totalInterest"]
              - data["defaultSnow"]["totalInterest"])
    check("valid card awards a winner badge only when interest differs",
          valid_html.count("Saves more") == (1 if gap > 1 else 0),
          "badges=%d, interest gap=%.2f" % (valid_html.count("Saves more"), gap))
    print("  default plan: avalanche %s months / %s interest; snowball %s months"
          % (data["defaultPlan"]["months"], round(data["defaultPlan"]["totalInterest"]),
             data["defaultSnow"]["months"]))


def check_unit(data):
    section("2. Unit Converter")
    w = data["weight"]
    check("US short ton weight is 2,000 lb",
          abs((1 / w["ton (US)"]) * w["lb"] - 2000) < 0.01,
          "%.2f lb" % ((1 / w["ton (US)"]) * w["lb"]))
    check("metric tonne is 2,204.62 lb",
          abs((1 / w["tonne (metric)"]) * w["lb"] - 2204.62) < 0.01,
          "%.2f lb" % ((1 / w["tonne (metric)"]) * w["lb"]))
    check("US short ton to tonne is 0.9072",
          abs((1 / w["ton (US)"]) * w["tonne (metric)"] - 0.90718474) < 0.0001,
          "%.6f" % ((1 / w["ton (US)"]) * w["tonne (metric)"]))
    check("1,000 lb is half a US short ton",
          abs((1000 / w["lb"]) * w["ton (US)"] - 0.5) < 0.0001)
    check("US and metric tons have distinct labels",
          "ton (US)" in w and "tonne (metric)" in w
          and "ton" not in w and "metric ton" not in w,
          "keys=%r" % (sorted(w),))
    check("kg to lb is unchanged", abs(w["lb"] - 2.20462) < 1e-9)
    check("lb to kg is about 0.4536",
          abs((1 / w["lb"]) * w["kg"] - 0.45359237) < 1e-6)
    check("stone is unchanged", abs((1 / w["kg"]) * w["st"] - 0.157473) < 1e-9)
    v = data["volume"]
    check("US gallon to litre is unchanged",
          abs((1 / v["gal"]) * v["L"] - 3.785411784) < 0.0005,
          "%.4f L" % ((1 / v["gal"]) * v["L"]))
    check("US quart to litre is unchanged",
          abs((1 / v["qt"]) * v["L"] - 0.946352946) < 0.0005)
    refs = data["weightRefs"]
    check("reference keeps 1 US ton = 2,000 lbs",
          "1 US ton = 2,000 lbs" in refs, refs)
    check("reference adds 1 tonne = 2,204.62 lbs",
          "1 tonne = 2,204.62 lbs" in refs, refs)
    check("reference no longer says a bare ton is 2,000 lbs",
          '"1 ton = 2,000 lbs"' not in refs, refs)


def check_rate(data):
    section("3. Rate Calculator")
    default = data["pageDefault"]
    check("page default keeps the documented minimum rate", num(default["rate"]) == 123,
          "rate=%r" % (default["rate"],))
    check("page default keeps the documented recommended rate", num(default["recommended"]) == 154,
          "recommended=%r" % (default["recommended"],))
    check("page default billable hours are 70", num(default["hours"]) == 70,
          "hours=%r" % (default["hours"],))
    check("page default monthly need is $8,571", num(default["monthly"]) == 8571,
          "monthly=%r" % (default["monthly"],))

    worked = data["workedExample"]
    check("worked example minimum is $111", num(worked["rate"]) == 111,
          "rate=%r" % (worked["rate"],))
    check("worked example monthly need is $7,733", num(worked["monthly"]) == 7733,
          "monthly=%r" % (worked["monthly"],))
    check("worked example billable hours are 70", num(worked["hours"]) == 70,
          "hours=%r" % (worked["hours"],))
    check("worked example recommended is $139", num(worked["recommended"]) == 139,
          "recommended=%r" % (worked["recommended"],))

    forty = data["fortyHours"]
    check("40 working hours raise billable hours to 112", num(forty["hours"]) == 112,
          "hours=%r" % (forty["hours"],))
    check("40 working hours give $77/h", num(forty["rate"]) == 77,
          "rate=%r" % (forty["rate"],))

    zero = data["zeroBuffer"]
    check("0% tax buffer gives $86/h", num(zero["rate"]) == 86,
          "rate=%r" % (zero["rate"],))

    hundred = data["hundredBuffer"]
    check("100% tax buffer shows no rate", hundred["rate"] == "\u2014",
          "rate=%r" % (hundred["rate"],))
    check("100% tax buffer validates instead of dividing by zero",
          "below 100%" in hundred["sub"], "sub=%r" % (hundred["sub"],))
    joined = " ".join(str(v) for v in hundred.values())
    check("100% tax buffer produces no Infinity or NaN",
          "Infinity" not in joined and "NaN" not in joined, joined)


def check_retirement(data):
    section("4. Retirement Calculator")
    default = data["pageDefault"]
    nominal = num(default["nominal"])
    real = num(default["real"].split("Worth ")[1].split(" in today")[0])
    check("nominal balance is present and positive", nominal > 0)
    check("today's-dollar balance is smaller than nominal", real < nominal,
          "%r vs %r" % (real, nominal))
    check("income card shows future dollars",
          abs(num(default["nominalIncome"]) - round(nominal * 0.04 / 12)) <= 1,
          "%r vs %r" % (default["nominalIncome"], nominal * 0.04 / 12))
    check("income card shows today's purchasing power separately",
          abs(num(default["realIncome"]) - round(real * 0.04 / 12)) <= 1,
          "%r vs %r" % (default["realIncome"], real * 0.04 / 12))
    check("the two income figures are distinguished",
          num(default["realIncome"]) < num(default["nominalIncome"]),
          "%r vs %r" % (default["realIncome"], default["nominalIncome"]))
    check("contributions and growth are unchanged",
          num(default["contribution"]) == 500 * 12 * 35
          and abs(num(default["growth"]) - (nominal - 20000 - 210000)) <= 1,
          "%r / %r" % (default["contribution"], default["growth"]))

    flat = data["zeroInflation"]
    check("0% inflation makes both income figures equal",
          num(flat["nominalIncome"]) == num(flat["realIncome"]),
          "%r vs %r" % (flat["nominalIncome"], flat["realIncome"]))

    retired = data["alreadyRetired"]
    check("retiring today shows the starting savings",
          num(retired["nominal"]) == 20000, retired["nominal"])
    check("retiring today still shows income",
          num(retired["nominalIncome"]) == round(20000 * 0.04 / 12),
          retired["nominalIncome"])

    blank = data["blankInputs"]
    joined = " ".join(str(v) for v in blank.values())
    check("blank inputs produce no NaN or Infinity",
          "NaN" not in joined and "Infinity" not in joined, joined)


def check_ev(data):
    section("5. EV vs. Gas Cost Calculator")
    for name in ("blankMpg", "zeroMpg", "negativeMpg", "invalidBoth"):
        res = data[name]
        check(name + " does not invent a 1 MPG fuel cost",
              res["gasYear"] == "\u2014" and res["evYear"] == "\u2014",
              "gas=%r ev=%r" % (res["gasYear"], res["evYear"]))
        check(name + " shows no fabricated savings",
              res["savings"] == "\u2014", res["savings"])
        check(name + " explains the MPG input",
              "MPG" in res["sub"] and "0 MPG" in res["sub"], res["sub"])
        check(name + " shows no payback or dollar figure", "$" not in res["sub"], res["sub"])

    required = {
        "blankMiles": "miles you drive a year",
        "zeroMiles": "miles you drive a year",
        "negativeMiles": "miles you drive a year",
        "blankGas": "gas price per gallon",
        "negativeGas": "gas price per gallon",
        "blankKwh": "kWh per 100 miles",
        "zeroKwh": "kWh per 100 miles",
        "shareBlank": "from 0 to 100",
        "shareNegative": "from 0 to 100",
        "shareOver": "from 0 to 100",
        "blankElec": "My home charging is free",
        "publicOnlyNoPublic": "public fast-charging price",
        "mixedMissingHome": "My home charging is free",
        "mixedMissingPublic": "public fast-charging price",
        "freeThenUnchecked": "My home charging is free"
    }
    for name, needle in required.items():
        res = data[name]
        check(name + " writes no cost from a missing input",
              res["gasYear"] == "\u2014" and res["evYear"] == "\u2014"
              and res["gasMile"] == "\u2014" and res["evMile"] == "\u2014",
              "gas=%r ev=%r" % (res["gasYear"], res["evYear"]))
        check(name + " invents no saving or payback",
              res["savings"] == "\u2014", res["savings"])
        check(name + " names the missing input", needle in res["sub"], res["sub"])
        check(name + " asks without a dollar amount", "$" not in res["sub"],
              res["sub"])

    valid = {
        "publicOnlyNoHomePrice": (1620, 220, "Extra yearly fuel cost"),
        "homeOnlyNoPublic": (612, 788, "Estimated yearly savings"),
        "mixedValid": (1170, 230, "Estimated yearly savings"),
        "freeHomePublicCharged": (810, 590, "Estimated yearly savings")
    }
    for name, (ev_year, saving, label) in valid.items():
        res = data[name]
        check(name + " calculates the EV cost", num(res["evYear"]) == ev_year,
              res["evYear"])
        check(name + " keeps the gas cost", num(res["gasYear"]) == 1400,
              res["gasYear"])
        check(name + " calculates the saving", num(res["savings"]) == saving,
              res["savings"])
        check(name + " keeps the right label", label in res["label"], res["label"])
    check("free home charging says public charging is still charged",
          "Public charging is still charged" in
          data["freeHomePublicCharged"]["sub"],
          data["freeHomePublicCharged"]["sub"])
    check("free charging disables the home price field",
          data["freeCharging"]["homeDisabled"] is True,
          data["freeCharging"]["homeDisabled"])
    check("free charging keeps the entered price while disabled",
          data["freeChargingWithRate"]["homeValue"] == "0.3",
          data["freeChargingWithRate"]["homeValue"])
    check("free charging with a typed rate is still disabled",
          data["freeChargingWithRate"]["homeDisabled"] is True)
    check("ticking free charging disables the field",
          data["freeTickOnly"]["homeDisabled"] is True)
    check("unticking free charging restores the field and its validation",
          data["freeThenUnchecked"]["homeDisabled"] is False
          and data["freeThenUnchecked"]["gasYear"] == "\u2014")
    check("an ordinary paid rate leaves the field enabled",
          data["pageDefault"]["homeDisabled"] is False)
    flat = " ".join(str(v) for res in data.values() for v in res.values())
    check("no invalid case leaks NaN or Infinity",
          "NaN" not in flat and "Infinity" not in flat)

    electricity = {
        "blankElec": "My home charging is free",
        "zeroElec": "genuinely free",
        "negativeElec": "negative",
        "publicBlank": "public fast-charging price",
        "publicNegative": "public fast-charging price"
    }
    for name, needle in electricity.items():
        res = data[name]
        check(name + " shows no fabricated costs",
              res["gasYear"] == "\u2014" and res["evYear"] == "\u2014"
              and res["gasMile"] == "\u2014" and res["evMile"] == "\u2014",
              "gas=%r ev=%r" % (res["gasYear"], res["evYear"]))
        check(name + " shows no fabricated savings",
              res["savings"] == "\u2014", res["savings"])
        check(name + " shows no dollar amount or payback",
              "$" not in res["sub"], res["sub"])
        check(name + " names the invalid electricity input",
              needle in res["sub"], res["sub"])
        check(name + " keeps the neutral label",
              res["label"] == "Estimated yearly savings with an EV", res["label"])
    check("blank electricity offers the free-charging tick",
          "per kWh" in data["blankElec"]["sub"], data["blankElec"]["sub"])
    check("zero electricity is not treated as an ordinary paid rate",
          "Tick" in data["zeroElec"]["sub"], data["zeroElec"]["sub"])
    check("negative electricity is rejected as not a rate",
          "negative price" in data["negativeElec"]["sub"],
          data["negativeElec"]["sub"])
    check("public price names the public share",
          "20% of your charging is public" in data["publicBlank"]["sub"],
          data["publicBlank"]["sub"])
    check("invalid MPG wins over invalid electricity",
          "MPG" in data["invalidBoth"]["sub"]
          and "electricity" not in data["invalidBoth"]["sub"],
          data["invalidBoth"]["sub"])

    free = data["freeCharging"]
    check("explicit free charging gives a $0 EV fuel cost",
          num(free["evYear"]) == 0, free["evYear"])
    check("explicit free charging keeps the gas cost",
          num(free["gasYear"]) == 1400, free["gasYear"])
    check("explicit free charging shows the full saving",
          num(free["savings"]) == 1400, free["savings"])
    check("explicit free charging states the $0 assumption",
          "$0/kWh" in free["sub"] and "as you selected" in free["sub"], free["sub"])
    check("explicit free charging still shows payback",
          "3.6 years" in free["sub"], free["sub"])

    mixed = data["freeChargingWithRate"]
    check("free charging overrides an entered positive price",
          num(mixed["evYear"]) == 0, mixed["evYear"])
    check("free charging says the entered price is ignored",
          "box is ticked" in mixed["sub"] and "ignored" in mixed["sub"],
          mixed["sub"])

    normal = data["pageDefault"]
    check("worked example gas cost is $1,400", num(normal["gasYear"]) == 1400,
          normal["gasYear"])
    check("worked example EV cost is $612", num(normal["evYear"]) == 612,
          normal["evYear"])
    check("worked example saving is $788", num(normal["savings"]) == 788,
          normal["savings"])
    check("worked example keeps the savings label",
          "savings" in normal["label"], normal["label"])
    check("worked example payback is 6.3 years",
          "6.3 years" in normal["sub"], normal["sub"])
    check("worked example per-mile costs are $0.12 / $0.05",
          normal["gasMile"] == "$0.12" and normal["evMile"] == "$0.05",
          "%r / %r" % (normal["gasMile"], normal["evMile"]))

    public = data["publicCharging"]
    check("all public charging costs $1,620", num(public["evYear"]) == 1620,
          public["evYear"])
    check("negative saving is labelled as an extra cost",
          "Extra yearly fuel cost" in public["label"], public["label"])
    check("negative saving is shown honestly, not as an absolute",
          num(public["savings"]) == 220, public["savings"])
    check("negative saving is not styled as a win",
          "green" not in public["savingsClass"], public["savingsClass"])
    check("negative saving says the EV costs more",
          "more to fuel" in public["sub"] and "never pays back" in public["sub"],
          public["sub"])

    even = data["breakEven"]
    check("equal fuel costs show a $0 difference",
          num(even["savings"]) == 0 and even["label"] == "Fuel cost difference",
          "%r / %r" % (even["savings"], even["label"]))



def row_year(rows, label):
    """Read one '<label> ... $N/yr' row out of the rendered breakdown."""
    i = rows.find(">" + label + "</div>")
    if i < 0:
        return None
    m = re.search(r"\$([\d,]+)/yr", rows[i:])
    return num(m.group(1)) if m else None


def message_number(text, pattern):
    m = re.search(pattern, text)
    return num(m.group(1)) if m else None


def check_rentbuy(data):
    """P2.27: hand-derived values for whole, fractional and boundary terms."""
    section("6. Rent vs. Buy Calculator")
    whole = data["wholeYear"]
    eight = data["eightYears"]
    frac = data["fractionalYear"]
    months = data["fractionalMonths"]
    half = data["halfYear"]
    term = data["payOffTerm"]
    near = data["nearPayOffTerm"]

    check("7 years still costs $150,097 to buy",
          abs(num(whole["buy"]) - 150097) <= 1, whole["buy"])
    check("7 years still costs $153,826 to rent",
          abs(num(whole["rent"]) - 153826) <= 1, whole["rent"])
    check("7 years still favours buying", whole["winner"].strip() == "Buying",
          whole["winner"])
    check("7 years is stated with its period and saving",
          whole["label"].strip() == "7" and "over 7 years" in whole["sub"],
          "%r / %r" % (whole["label"], whole["sub"]))
    saving = message_number(whole["sub"], r"\$([\d,]+)")
    check("the 7-year saving equals the difference in net cost",
          saving is not None
          and abs(saving - abs(num(whole["buy"]) - num(whole["rent"]))) <= 1,
          "%r vs %r" % (saving, abs(num(whole["buy"]) - num(whole["rent"]))))

    check("8 whole years still buys for $164,519",
          abs(num(eight["buy"]) - 164519) <= 1, eight["buy"])
    check("8 whole years still rents for $177,303",
          abs(num(eight["rent"]) - 177303) <= 1, eight["rent"])

    check("7.5 years buys for $157,426",
          abs(num(frac["buy"]) - 157426) <= 1, frac["buy"])
    check("7.5 years rents for $165,641",
          abs(num(frac["rent"]) - 165641) <= 1, frac["rent"])
    check("7.5 years is shown as 7.5 years",
          frac["label"].strip() == "7.5" and "over 7.5 years" in frac["sub"],
          "%r / %r" % (frac["label"], frac["sub"]))
    check("the 7.5-year saving matches the two net costs",
          abs(message_number(frac["sub"], r"\$([\d,]+)")
              - abs(num(frac["buy"]) - num(frac["rent"]))) <= 1, frac["sub"])
    check("7.5 years is not billed as a full eighth year",
          num(frac["buy"]) < num(eight["buy"]) - 5000
          and num(frac["buy"]) < 160000,
          "%r vs %r" % (frac["buy"], eight["buy"]))
    check("half a year on top of 7 years adds $7,329",
          abs(num(frac["buy"]) - num(whole["buy"]) - 7329) <= 2,
          "%r - %r" % (num(frac["buy"]), num(whole["buy"])))

    check("7.3 years buys for $154,522",
          abs(num(months["buy"]) - 154522) <= 1, months["buy"])
    check("7.3 years rents for $160,933",
          abs(num(months["rent"]) - 160933) <= 1, months["rent"])
    check("a fractional month is counted, not rounded up",
          abs(num(months["buy"]) - num(whole["buy"]) - 4425) <= 2,
          "%r - %r" % (num(months["buy"]), num(whole["buy"])))

    check("half a year buys for $44,853",
          abs(num(half["buy"]) - 44853) <= 1, half["buy"])
    check("half a year rents for $10,447",
          abs(num(half["rent"]) - 10447) <= 1, half["rent"])

    check("the 30-year loan term still buys for $263,327",
          abs(num(term["buy"]) - 263327) <= 1, term["buy"])
    check("the 30-year loan term still rents for $727,011",
          abs(num(term["rent"]) - 727011) <= 1, term["rent"])
    check("29.5 years buys for $268,288",
          abs(num(near["buy"]) - 268288) <= 1, near["buy"])
    check("29.5 years rents for $716,161",
          abs(num(near["rent"]) - 716161) <= 1, near["rent"])

    flat = " ".join(str(v) for res in data.values() for v in res.values())
    check("rent vs. buy produces no NaN or Infinity",
          "NaN" not in flat and "Infinity" not in flat, flat[:200])


def check_tco(data):
    """P2.27: hand-derived values for whole, fractional and boundary terms."""
    section("7. True Cost of Ownership Calculator")
    whole = data["wholeYear"]
    six = data["sixYears"]
    frac = data["fractionalYear"]
    months = data["fractionalMonths"]
    minimum = data["minimum"]
    near = data["fourThreeQuarter"]
    decade = data["decade"]
    blank = data["blankYears"]

    def total(res):
        return message_number(res["perMonthSub"], r"or \$([\d,]+) total")

    def monthly(res):
        return message_number(res["perMonthSub"], r"\$([\d,]+)/month")

    names = ("Depreciation", "Loan interest", "Insurance", "Maintenance",
             "Fuel")

    check("5 years still costs $8,864 a year",
          abs(num(whole["perYear"]) - 8864) <= 1, whole["perYear"])
    check("5 years still totals $44,320", abs(total(whole) - 44320) <= 1,
          whole["perMonthSub"])
    check("5 years still costs $739 a month",
          abs(monthly(whole) - 739) <= 1, whole["perMonthSub"])
    check("5-year depreciation is still $3,720 a year",
          abs(row_year(whole["rows"], "Depreciation") - 3720) <= 1,
          "%r" % (row_year(whole["rows"], "Depreciation"),))
    check("5-year loan interest is still $1,044 a year",
          abs(row_year(whole["rows"], "Loan interest") - 1044) <= 1,
          "%r" % (row_year(whole["rows"], "Loan interest"),))
    rows = [row_year(whole["rows"], name) for name in names]
    check("every cost row is rendered", None not in rows, "%r" % (rows,))
    check("the five rows sum to the yearly figure",
          None not in rows and abs(sum(rows) - num(whole["perYear"])) <= 3,
          "%r vs %r" % (rows, whole["perYear"]))
    check("the yearly figure is the total over 5 years",
          abs(total(whole) - num(whole["perYear"]) * 5) <= 2,
          "%r vs %r" % (total(whole), num(whole["perYear"])))

    check("6 whole years still costs $8,316 a year",
          abs(num(six["perYear"]) - 8316) <= 1, six["perYear"])
    check("6 whole years still totals $49,896",
          abs(total(six) - 49896) <= 1, six["perMonthSub"])

    check("5.5 years costs $8,565 a year",
          abs(num(frac["perYear"]) - 8565) <= 1, frac["perYear"])
    check("5.5 years totals $47,108", abs(total(frac) - 47108) <= 1,
          frac["perMonthSub"])
    check("5.5 years is shown as 5.5 years",
          "over 5.5 years" in frac["perMonthSub"], frac["perMonthSub"])
    check("the yearly figure divides by the real 5.5 years",
          abs(num(frac["perYear"]) * 5.5 - total(frac)) <= 3,
          "%r x 5.5 vs %r" % (num(frac["perYear"]), total(frac)))
    check("5.5-year depreciation is $3,516 a year",
          abs(row_year(frac["rows"], "Depreciation") - 3516) <= 1,
          "%r" % (row_year(frac["rows"], "Depreciation"),))
    check("5.5-year loan interest is $949 a year",
          abs(row_year(frac["rows"], "Loan interest") - 949) <= 1,
          "%r" % (row_year(frac["rows"], "Loan interest"),))
    check("5.5-year running costs stay proportional",
          row_year(frac["rows"], "Insurance") == 1400
          and row_year(frac["rows"], "Maintenance") == 900
          and row_year(frac["rows"], "Fuel") == 1800, frac["rows"])
    check("5.5 years sits between 5 and 6 years",
          total(whole) < total(frac) < total(six),
          "%r / %r / %r" % (total(whole), total(frac), total(six)))

    check("the one-year minimum costs $12,895 a year",
          abs(num(minimum["perYear"]) - 12895) <= 1, minimum["perYear"])
    check("the one-year minimum totals $12,895",
          abs(total(minimum) - 12895) <= 1, minimum["perMonthSub"])
    check("the one-year minimum is $1,075 a month",
          abs(monthly(minimum) - 1075) <= 1, minimum["perMonthSub"])

    check("1.25 years costs $12,292 a year",
          abs(num(months["perYear"]) - 12292) <= 1, months["perYear"])
    check("1.25 years totals $15,365", abs(total(months) - 15365) <= 1,
          months["perMonthSub"])
    check("1.25-year depreciation is $6,440 a year",
          abs(row_year(months["rows"], "Depreciation") - 6440) <= 1,
          "%r" % (row_year(months["rows"], "Depreciation"),))
    check("1.25-year loan interest is $1,752 a year",
          abs(row_year(months["rows"], "Loan interest") - 1752) <= 1,
          "%r" % (row_year(months["rows"], "Loan interest"),))

    check("4.75 years costs $9,015 a year",
          abs(num(near["perYear"]) - 9015) <= 1, near["perYear"])
    check("4.75 years totals $42,820", abs(total(near) - 42820) <= 1,
          near["perMonthSub"])

    check("10 years costs $7,053 a year",
          abs(num(decade["perYear"]) - 7053) <= 1, decade["perYear"])
    check("10 years totals $70,528", abs(total(decade) - 70528) <= 1,
          decade["perMonthSub"])
    check("interest stops at the end of the 60-month term",
          abs(num(decade["perYear"]) * 10 - total(decade)) <= 2,
          "%r x 10 vs %r" % (num(decade["perYear"]), total(decade)))

    check("a blank period still means the documented 5 years",
          abs(num(blank["perYear"]) - 8864) <= 1
          and "over 5 years" in blank["perMonthSub"], blank["perMonthSub"])

    for name, years in (("wholeYear", 5), ("sixYears", 6),
                        ("fractionalYear", 5.5),
                        ("fractionalMonths", 1.25), ("minimum", 1),
                        ("fourThreeQuarter", 4.75), ("decade", 10),
                        ("blankYears", 5)):
        res = data[name]
        check(name + " total agrees with its yearly figure",
              abs(total(res) - num(res["perYear"]) * years) <= 2,
              "%r vs %r x %r" % (total(res), num(res["perYear"]), years))

    flat = " ".join(str(v) for res in data.values() for v in res.values())
    check("ownership cost produces no NaN or Infinity",
          "NaN" not in flat and "Infinity" not in flat, flat[:200])


def check_leasebuy(data):
    """P2.29: the automatic resale curve and the part-month balance."""
    section("8. Lease vs. Buy Calculator")
    whole = data["wholeYear"]
    one = data["oneYear"]
    frac = data["fractionalYear"]
    short = data["shortFraction"]
    noSigning = data["shortNoSigning"]
    months = data["fractionalMonths"]
    manual = data["manualResaleFractionalMonths"]
    term = data["loanTermEnd"]
    past = data["pastLoanTerm"]
    blank = data["blankYears"]

    check("3 whole years still costs $18,818 to buy",
          abs(num(whole["buy"]) - 18818) <= 1, whole["buy"])
    check("3 whole years still costs $18,200 to lease",
          abs(num(whole["lease"]) - 18200) <= 1, whole["lease"])
    check("3 whole years still favours leasing by $618",
          whole["winner"].strip() == "Leasing"
          and "about $618" in whole["sub"],
          "%r / %r" % (whole["winner"], whole["sub"]))
    check("3 whole years is still labelled 3 years",
          whole["label"].strip() == "3" and "over 3 years" in whole["sub"],
          "%r / %r" % (whole["label"], whole["sub"]))

    check("1 whole year costs $8,885 to buy and $7,400 to lease",
          abs(num(one["buy"]) - 8885) <= 1
          and abs(num(one["lease"]) - 7400) <= 1,
          "%r / %r" % (one["buy"], one["lease"]))

    check("3.5 years costs $20,466 to buy",
          abs(num(frac["buy"]) - 20466) <= 1, frac["buy"])
    check("3.5 years costs $20,900 to lease",
          abs(num(frac["lease"]) - 20900) <= 1, frac["lease"])
    check("3.5 years now favours buying",
          frac["winner"].strip() == "Buying", frac["winner"])
    check("the 3.5-year saving is $434, the corrected difference",
          abs(message_number(frac["sub"], r"\$([\d,]+)")
              - abs(num(frac["buy"]) - num(frac["lease"]))) <= 1,
          frac["sub"])
    check("3.5 years is labelled 3.5 years",
          frac["label"].strip() == "3.5" and "over 3.5 years" in frac["sub"],
          "%r / %r" % (frac["label"], frac["sub"]))
    check("3.5 years is no longer billed as a fourth full year",
          num(frac["buy"]) <= 20500, frac["buy"])

    check("half a year costs $4,487 to buy and $4,700 to lease",
          abs(num(short["buy"]) - 4487) <= 1
          and abs(num(short["lease"]) - 4700) <= 1,
          "%r / %r" % (short["buy"], short["lease"]))
    check("half a year takes half of the first-year 20% drop",
          abs(num(short["buy"]) - 4487) <= 1
          and num(short["buy"]) < 7987, short["buy"])

    check("3.3 years costs $19,819 to buy",
          abs(num(months["buy"]) - 19819) <= 1, months["buy"])
    check("3.3 years costs $19,820 to lease",
          abs(num(months["lease"]) - 19820) <= 1, months["lease"])
    check("3.3 years is labelled 3.3 years",
          months["label"].strip() == "3.3", months["label"])

    check("a manual resale at 3.3 years costs $19,780 to buy",
          abs(num(manual["buy"]) - 19780) <= 1, manual["buy"])
    check("a manual resale keeps the prorated part-month balance",
          abs(num(manual["buy"])
              - (3500 + 24406.81 - (20000 - 11872.69))) <= 2,
          manual["buy"])

    check("no switch from the short period applied a full year",
          num(frac["buy"]) < num(one["buy"]) + 13000, frac["buy"])

    check("5 years pays the loan off and costs $24,081 to buy",
          abs(num(term["buy"]) - 24081) <= 1, term["buy"])
    check("5 years costs $29,000 to lease",
          abs(num(term["lease"]) - 29000) <= 1, term["lease"])
    check("6 years costs $25,557 to buy",
          abs(num(past["buy"]) - 25557) <= 1, past["buy"])
    check("past the 60-month term only depreciation continues",
          abs((num(past["buy"]) - num(term["buy"]))
              - (16399.15 - 14923.23)) <= 2,
          "%r vs %r" % (num(past["buy"]), num(term["buy"])))

    check("a blank period still means one year",
          abs(num(blank["buy"]) - 8885) <= 1
          and abs(num(blank["lease"]) - 7400) <= 1, blank["sub"])

    check("the lease signing cost is charged once, not per year",
          abs((num(short["lease"]) - 450 * 12 * 0.5) - 2000) <= 1,
          short["lease"])
    check("the purchase down payment is carried in full, not prorated",
          abs((num(short["buy"])
               - (616.3337 * 6 - (31500 - 28789.2715))) - 3500) <= 2,
          short["buy"])
    check("the lease signing cost is not prorated",
          abs((num(short["lease"]) - num(noSigning["lease"])) - 2000) <= 1,
          "%r vs %r" % (short["lease"], noSigning["lease"]))
    check("the lease cost prorates the final partial month",
          abs(num(months["lease"]) - (2000 + 450 * 12 * 3.3)) <= 1
          and abs(num(months["lease"]) - 19550) > 1
          and abs(num(months["lease"]) - 20000) > 1,
          months["lease"])

    check("the corrected resale flips the 3.5-year verdict",
          whole["winner"].strip() == "Leasing"
          and frac["winner"].strip() == "Buying"
          and num(frac["buy"]) < num(frac["lease"])
          and num(whole["buy"]) > num(whole["lease"]),
          "%r %r / %r %r" % (whole["winner"], whole["buy"],
                             frac["winner"], frac["buy"]))

    flat = " ".join(str(v) for res in data.values() for v in res.values())
    check("lease vs. buy produces no NaN or Infinity",
          "NaN" not in flat and "Infinity" not in flat, flat[:200])


def check_carpayment(data):
    """P2.31: the car payment's tax basis and the over-funded guard."""
    section("9. Car Payment Calculator")
    default = data["defaults"]
    worked = data["workedExample"]
    workedSix = data["workedExampleSixPct"]
    basis = data["taxBasis"]
    basisRate = data["taxBasisDefaultRate"]
    over = data["overFunded"]
    bigDown = data["bigDownPayment"]
    zero = data["zeroFinanced"]
    zeroTrade = data["zeroFinancedByTrade"]
    zeroRate = data["zeroRate"]
    shorter = data["shorterTerm"]
    again = data["validAgain"]

    check("the default deal still shows $634 a month",
          abs(monthly(default["payment"]) - 634) <= 1, default["payment"])
    check("the default deal still finances $32,100",
          abs(num(default["loan"]) - 32100) <= 1, default["loan"])
    check("the default deal still costs $5,946 of interest",
          abs(num(default["interest"]) - 5946) <= 1, default["interest"])
    check("the default deal still totals $43,046",
          abs(num(default["total"]) - 43046) <= 1, default["total"])

    check("the worked example taxes $1,680 and finances $26,680",
          abs(num(worked["loan"]) - 26680) <= 1, worked["loan"])
    check("the worked example still shows $527 a month",
          abs(monthly(worked["payment"]) - 527) <= 1, worked["payment"])
    check("the worked example still costs $4,942 of interest",
          abs(num(worked["interest"]) - 4942) <= 1, worked["interest"])
    check("the worked example at a 6% rate shows $516 a month",
          abs(monthly(workedSix["payment"]) - 516) <= 1,
          workedSix["payment"])
    check("the worked example at a 6% rate costs $4,268 of interest",
          abs(num(workedSix["interest"]) - 4268) <= 1,
          workedSix["interest"])
    check("the 6% example costs $527 a month at the 6.9% default rate",
          abs(monthly(worked["payment"])
              - monthly(workedSix["payment"])) >= 10
          and monthly(worked["payment"]) > monthly(workedSix["payment"]),
          "%r vs %r" % (worked["payment"], workedSix["payment"]))

    check("$30,000 with a $5,000 trade at 8% finances $25,400",
          abs(num(basis["loan"]) - 25400) <= 1, basis["loan"])
    check("the trade-in saves the full-price tax instead of the net tax",
          abs(num(basis["loan"])
              - (30000 + 2400 - 2000 - 5000)) <= 1
          and abs(num(basis["loan"])
                  - (30000 + 1840 - 2000 - 5000)) > 1,
          basis["loan"])
    check("the trade-in case costs $491 a month at 6%",
          abs(monthly(basis["payment"]) - 491) <= 1, basis["payment"])
    check("the trade-in case costs $4,063 of interest at 6%",
          abs(num(basis["interest"]) - 4063) <= 1, basis["interest"])
    check("the trade-in case costs $502 a month at the 6.9% default rate",
          abs(monthly(basisRate["payment"]) - 502) <= 1,
          basisRate["payment"])

    for name, res in (("over-funded deal", over),
                      ("$25,000 down on a $20,000 car", bigDown)):
        check(name + " is rejected with a placeholder payment",
              res["payment"].strip() == "\u2014", res["payment"])
        check(name + " shows no negative loan, interest or total",
              res["loan"].strip() == "\u2014"
              and res["interest"].strip() == "\u2014"
              and res["total"].strip() == "\u2014",
              "%r / %r / %r" % (res["loan"], res["interest"],
                                res["total"]))
        check(name + " explains that the inputs exceed the price",
              "more than the price plus sales tax" in res["sub"],
              res["sub"])

    check("the over-funded deal names the down payment and the tax total",
          "$25,000" in over["sub"] and "$21,200" in over["sub"],
          over["sub"])
    check("the $25,000 down payment on a $20,000 car is rejected",
          "more than the price plus sales tax" in bigDown["sub"],
          bigDown["sub"])

    for name, res in (("the over-funded deal", over),
                      ("the $25,000 down payment", bigDown)):
        check(name + " shows no stale true monthly cost",
              "True monthly cost" not in res["own"], res["own"])
        check(name + " pauses the true cost card",
              "True cost is paused" in res["own"], res["own"])
        check(name + " shows no negative true cost",
              "$-" not in res["own"], res["own"])

    check("a zero balance is accepted at $0 a month",
          monthly(zero["payment"]) == 0, zero["payment"])
    check("a zero balance costs $0 of interest",
          num(zero["interest"]) == 0, zero["interest"])
    check("a zero balance shows a $0 loan",
          num(zero["loan"]) == 0, zero["loan"])
    check("a zero balance still charges the full down payment and trade-in",
          abs(num(zero["total"]) - (0 + 21200 + 0)) <= 1, zero["total"])
    check("a zero balance keeps the true cost instead of pausing it",
          "True monthly cost" in zero["own"]
          and "True cost is paused" not in zero["own"], zero["own"])
    check("a zero balance with 6.9% adds only the running costs",
          abs(num(re.search(r"True monthly cost: \$([\d,]+)", zero["own"])
                      .group(1).replace(",", ""))
              - (120 + 150 + 800 / 12 + 200 / 12)) <= 1,
          zero["own"])
    check("a trade-in that exactly covers price plus tax is accepted",
          monthly(zeroTrade["payment"]) == 0
          and abs(num(zeroTrade["total"]) - 21200) <= 1
          and "True monthly cost" in zeroTrade["own"],
          "%r / %r" % (zeroTrade["payment"], zeroTrade["total"]))

    check("a 0% rate divides the balance by the term",
          abs(monthly(zeroRate["payment"]) - 333) <= 1,
          zeroRate["payment"])
    check("a 0% rate costs $0 of interest",
          num(zeroRate["interest"]) == 0, zeroRate["interest"])
    check("a 0% rate on $20,000 finances the whole price",
          abs(num(zeroRate["loan"]) - 20000) <= 1, zeroRate["loan"])

    check("a 24-month term shows $1,199 a month",
          abs(monthly(shorter["payment"]) - 1199) <= 1, shorter["payment"])
    check("a 24-month term costs $1,969 of interest",
          abs(num(shorter["interest"]) - 1969) <= 1, shorter["interest"])

    check("a valid deal works again after an invalid one",
          abs(monthly(again["payment"]) - 634) <= 1
          and "True monthly cost" in again["own"]
          and "paused" not in again["own"],
          "%r / %r" % (again["payment"], again["own"][:120]))

    carp = open(os.path.join(ROOT, "car-payment-calculator.html"),
                encoding="utf-8").read()
    check("the car page still taxes the full vehicle price",
          "var taxAmt=price*(taxR/100);" in carp)
    check("the car how-to step no longer taxes only the difference",
          "plus sales tax on the difference" not in carp)
    check("the car how-to step says the tax is on the full price",
          "Sales tax here is charged on the full price" in carp)
    check("the car page guards a negative financed amount",
          "if(loan<0){" in carp)
    check("the car page never clamps a negative loan silently",
          "Math.max(0,loan)" not in carp and "Math.abs(loan)" not in carp)
    check("the car page pauses the true cost while the deal is invalid",
          "True cost is paused" in carp)


def check_source():
    """Guards for the copy and labels that the behaviour checks cannot see."""
    section("Source copy and labels")
    rate = open(os.path.join(ROOT, "rate-calculator.html"), encoding="utf-8").read()
    check("rate page labels the hours input as working hours",
          "Working hours per week" in rate)
    check("rate page no longer calls the same input billable hours",
          "Billable hours per week" not in rate)
    check("rate FAQ copy matches its structured data",
          rate.count("about 18 billable hours") == 2,
          "found %d" % rate.count("about 18 billable hours"))

    ev = open(os.path.join(ROOT, "ev-vs-gas-cost-calculator.html"),
              encoding="utf-8").read()
    check("EV page no longer falls back to 1 MPG",
          "num('mpg')||1" not in ev)
    check("EV page keeps an honest extra-cost label",
          "Extra yearly fuel cost with the EV" in ev)
    check("EV page has an explicit free-charging control",
          'id="freeCharge"' in ev)
    check("EV page explains the free-charging scenario",
          "My home charging is free" in ev)
    check("EV page states that no EV cost is shown for an unknown price",
          "No EV cost or saving is shown" in ev)
    check("EV page disables the home price while free charging is ticked",
          "elecInput.disabled=freeCharge" in ev)
    check("EV page styles a disabled input", "input:disabled" in ev)
    check("EV page says free charging disables the home price field",
          "disables the home price field" in ev)
    check("EV page explains the public share range", "from 0 to 100" in ev)
    check("EV page no longer clamps the public share silently",
          "Math.min(100,Math.max(0,num('pubShare')))" not in ev)
    check("EV page says public charging is still charged",
          "Public charging is still charged" in ev)

    rvb = open(os.path.join(ROOT, "rent-vs-buy-calculator.html"),
               encoding="utf-8").read()
    check("rent-vs-buy splits the period into a part-year",
          "var partYear=years-fullYears;" in rvb)
    check("rent-vs-buy still amortizes whole months plus a part-month",
          "for(var m=0;m<fullMonths;m++)" in rvb and "if(partMonth>0){" in rvb)
    check("rent-vs-buy no longer loops once per whole year of tax",
          "for(var y=0;y<years;y++)" not in rvb)
    check("rent-vs-buy no longer loops once per whole year of rent",
          "for(var ry=0;ry<years;ry++)" not in rvb)
    check("rent-vs-buy keeps closing costs one-time",
          "closingCostsBuy=price*0.03" in rvb)
    check("rent-vs-buy keeps selling costs one-time",
          "sellingCostsBuy=futureHomeValue*0.06" in rvb)
    check("rent-vs-buy explains the part-year model",
          "A part-year is charged as part of a year" in rvb)

    tco = open(os.path.join(ROOT, "true-cost-of-ownership-calculator.html"),
               encoding="utf-8").read()
    check("ownership page prorates the partial depreciation year",
          "depRates[Math.min(fullYears,depRates.length-1)]*partYear" in tco)
    check("ownership page no longer loops once per whole year",
          "for(var y=0;y<years;y++)" not in tco)
    check("ownership page counts a part-month of interest",
          "if(partMonth>0){ totalInterest+=balance*mRate*partMonth; }" in tco)
    check("ownership page keeps running costs linear in years",
          "var totalInsurance=insurance*years" in tco)
    check("ownership page divides by the real period",
          "var perYear=totalCost/years" in tco)
    check("ownership page explains the part-year model",
          "A part-year is charged as part of a year" in tco)

    unit = open(os.path.join(ROOT, "unit-converter.html"), encoding="utf-8").read()
    check("unit page no longer gives a short ton the metric factor",
          '"ton":0.001' not in unit and '"metric ton":0.001' not in unit)

    ret = open(os.path.join(ROOT, "retirement-calculator.html"),
               encoding="utf-8").read()
    check("retirement page labels the future-dollar income",
          "Est. monthly income, future $" in ret)
    check("retirement page labels the today's-dollar income",
          "Est. monthly income, today's $" in ret)

    debt = open(os.path.join(ROOT, "debt-payoff-planner.html"),
                encoding="utf-8").read()
    check("debt page no longer prints the raw month cap as a payoff",
          "'Debt-free in</span><b>'+res.months" not in debt)
    check("debt page explains a payment that misses the interest",
          "does not cover the interest being charged" in debt)

    lvb = open(os.path.join(ROOT, "lease-vs-buy-calculator.html"),
               encoding="utf-8").read()
    check("lease page splits the resale curve into a part-year",
          "var wholeYears = Math.max(0, Math.floor(years));" in lvb)
    check("lease page prorates the next year's depreciation rate",
          "rates[Math.min(wholeYears,rates.length-1)]*partYear" in lvb)
    check("lease page no longer loops once per whole year of resale",
          "for(var y=0;y<years;y++)" not in lvb)
    check("lease page amortizes whole months plus a part-month",
          "var partInterest=balance*mRate*partMonth;" in lvb)
    check("lease page no longer takes a full extra monthly payment",
          "for(var m=0;m<monthsHeld;m++)" not in lvb)
    check("lease page keeps the signing and down payments one-time",
          "var totalLeaseCost = leaseDown + (leasePayment*12*years);" in lvb
          and "var totalBuyCost = buyDown + totalLoanPaid - equity;" in lvb)
    check("lease page explains the part-year model",
          "A part-year is charged as part of a year." in lvb)
    check("lease page explains the prorated final month",
          "prorated rather than charged as a full monthly payment" in lvb)
    check("lease page defines no holding-period clamp",
          "Math.min(15" not in lvb and "Math.max(1," not in lvb)


def main():
    data = run_harness()
    check_source()
    check_debt(data["debt"])
    check_unit(data["unit"])
    check_rate(data["rate"])
    check_retirement(data["ret"])
    check_ev(data["ev"])
    check_rentbuy(data["rentbuy"])
    check_tco(data["tco"])
    check_leasebuy(data["leasebuy"])
    check_carpayment(data["carpayment"])

    print("\n%d checks passed, %d failed" % (len(PASSES), len(FAILURES)))
    if FAILURES:
        for failure in FAILURES:
            print("FAIL " + failure)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
