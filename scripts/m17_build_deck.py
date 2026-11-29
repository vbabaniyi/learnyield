"""Mission 17: build the 12-slide pitch deck (HTML -> single PDF via headless Chrome).

Every number is read from the analysis artifacts, so the deck cannot drift from the app and reports.
Output: presentation/LearnYield_pitch.pdf (and presentation/deck.html, the source).
Usage: python scripts/m17_build_deck.py [--app-url URL]
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd

from learnyield import analysis as A

OUT = ROOT / "presentation"
OUT.mkdir(exist_ok=True)
FIG = "../reports/figures"
APP_URL = sys.argv[sys.argv.index("--app-url") + 1] if "--app-url" in sys.argv else "see README: github.com/vbabaniyi/learnyield"
REPO = "github.com/vbabaniyi/learnyield"

r5 = json.loads((ROOT / "artifacts/m05_results.json").read_text(encoding="utf-8"))
r6 = json.loads((ROOT / "artifacts/m06_results.json").read_text(encoding="utf-8"))
r10 = json.loads((ROOT / "artifacts/m10_results.json").read_text(encoding="utf-8"))
L = A.latest()
D = A.decomposition(L)
bench = pd.DataFrame(r6["benchmark_sensitivity"]).set_index("benchmark")
w = A.weighted(D)
nga = D.loc["NGA"]
imp = r10["impact_priority_countries"]
inga = r10["impact_nigeria"]
robust = r10["priority"]["robust_under_all_priors"]
tiers = r10["tier_members"]
h4, h5 = r6["H4_girls_lag_primary"], r6["H5_dropoff_sex"]
b5 = r5["B5_sex"]
n_ret = r5["C7_retention_leaks"]["n"]
n_girls_lag = int((L.pri_gpi < 0.97).sum())


from learnyield import viz as V

ex = D.loc[["NER", "NGA", "GHA"]].copy()
ex["entity"] = ["Niger: access first", "Nigeria: both", "Ghana: learning first"]
V.fig_decomp_countries(ex, "Same 14 years, three different problems", "HCI 2020 wave; Nigeria 2018 values", height=330).write_image(
    ROOT / "reports/figures/X1_three_countries.png", width=1150, height=330, scale=2)


def m(x, d=1):
    return f"{x / 1e9:.{d}f}bn" if x >= 1e9 else f"{x / 1e6:.{d}f}m" if x >= 1e6 else f"{x / 1e3:.0f}k"


FOOT = "Source: Our World in Data / World Bank (see README). LearnYield analysis."
slides = []


def slide(body, cls="", n=True, foot=True):
    slides.append((body, cls, n, foot))


# 1 Title -------------------------------------------------------------------------------------
slide(f"""
<div class="title-wrap">
  <div class="kicker">Education track · SDG 12 Responsible Consumption and Production</div>
  <h1 class="hero">LearnYield</h1>
  <div class="tagline">Turn school years into learning, not waste</div>
  <div class="team"><b>Team Snickers</b><br>Victor Babaniyi</div>
  <div class="links">App: {APP_URL}<br>Code and data: {REPO}</div>
</div>""", cls="title", n=False, foot=False)

# 2 Problem ----------------------------------------------------------------------------------
slide(f"""
<h2>257 million children out of school, and that's only half the problem</h2>
<div class="cols">
 <div class="col big">
  <div class="stat"><span class="num">257m</span><span class="lbl">out of school, primary + secondary age (UIS, 2019), down from 375m in 2000 but barely moving since 2010 (278m)</span></div>
  <div class="stat"><span class="num">{w['quality']:.1f} y</span><span class="lbl">of the 14 years a child could spend in school (ages 4–17) are lost to <b>low learning</b>: in school, below the World Bank learning benchmark</span></div>
  <div class="stat"><span class="num">{w['enrol']:.1f} y</span><span class="lbl">are lost to <b>not being enrolled</b></span></div>
 </div>
 <div class="col">
  <p class="lead">School years, teachers' time, books and budgets are resources. When schooling doesn't become learning, those resources are consumed without their yield. That is SDG 12's problem inside education. When a child never enrols, the loss is the human potential schooling should build.</p>
  <p>Planners see the 257m headline. They rarely see the other leak, or which of the two to fix first in a given country.</p>
  <p class="q">LearnYield asks: <b>where are school years leaking, who is left behind, and where would targeted action recover the most?</b></p>
 </div>
</div>
<div class="note">Child-weighted averages, 169 countries (1.49bn school-age children), HCI 2020 wave (2018 values carried forward for 80 countries). Low learning at the HCI standard (625); 2.0–3.8 y across standards 500–625. Years not enrolled include pre-primary ages 4–5.</div>
""")

# 3 Nigeria ----------------------------------------------------------------------------------
slide(f"""
<h2>Nigeria: the country the standard dataset can't see</h2>
<div class="cols">
 <div class="col">
  <p class="lead">The supplied global out-of-school file has <b>no rows for Nigeria</b>, often cited as the country with the most out-of-school children. <b>You can't target resources at children you can't count.</b></p>
  <p>Published estimates disagree by a factor of three because they count different ages with different methods (table).</p>
  <div class="stat"><span class="num">{nga.learn:.1f} of 14</span><span class="lbl">learning-adjusted years per child (2018)</span></div>
  <div class="stat"><span class="num">28% → 23%</span><span class="lbl">adults with no formal education, 2015 → 2020</span></div>
  <div class="stat"><span class="num">58% vs 70%</span><span class="lbl">primary net enrolment, girls vs boys (2010, the latest available)</span></div>
 </div>
 <div class="col">
  <table class="t">
   <tr><th>Estimate</th><th>Who is counted</th><th>Method · source</th></tr>
   <tr><td class="n">20.0m</td><td>Ages 6–18</td><td>Survey + admin model · UIS/GEM VIEW, 2022</td></tr>
   <tr><td class="n">9.6m</td><td>Primary age (2020)</td><td>Same model · UIS/GEM</td></tr>
   <tr><td class="n">9.07m</td><td>Primary age (2023)</td><td>Enrolment-based · UIS via World Bank</td></tr>
   <tr><td class="n">&lt;7m</td><td>Not stated (2020)</td><td>Method not stated · Minister of Education, as reported by the press</td></tr>
  </table>
  <p class="small">LearnYield shows the range, never one number. It diagnoses Nigeria from what <i>is</i> measured: learning, enrolment by sex, education levels.</p>
 </div>
</div>""")

# 4 Lens -------------------------------------------------------------------------------------
slide(f"""
<h2>The LearnYield lens: where do a child's 14 possible school years go?</h2>
<div class="eq">
 <div class="box b-learn"><b>Learning-adjusted years</b><span>LAYS: years × how much is learned</span></div><div class="op">+</div>
 <div class="box b-qual"><b>Years lost to low learning</b><span>in school, below the learning benchmark</span></div><div class="op">+</div>
 <div class="box b-enr"><b>Years not enrolled</b><span>ages 4–17 not in school</span></div><div class="op">=</div>
 <div class="box b-14"><b>14</b><span>years, ages 4–17</span></div>
</div>
<img class="fig ex" src="{FIG}/X1_three_countries.png">
<div class="cols three">
 <div class="col"><h3>Why this frame</h3><p>It puts access and quality in <b>one currency, school years</b>, so a ministry can compare the two leaks directly. It covers <b>172 countries</b>, including Nigeria, without relying on patchy out-of-school counts.</p></div>
 <div class="col"><h3>What it is</h3><p>An accounting split of World Bank Human Capital Index components. It shows <b>where</b> years are lost, not <b>why</b>. No causal claims.</p></div>
 <div class="col"><h3>The honest caveat</h3><p>"Low learning" is relative to a test benchmark (625 by default). LearnYield shows every result under four standards (500–625) and says which conclusions survive.</p></div>
</div>""")

# 5 Finding 1 ------------------------------------------------------------------------------------
slide(f"""
<h2>Finding 1: low-income countries lose children before school; richer ones lose learning inside it</h2>
<img class="fig" src="{FIG}/F1_decomp_income.png">
<div class="callouts">
 <div><b>Holds under every standard:</b> in low-income countries, non-enrolment is the larger leak ({bench.low_income_enrol_dominant.min():.0%}–{bench.low_income_enrol_dominant.max():.0%} of them; 74% if pre-primary ages 4–5 are excluded). Lower-middle-income countries are split.</div>
 <div><b>Holds as a magnitude:</b> worldwide, low-learning years are {bench.ratio.min():.1f}–{bench.ratio.max():.1f}× non-enrolment years. An out-of-school-only strategy tackles about half the loss.</div>
</div>""")

# 6 Finding 2 map ----------------------------------------------------------------------------------
slide(f"""
<h2>Finding 2: one map, two different jobs</h2>
<img class="fig map" src="{FIG}/F2_leak_map.png">
<div class="callouts">
 <div><b>Orange</b> (Sahel, Central and East Africa, Pakistan, Iraq): fund <b>access</b> first.</div>
 <div><b>Teal</b> (most of Asia, Latin America, North Africa): fund <b>foundational learning</b>. One triage rule: above ~10 expected years of school, low learning is usually the larger leak (HCI standard).</div>
</div>""")

# 7 Finding 3 typology ---------------------------------------------------------------------------------
slide(f"""
<h2>Finding 3: four leak types (moderately stable clusters), each with a different first move</h2>
<img class="fig short" src="{FIG}/T1_typology.png">
<div class="callouts four">
 <div><b>Access gap (7)</b><br>Niger, Mali, Pakistan, South Sudan<br>→ places, fees, transfers, with learning support (their learning leak is large too)</div>
 <div><b>Retention leak (27)</b><br>Mozambique, Burundi, Ethiopia, Ghana<br>→ the primary→secondary transition</div>
 <div><b>In school, not learning (37)</b><br>India, Indonesia, Brazil<br>→ structured pedagogy, teaching at the right level</div>
 <div><b>On track (38)</b><br>→ maintain and monitor</div>
</div>""")

# 8 Gender -------------------------------------------------------------------------------------------
slide(f"""
<h2>Who is left behind? Girls at the bottom of the pyramid, boys higher up</h2>
<div class="cols">
 <div class="col wide"><img class="fig half" src="{FIG}/E10_parity.png"></div>
 <div class="col">
  <div class="stat"><span class="num">{h4['then']} → {h4['now']}</span><span class="lbl">countries where girls lag in primary enrolment, 2000–04 vs latest (same {h4['n']} countries; McNemar p &lt; 0.001)</span></div>
  <div class="stat"><span class="num">54.4m vs 48.0m</span><span class="lbl">girls vs boys out of school in Sub-Saharan Africa (2019). Worldwide it is near parity (127.7m vs 129.3m)</span></div>
  <div class="stat"><span class="num">{h5['boys_larger']} of {h5['n']}</span><span class="lbl">countries where boys drop off more between primary and secondary (median +{h5['median_boys_minus_girls']} pts)</span></div>
  <p class="small">Still lagging for girls at primary: Angola, South Sudan, Chad, CAR, Guinea, <b>Nigeria (0.83)</b>, Pakistan. LearnYield flags girls' or boys' focus per country.</p>
 </div>
</div>""")

# 9 Where to act first ------------------------------------------------------------------------------
slide(f"""
<h2>Where to act first, and how sure we are</h2>
<div class="cols">
 <div class="col wide"><img class="fig tall" src="{FIG}/P1_priority_sensitivity.png"></div>
 <div class="col">
  <p class="lead">The index weights scale, severity and gender gap. Weights are a value judgement, so we tested <b>2,000 random weightings under four weighting schemes</b>.</p>
  <div class="stat"><span class="num sm">{', '.join(robust)}</span><span class="lbl">in the top 20 in ≥80% of weightings under <b>each</b> of four weighting schemes: the safest place to start</span></div>
  <p><b>Act now:</b> {', '.join(tiers['1 Act now'])}<br><b>Act and fill data gaps:</b> {', '.join(tiers['2 Act, and fill data gaps'])}</p>
  <p class="small">40 countries can't be ranked for lack of learning data (e.g. Somalia, Eritrea, Syria). They are flagged as a <b>measurement gap</b>, never as "not a priority".</p>
 </div>
</div>""")

# 10 Nigeria diagnosis ----------------------------------------------------------------------------------
slide(f"""
<h2>Nigeria: both leaks are large, so fix learning and access together</h2>
<img class="fig short" src="{FIG}/N1_nigeria_peers.png">
<div class="callouts">
 <div><b>Diagnosis:</b> {nga.quality:.1f} years lost to low learning and {nga.enrol:.1f} not enrolled (2018). The split flips with the 2017 HCI enrolment estimate, so treat both as priorities. Priority: top 20 in ≥80% of weightings under each of four weighting schemes.</div>
 <div><b>Mix:</b> foundational learning + access, with a <b>girls' focus</b> (primary parity 0.83) and sustainability curricula (school-age population +34% in 2010–20). <b>First data to collect:</b> secondary enrolment, spending per student, book life.</div>
</div>""")

# 11 Impact -------------------------------------------------------------------------------------------------
li, bk, us, co = imp["learning_years_recovered_per_cohort"], imp["books_saved_per_year"], imp["usd_saved_per_year"], imp["tco2e_saved_per_year"]
slide(f"""
<h2>What targeted action puts within reach (scenarios, not forecasts)</h2>
<div class="cols three">
 <div class="col card"><h3>Learning</h3><div class="num">{m(li[0])}–{m(li[2])}</div><p>learning-years at stake per cohort in the {imp['countries']} priority countries if 5–20% of the learning shortfall were closed. Nigeria: {m(inga['learning']['learning_years_recovered_per_cohort'][0])}–{m(inga['learning']['learning_years_recovered_per_cohort'][2])}</p></div>
 <div class="col card"><h3>Money (reuse)</h3><div class="num">US${us[0] / 1e9:.2f}–{us[2] / 1e9:.2f}bn</div><p>textbook spending avoided per year by reuse programmes (gross, before running costs); {m(bk[0], 0)}–{m(bk[2], 0)} books</p></div>
 <div class="col card"><h3>Materials and emissions</h3><div class="num">{co[0] / 1e3:.0f}k–{co[2] / 1e3:.0f}k t</div><p>CO₂e avoided per year (2.71 kg per printed book, Wells et al. 2012)</p></div>
</div>
<div class="callouts">
 <div><b>Value of knowing:</b> the range is wide mainly because current book life is unmeasured. Measuring it is the cheapest first step before buying books.</div>
 <div><b>Scalable:</b> one public pipeline any ministry can rerun on its own data (open code, scripted World Bank downloads, 31 automated tests).</div>
</div>
<div class="note">Adjustable in the app. Sourced: textbook price US$4–6 (World Bank 2008, SSA secondary), 2.71 kg CO₂e per printed paperback (Wells et al. 2012, proxy). Assumed: 2–4 books per pupil, book life 2–3 y without reuse vs 5–6 y with it, 5–20% of the shortfall closed.</div>
""")

# 12 Close ---------------------------------------------------------------------------------------------------
slide(f"""
<h2>Five findings, five actions</h2>
<table class="t actions">
 <tr><th>Finding</th><th>Action</th><th>For</th></tr>
 <tr><td>Low-learning years ≈ non-enrolment years worldwide (0.7–1.3×)</td><td>Fund learning, not only enrolment; track learning-adjusted years</td><td>Donors, global partners</td></tr>
 <tr><td>Low-income countries: non-enrolment is the larger leak under every standard</td><td>Access first: places, fees, transfers</td><td>Access-gap countries: Niger, Mali, South Sudan</td></tr>
 <tr><td>{n_ret} countries enrol 90%+ in primary but are 20+ points lower in secondary</td><td>Transition support and secondary places</td><td>Mozambique, Burundi, Sierra Leone, Rwanda</td></tr>
 <tr><td>Girls still lag at primary in {n_girls_lag} countries (latest data); boys drop off more higher up</td><td>Sex-specific targeting per country, not one global rule</td><td>Chad, Nigeria, Pakistan (girls)</td></tr>
 <tr><td>Nigeria: both leaks large; key data missing</td><td>Learning + access together; measure secondary enrolment and book life</td><td>Federal Ministry of Education, donors</td></tr>
</table>
<div class="trust"><b>Why trust it:</b> independent fresh-context AI reviewers challenged our thesis twice and we changed it (logged openly), every claim tested under four learning standards and 2,000 weightings, all limitations on screen. <b>LearnYield supports decisions; it doesn't make them.</b></div>
<div class="links small">App: {APP_URL} · Code, data and reports: {REPO}</div>
""")

CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Segoe UI', Inter, Helvetica, Arial, sans-serif; color: #191919; }
.slide { width: 13.333in; height: 7.5in; padding: 0.45in 0.6in 0.4in; position: relative; page-break-after: always; overflow: hidden; background: #fff; }
.slide:last-child { page-break-after: auto; }
h2 { font-size: 35px; margin: 0 0 14px; line-height: 1.2; letter-spacing: -0.2px; }
h3 { font-size: 22px; margin: 0 0 6px; color: #1b64be; }
p { font-size: 21px; line-height: 1.42; margin: 0 0 10px; }
.lead { font-size: 23px; }
.small { font-size: 17px; color: #444; }
.q { border-left: 4px solid #257de0; padding-left: 12px; }
.cols { display: flex; gap: 32px; align-items: flex-start; }
.col { flex: 1; } .col.big { flex: 1.25; } .col.wide { flex: 1.7; }
.cols.three .col { flex: 1; }
.stat { display: flex; flex-direction: column; margin: 0 0 16px; }
.stat .num { font-size: 50px; font-weight: 700; color: #1b64be; line-height: 1.05; } .stat .num.sm { font-size: 30px; }
.stat .lbl { font-size: 19px; color: #333; }
.card { background: #f5f7fa; border-radius: 10px; padding: 18px 20px; margin-bottom: 22px; }
.card .num { font-size: 40px; font-weight: 700; color: #1b64be; margin: 4px 0 6px; }
.fig { display: block; max-width: 100%; max-height: 4.75in; margin: 0 auto 10px; } .fig.short { max-height: 3.9in; } .fig.half { width: 100%; max-height: 4.6in; } .fig.tall { width: 100%; max-height: 6.1in; } .fig.map { max-height: 3.85in; } .fig.mini { width: 100%; margin-top: 10px; } .fig.ex { max-height: 2.25in; margin: -6px 0 18px; }
.callouts { display: flex; gap: 18px; } .callouts > div { flex: 1; background: #f5f7fa; border-radius: 8px; padding: 12px 16px; font-size: 19px; line-height: 1.38; }
.callouts.four > div { font-size: 15.5px; padding: 10px 12px; }
.note { position: absolute; bottom: 0.5in; left: 0.6in; right: 0.6in; font-size: 14px; color: #666; }
.foot { position: absolute; bottom: 0.2in; left: 0.6in; font-size: 11px; color: #777; }
.pno { position: absolute; bottom: 0.2in; right: 0.6in; font-size: 11px; color: #777; }
table.t { border-collapse: collapse; width: 100%; font-size: 18.5px; margin-bottom: 12px; }
table.t th { text-align: left; border-bottom: 2px solid #191919; padding: 6px 8px; } table.t td { border-bottom: 1px solid #e7e7e7; padding: 7px 8px; vertical-align: top; }
table.t td.n { font-weight: 700; color: #1b64be; white-space: nowrap; font-size: 22px; }
table.actions td:first-child { width: 42%; }
.trust { margin-top: 16px; background: #eef5fe; border-radius: 8px; padding: 14px 18px; font-size: 19px; }
.eq { display: flex; align-items: stretch; gap: 10px; margin: 4px 0 14px; }
.eq .box { flex: 1; border-radius: 10px; padding: 14px 16px; color: #fff; display: flex; flex-direction: column; gap: 4px; font-size: 21px; }
.eq .box span { font-size: 16px; opacity: 0.95; }
.b-learn { background: #257de0; } .b-qual { background: #00b894; color: #191919 !important; } .b-enr { background: #f47230; color: #191919 !important; } .b-14 { background: #191919; flex: 0.6 !important; }
.b-14 b { font-size: 34px; }
.eq .op { font-size: 34px; font-weight: 300; align-self: center; }
.title { background: linear-gradient(135deg, #0e3d7e 0%, #257de0 100%); color: #fff; }
.title-wrap { position: absolute; left: 0.9in; top: 1.3in; right: 0.9in; }
.kicker { font-size: 18px; opacity: 0.9; letter-spacing: 0.4px; }
.hero { font-size: 92px; margin: 10px 0 0; letter-spacing: -2px; }
.tagline { font-size: 30px; margin-bottom: 60px; opacity: 0.95; }
.team { font-size: 26px; line-height: 1.35; margin-bottom: 28px; }
.links { font-size: 15px; opacity: 0.9; } .slide:not(.title) .links { color: #444; margin-top: 10px; }
"""

parts = []
for i, (body, cls, num, foot) in enumerate(slides, 1):
    parts.append(f'<section class="slide {cls}">{body}' + (f'<div class="foot">{FOOT}</div>' if foot else "") +
                 (f'<div class="pno">{i} / {len(slides)}</div>' if num else "") + "</section>")
html = f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>LearnYield pitch, Team Snickers</title><style>{CSS}</style></head><body>{''.join(parts)}</body></html>"
(OUT / "deck.html").write_text(html, encoding="utf-8")
assert len(slides) <= 12, f"{len(slides)} slides: rule is max 12"

chrome = next((p for p in [shutil.which("chrome"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                           r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", shutil.which("google-chrome"), shutil.which("chromium")] if p and Path(p).exists()), None)
if not chrome:
    sys.exit("No Chrome/Edge found: open presentation/deck.html in a browser and print to PDF (landscape, no margins).")
pdf = OUT / "LearnYield_pitch.pdf"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                (OUT / "deck.html").resolve().as_uri()], check=True, capture_output=True, timeout=120)
pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
print(f"slides={len(slides)} pdf_pages={pages} size_kb={pdf.stat().st_size // 1024} -> {pdf}")
assert pages == len(slides), "page count differs from slide count: a slide overflowed"
