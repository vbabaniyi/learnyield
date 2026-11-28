import pandas as pd
import streamlit as st

from learnyield import analysis as A
from learnyield import viz as V
from services import data
from services.ui import chart

L = data.latest()
m6 = data.results("m06_results")
m7 = data.results("m07_results")
m10 = data.results("m10_results")

st.subheader("Evidence and methods", anchor=False)
section = st.segmented_control("Section", ["Required analyses", "Robustness", "Typology and index", "Prediction check", "Limitations and sources"],
                               default="Required analyses", key="ev_section")

if section == "Required analyses":
    topic = st.pills("Theme", ["Basic access", "Out of school", "Retention", "Learning", "Gender"], default="Basic access", key="ev_topic")
    if topic == "Basic access":
        chart(V.fig_world_no_edu(data.world_no_edu()), alt="World share with no formal education 1820-2020")
        chart(V.fig_top_no_edu(A.top_no_education(L, 15)), alt="Countries with the highest share with no formal education")
    elif topic == "Out of school":
        chart(V.fig_oos_regions(data.oos_aggregates()), alt="Out-of-school children by World Bank region 2000-2019")
        chart(V.fig_top_oos_rate(A.top_oos(L, 15, "oos_rate")), alt="Highest out-of-school rates")
        big = L[L.oos_year >= 2015].dropna(subset=["oos"]).nlargest(20, "oos")
        chart(V.fig_oos_sex(big, int((L.oos_year >= 2015).sum())), alt="Girls' share of out-of-school children, largest populations")
    elif topic == "Retention":
        chart(V.fig_dropoff_scatter(L), alt="Primary vs secondary net enrolment scatter")
        st.dataframe(A.retention_leaks(L).round(1), hide_index=True, alt="Retention-leak countries")
    elif topic == "Learning":
        chart(V.fig_lays_change(A.lays_change_17_20(L)), alt="Histogram of LAYS change 2017-2020")
        st.dataframe(A.lays_by_income(L).round(2), alt="LAYS by income group")
    elif topic == "Gender":
        chart(V.fig_parity(A.parity_summary(L)), alt="Countries where girls or boys lag, by level")
        h4 = m6["H4_girls_lag_primary"]
        st.markdown(f"Countries where girls lag at primary: **{h4['then']} → {h4['now']}** of the same {h4['n']} since 2000–04 "
                    f"(McNemar p = {h4['mcnemar_p']:.1e}). Boys drop off more between primary and secondary in "
                    f"{m6['H5_dropoff_sex']['boys_larger']} of {m6['H5_dropoff_sex']['n']} countries (median +{m6['H5_dropoff_sex']['median_boys_minus_girls']} pts).")

elif section == "Robustness":
    st.markdown("**Learning standard.** This matters most. H1 (worldwide, years lost to low learning exceed years not enrolled) "
                "flips at a 550 standard. Low-income countries stay enrolment-dominant under every standard.")
    st.dataframe(pd.DataFrame(m6["benchmark_sensitivity"]), hide_index=True, alt="Learning-standard sensitivity")
    st.markdown("**Other analytical choices** (HCI default standard 625). **H2** = which leak is larger depends on income group.")
    rob = pd.DataFrame(m6["H1_H2_robustness"])
    st.dataframe(rob, hide_index=True, alt="Robustness grid",
                 column_config={"variant": "Variant", "diff": "Quality − enrolment (years)", "ci_lo": "95% CI low", "ci_hi": "95% CI high",
                                "H1_holds": st.column_config.CheckboxColumn("H1 holds"),
                                "low_income_enrol_dominant": st.column_config.ProgressColumn("Low income: enrolment-dominant", format="percent", min_value=0, max_value=1),
                                "high_enrol_dominant": st.column_config.ProgressColumn("High income: enrolment-dominant", format="percent", min_value=0, max_value=1)})
    h3, h6 = m6["H3_lays_change"], m6["H6_spending_information"]
    st.markdown(f"- **Learning change 2017→2020:** median {h3['median']:+.2f} years (95% CI {h3['median_ci'][0]:+.2f} to {h3['median_ci'][1]:+.2f}), "
                f"p = {h3['wilcoxon_p']:.2f}: **no detectable change** (n = {h3['n']}).\n"
                f"- **Spending vs income:** adding spending per student to GDP changes cross-validated error from {h6['cv_mae_gdp']:.3f} to {h6['cv_mae_gdp_spend']:.3f}; "
                f"coefficient CI {h6['coef_ci95'][0]:+.2f} to {h6['coef_ci95'][1]:+.2f}; the two correlate at {h6['corr_log_gdp_log_spend']:.2f}. **The data cannot separate them.**\n"
                "- p-values are Holm-adjusted across the confirmatory tests.")
    st.image(str(data.ROOT / "reports/figures/P1_priority_sensitivity.png"), caption="Priority rank under 2,000 random weightings", alt="Rank ranges under random weights")

elif section == "Typology and index":
    st.image(str(data.ROOT / "reports/figures/T1_typology.png"), alt="Typology cluster profiles")
    diag = pd.DataFrame(m10["typology"]["diagnostics"])
    st.dataframe(diag, hide_index=True, alt="Cluster diagnostics")
    st.markdown("**Intervention rules:** Access if primary net enrolment < 85% or years not enrolled > years lost to low learning · "
                "Retention if drop-off ≥ 20 points · Foundational learning if ≥ 30% of expected schooling falls below the HCI benchmark · "
                "Reusable materials with foundational learning or retention, outside high-income countries · Sustainability curricula if "
                "school-age population grew ≥ 20% (2010–20) and learning is below the median.\n\n"
                "**Primary intervention** comes from the leak type: Access gap → Access · Retention leak → Retention · In school, not learning → "
                "Foundational learning · On track → Maintain and monitor. Untyped countries (no same-year primary/secondary enrolment) get it "
                "from the larger leak in years.")

elif section == "Prediction check":
    ex = pd.DataFrame(m7["experiments"]).pivot(index="feature_set", columns="model", values="mae")
    st.markdown(f"Can learning-adjusted years be predicted from income, enrolment and spending? Same {m7['n']} countries for every model; "
                "10-fold cross-validation × 20 repeats; mean absolute error in years (lower is better).")
    st.dataframe(ex.round(3), alt="Cross-validated error by feature set and model")
    st.markdown("- **Trees never beat linear regression** on the same information.\n"
                "- **Income and enrolment carry the information**; spending, adult education and parity add none.\n"
                "- Countries learning far below prediction: " + ", ".join(f"{v['entity']} ({v['resid']:+.1f})" for v in list(m7["hardest_countries"].values())[:6]))

else:
    st.markdown("""
**Main limitations**
- National averages only: no sub-national or within-country inequality beyond sex.
- The 14-year split is an accounting identity on HCI components. It attributes years; it does not explain causes.
- Years not enrolled include pre-primary ages 4–5; results for ages 6–17 are shown alongside.
- Learning-adjusted years rely on harmonised test scores whose test years vary by country; 2020 values repeat 2018 for 20 countries, and expected years repeat 2018 for 80.
- Primary-minus-secondary enrolment is a cross-sectional proxy, not a measured dropout rate.
- 40 countries can't be ranked (no learning data), including several fragile states.
- Impact figures are scenarios; only textbook price and CO₂e per book are sourced.

**Sources**: Our World in Data extracts (UNESCO UIS, World Bank HCI, Wittgenstein/OECD); World Bank API indicators (downloaded by script, with URL and date);
GEM Report World Education Blog (Sept 2022); World Bank Working Paper 126 (2008); Wells et al. (2012), *Journal of Industrial Ecology*. Full register:
`data/external/SOURCES.md` in the repository.
""")
