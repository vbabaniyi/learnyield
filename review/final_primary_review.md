# Final primary review: LearnYield (deck, script, Q&A, app)

Reviewer: independent (applied statistics / education economics / hackathon judge). Scope: presentation/deck.html,
presentation_script.md, judges_questions.md, demo_guide.md, README.md and the app pages, checked against artifacts/*.json and
data/processed/*.parquet. Checks were run with .venv/Scripts/python.exe. pytest: 31 passed (24 s), including the app
AppTests. I did not open PLANS.md, DECISIONS.md or any other review/final_* file.

## Numbers re-derived (31 checked; 27 match exactly or to rounding)

| Claim (where) | Artifact / recomputation | Result |
|---|---|---|
| 257m out of school 2019; 375m in 2000; 278m in 2010 (slide 2, script) | raw OOS World rows: 129.33+127.72; 172.12+203.24; 138.18+140.29 | Reproduced |
| 54.4m girls vs 48.0m boys SSA 2019; world 127.7 vs 129.3 (slide 8) | raw "Sub-Saharan Africa (WB)" 2019 | Reproduced |
| 3.8 y low learning, 2.9 y not enrolled, 169 countries, 1.49bn children (slide 2) | weighted mean from country_latest: 3.804 / 2.850, n=169, 1.487bn | Reproduced |
| Ratio 0.7-1.3x; low-income enrolment-dominant 95-100% (slides 5, 12) | m06 benchmark_sensitivity 0.70-1.33; 0.95-1.00 | Reproduced (1.33 rounded down to 1.3) |
| Low-income: "six of the fourteen" not enrolled (script) | weighted 6.38 (n=20) | Reproduced |
| Niger 8.5 y not enrolled, Ghana 6 y low learning (script) | 8.50, 6.16 | Reproduced |
| Nigeria 5.0 LAYS, 5.2 low learning, 3.8 not enrolled (slides 3, 10) | 5.04 / 5.15 / 3.81 (sums to 14) | Reproduced |
| Nigeria 58% vs 70%, GPI 0.83, 2010 | 58.1 / 69.9, 0.831, pri_year 2010 | Reproduced |
| Nigeria no formal education 28% -> 23% | raw basic_edu_share 2015/2020 | Reproduced |
| Nigeria school-age pop +34% 2010-20 | 0.340 | Reproduced |
| 34 -> 14 of same 110, McNemar p<0.001 (slide 8) | recomputed 110 / 34 / 14; m06 p=1.1e-5 | Reproduced (but see M4) |
| 91 of 125, median +1.3 (slide 8) | m06 H5 | Reproduced |
| 19 countries with primary >=90% and drop-off >=20 (slide 7) | recomputed: 20 incl. Bermuda, 19 excl. | Reproduced (but see M3) |
| "19 countries lose 20+ enrolment points" (slide 12) | drop-off >=20: 48 of 125; matcher retention flag: 42 | DOES NOT MATCH |
| Typology 7/27/37/38 (slide 7) | m10 centroids | Reproduced (covers 109 of 172 only) |
| Robust five Angola, Mali, Niger, Nigeria, Yemen (slide 9) | m10 robust_under_all_priors | Reproduced (but see M2) |
| Tiers: Act now 6, fill gaps 5, 26 countries in tiers 1-3 | m10 tiers; decision_table | Reproduced |
| 40 unranked (slide 9) | m12 excluded n=40 | Reproduced |
| 6.6m-26.3m learning-years; Nigeria 1.3m-5.3m (slide 11) | m10 impact | Reproduced |
| 48m-241m books; US$0.19-1.45bn; 131k-653k t (slide 11) | m10 impact; Nigeria books recomputed by hand (21.51m students x 0.133/0.9/1.333) | Reproduced |
| "0.2 to 1.4 billion dollars" (script) | 0.193-1.447bn | Minor rounding error (1.45 -> 1.4) |
| Impact page in the app, default sliders, tiers 1-3 | Dc.impact with app defaults (q 10, books 4, life 2->5, price 5) | US$0.19-5.43bn, central 1.09bn; 131k-2.45m t (CONTRADICTS slide 11) |
| 22 SSA countries lack an OOS figure from 2015 (Q&A 2) | recomputed 22 (incl. Nigeria) | Reproduced |
| 2020 LAYS repeats 2018 for Nigeria + 19 (Q&A 3); 4.25 -> 5.04 | 20 carry-forwards; lays_2017/2018 | Reproduced |
| Stagnation null: median -0.05, p=0.11 (Q&A 8) | m06 H3 | Reproduced |
| Linear model error 0.66 y (Q&A 9) | m07 FS2 OLS MAE 0.657, n=88 | Reproduced |
| One cut-off ~10 years reproduces 99% (Q&A 6) | m06 625: 10.05, 0.988 (500: 13.94, 0.70) | Reproduced at 625 only |
| 31 automated tests | pytest: 31 passed | Reproduced |
| Nigeria 20m / 9.6m / 9.07m / <7m (slide 3) | data/external/SOURCES.md | Values match the register; the method attribution of <7m does not (M10) |

## Critical

### C1. No working public app link and no demo video in the submission
- Claim:
  - Slides 1 and 12: "App: see README".
  - README line 13: "Live app: _added after deployment_".
  - demo_guide uses `<app-url>`.
  - Brief: "Does the prototype actually work?" and all deliverables must be "publicly accessible".
  - Demo video is a required deliverable (<=10 MB).
- Why it fails: a judge reading the PDF cannot reach the app, and the README sends them to a placeholder. No video file is
  tracked in git. Technical Implementation and User Experience are scored on the prototype, so as submitted, two of six
  Day-1 criteria have nothing to click.
- Fix: deploy now. Put the literal URL on slide 1, slide 12, README line 13 and the demo guide. Rebuild the PDF. Record and
  compress the video, and check that it is under 10 MB.
- Reproduced: yes (absence verified with grep for an app URL and git ls-files for video files).

## Major

### M1. The Impact page in the app contradicts slide 11 by up to 3.7x
- Claim: slide 11 and the script say textbook reuse saves "US$0.19-1.45bn" and "131k-653k t" CO2e.
- Why it fails:
  - With its default sliders (4 books, life 2 -> 5 years), the Impact page gives a central value of US$1.09bn (deck
    central: 0.81bn) and a range of US$0.19-5.43bn and 131k-2.45m tCO2e.
  - The "high" case becomes 6 books per student with a 1-year baseline book life, via max(life0-1, 1). That is
    implausible.
  - The top metric of the page shows "Public spending on schooling not becoming learning: US$12.5bn/yr", although
    decision_framework.md says "never a headline".
  - The page says "recovered" where the deck says "at stake".
  - A judge who opens this page in the demo sees numbers that contradict the slide.
- Fix:
  - Set the defaults to the deck central case (3 books, 2 -> 5).
  - Build low/high from the same fixed triplets as m10.
  - Move the US$12.5bn into an expander.
  - Use "at stake" throughout.
- Reproduced: yes.

### M2. Script: "Five countries stay in the top 20 every time"
- Claim: script slide 9. The deck and README say "top 20 under every weighting scheme".
- Why it fails:
  - The rule is "top 20 in at least 80% of 2,000 draws, under each of four priors".
  - Under the uniform prior: Nigeria 95.9%, Mali 95.1%, Yemen 98.5%. Nigeria p95 rank is exactly 20. Only Angola is at
    100%.
  - Scale and severity are both functions of LAYS and carry 80% of the default weight, so the robustness is partly
    built in.
  - Three of the five (Angola, Yemen, Nigeria) have a missing component.
  - Nigeria gender component uses 2010 parity data.
- Fix: say "top 20 in at least 80% of weightings under all four schemes (Nigeria 96%)".
- Reproduced: yes (decision_table.share_top20).

### M3. The 19-country retention figure is misused, with wrong examples
- Claim:
  - Slide 7: "Retention leak (27) ... 19 countries enrol 90%+ in primary but 20+ points fewer in secondary".
  - Script: "like Mozambique and Ethiopia".
  - Slide 12: "19 countries lose 20+ enrolment points" for "Mozambique, Burundi, Ethiopia, Ghana".
- Why it fails:
  - 48 of 125 countries have a drop-off of 20 points or more, and the matcher flags 42. The 19 is only the subset with
    primary NER of 90% or more.
  - Ethiopia (84.6%) and Ghana (86.2%) are NOT in the 19.
  - The 19 include India, Morocco, the Philippines, Malaysia and the Dominican Republic, which belong to other clusters.
  - Some drop-off values are old (Nicaragua 2010, India 2013).
- Fix:
  - Slide 12: "48 countries lose 20+ points".
  - Slide 7: name members that are actually in the 19 (Mozambique, Burundi, Rwanda), or use the cluster centroid
    (about 47 points).
- Reproduced: yes.

### M4. "Girls still lag at primary in 14 countries" understates the gap, and "today" is not today
- Claim: slide 12 says 14 countries. The script says "In 2000 ... 34 countries. Today it is 14".
- Why it fails:
  - The 14 counts only the 110-country balanced panel. Across all countries with data, 22 have a primary GPI below 0.97.
  - Angola, South Sudan and CAR are the three worst. Slide 8 names them as lagging, but none of them is in the 14.
  - "Latest" values span 2010-2019 (median 2017), and Nigeria is from 2010.
- Fix: "14 of 110 countries with data in both periods (22 overall); latest data 2010-2019".
- Reproduced: yes.

### M5. Chad is listed as an access-gap country (slide 12, row 2)
- Why it fails: in m10, Chad is typed Retention leak, with Retention as its primary intervention. The access-gap cluster
  is CAR, Liberia, Mali, Niger, Pakistan, Sudan and South Sudan.
- Fix: use Pakistan or South Sudan.
- Reproduced: yes.

### M6. The SDG 12 framing calls non-enrolment "resources consumed without yield"
- Claim: script slide 2 and Q&A 15 say that "years lost to non-enrolment and low learning are resources consumed without
  that yield".
- Why it fails: a year in which a child is not enrolled consumes no school resources. Only the low-learning leak is
  consumption without yield. An education economist will catch this.
- Fix: "Low-learning years are resources consumed without yield. Non-enrolled years are capacity never used. They are
  two different wastes with two different fixes."
- Reproduced: n/a (logic).

### M7. "Years not enrolled" includes pre-primary ages 4-5, and is set beside the 257m (ages 6+)
- Why it fails:
  - 14 - EYS includes up to 2 years of pre-primary.
  - In the ages 6-17 variant (m06), the world enrolment leak falls from 2.85 to 2.06 y.
  - Low-income enrolment dominance falls from 95% to 74% (65% under the extreme bound).
  - So "holds under every standard" (slide 5) means every learning benchmark only.
  - No slide states the pre-primary inclusion.
- Fix: add one footnote to slide 4 or 5, and say "under every learning standard" in speech.
- Reproduced: yes.

### M8. "In middle-income countries the larger loss shifts to learning"
This appears in the script, the F1 figure title, and the slide 5 title ("others lose learning inside it").
- Why it fails:
  - Lower-middle income is a coin flip at 625: 48-49% of countries are enrolment-dominant.
  - At 550, 70% are enrolment-dominant. At 500, 84%.
  - At 500, high income is 73% enrolment-dominant.
  - The child-weighted bar (4.1 vs 3.5) is driven by India.
  - The report itself calls this group contested.
- Fix: "Low-income countries lose most years before school. Elsewhere it depends on the learning standard."
- Reproduced: yes.

### M9. The reuse scenario rests on an unsourced baseline that the cited source appears to contradict
- Why it fails:
  - The baseline book life of 2-3 years is unsourced.
  - The only cited source (World Bank WP 126) says 6-8 years is achievable and gives a 6-year target. The model reuse
    life of 5-6 years is at or below that.
  - The README data table says that WP 126 sources "book life (6-8 years)", which implies the scenario lives are sourced.
  - Price and life are secondary-SSA figures, applied to all enrolled students.
  - The CO2 factor is for a North American paperback.
  - In book-scarce priority systems, avoided purchases may not be a real counterfactual.
- Fix:
  - Correct the README row.
  - Label the materials card "illustrative, baseline book life assumed".
  - Lead slide 11 with learning-years.
- Reproduced: yes (arithmetic). The source content is checked only against the SOURCES.md quotes.

### M10. Nigeria "<7m": the method is attributed to the wrong statement
- Why it fails:
  - SOURCES.md row 4b: for the January 2020 minister figure, the method is "Not stated".
  - The births-minus-school-census description is from a spokesman in September 2022. Both come from one newspaper.
  - Slide 3, the script and Q&A 1 nevertheless present it as the method behind the <7m figure.
- Fix: "minister, 2020, method not stated; the ministry later described its method as births minus school census".
- Reproduced: yes (against the register).

### M11. Q&A overclaims on spending and on sub-national scalability
- Spending:
  - Q&A 9 and the README say that spending "added no predictive information beyond income".
  - m06 H6 is INCONCLUSIVE: the correlation with GDP is 0.95; the coefficient is 0.32, CI -0.72 to 1.36; spending was
    better in 72% of folds.
  - In m07, adding spending lowered MAE from 0.657 to 0.631.
  - Say "no detectable added information; spending and income cannot be separated in these data".
- Sub-national:
  - Q&A 12 says a ministry can swap in sub-national data "with the same pipeline".
  - No sub-national input path exists, and m01 lists sub-national analysis as infeasible.
- Reproduced: yes.

## Minor
1. The script says "0.2 to 1.4 billion dollars", but the artifact gives 1.447bn.
2. README line 21 still says "years in school without learning (EYS - LAYS)", contradicting the relabelling that
   review_resolution C1 records.
3. Slide 2 puts 3.8 > 2.9 in bold. That comparison holds only at 625; it flips at 550 (2.80 vs 2.85). Consider showing
   "2.0-3.8 y depending on the standard".
4. The 0.7-1.3x range reflects only the choice of benchmark. Excluding India and China, the enrolment leak is 3.25 y.
5. Typology:
   - Coverage is 109 of 172 countries and is not stated on slide 7. Nigeria is untyped.
   - k=6 has a higher median ARI and p10 than k=4, so calling k=4 "most stable" is inaccurate.
6. Tier 2 "fill data gaps" for Angola and Yemen comes only from the missing LAYS trend, which has zero weight.
7. South Africa "Act now" partly reflects a gap against boys in secondary (GPI 1.20). Have the answer ready.
8. App Country page: Nigeria shows "Larger leak: Low learning" (gap 1.34 y), while the deck says to treat both leaks as
   priorities.
9. Parity and drop-off inputs go back to 2010, and the deck does not flag their age.
10. Slide 12 says "all limitations on screen", but the deck omits pre-primary, the 80 EYS carry-forwards, typology
    coverage and stale parity data.

## Top fixes for the remaining hours
1. Deploy. Put the literal URL on slides 1 and 12, in the README and in the demo guide. Record the video under 10 MB and
   rebuild the PDF (C1).
2. Fix the 10-second factual errors: Chad (M5), "19 lose 20+" -> 48 and the Ethiopia/Ghana examples (M3),
   "14 countries" (M4), "every time" (M2), 1.4bn.
3. Align the Impact page defaults and high-case logic with slide 11 (M1).
4. Rewrite the SDG 12 line and Q&A 15 (M6), and soften the middle-income claim (M8).
5. Add footnotes for pre-primary (M7) and for the reuse baseline (M9).
6. Correct the Q&A wording on <7m, spending and sub-national data (M10, M11).

Version checked: commit 674f153. presentation/, app/ and README.md had no uncommitted changes when re-checked at the end
of this review.
