import streamlit as st

from learnyield import analysis as A
from learnyield import viz as V
from services import data
from services.ui import chart

L = data.latest()
D = data.decomposition()
m6 = data.results("m06_results")
m10 = data.results("m10_results")
w = A.weighted(D)
base = next(r for r in m6["H1_H2_robustness"] if r["variant"].startswith("Baseline"))
age617 = next(r for r in m6["H1_H2_robustness"] if r["variant"].startswith("Ages 6-17"))

st.subheader("Of 14 possible school years, the average child gets about 7 years of real learning", anchor=False)
st.markdown(
    "Every child could spend up to **14 years** in school between ages 4 and 17. LearnYield splits those years three ways, "
    "using World Bank Human Capital Index data for 172 countries: years that become **learning**, years **in school without learning**, "
    "and years **not enrolled**. The split tells a ministry or donor *which leak to fix first*, and that answer changes from country to country."
)

with st.container(horizontal=True):
    st.metric("Years that become learning", f"{w['learn']:.1f} of 14", border=True,
              help="Child-weighted average across 169 countries (1.49bn school-age children). Learning-Adjusted Years of School, HCI 2020.")
    st.metric("Years in school without learning", f"{w['quality']:.1f}", border=True,
              help="Expected years of school minus learning-adjusted years: schooling that does not turn into learning.")
    st.metric("Years not enrolled", f"{w['enrol']:.1f}", border=True,
              help="14 minus expected years of school (ages 4-17). Includes pre-primary ages 4-5.")
    st.metric("Countries where enrolment is the bigger leak", f"{(D.dominant_leak == 'Enrolment').sum()} of {len(D)}", border=True,
              help="All other countries lose more years inside school than outside it.")

chart(V.fig_decomp_income(A.decomposition_by_income(D)), alt="Stacked bars by income group splitting 14 school years into learning, years in school without learning, and years not enrolled")

st.markdown("#### Three findings that change what a planner should do")
c1, c2, c3 = st.columns(3)
with c1.container(border=True, height="stretch"):
    st.markdown("**1. The leak depends on development.**")
    st.markdown("In low-income countries most lost years are children **not enrolled** (6.4 of 14). In upper-middle and high-income "
                "countries, the loss is **inside the classroom**. This holds in all 9 robustness variants.")
with c2.container(border=True, height="stretch"):
    st.markdown("**2. Lower-middle-income countries are split.**")
    st.markdown("About half lose more to quality, half to enrolment: Nigeria, Pakistan, India, Bangladesh. "
                "This is where a one-size prescription misallocates most, so each country needs its own diagnosis.")
with c3.container(border=True, height="stretch"):
    st.markdown("**3. More money alone isn't the signal.**")
    st.markdown("Spending per student adds no measurable predictive information about learning beyond national income "
                "(cross-validated). The data can't separate the two, so LearnYield targets the *type* of leak, not the budget line.")

chart(V.fig_leak_map(L), alt="World map: orange where years not enrolled exceed years in school without learning, teal where the reverse")

with st.expander("How sure are we?", icon=":material/verified:"):
    st.markdown(
        f"- **Robust:** which leak dominates by income group (9 of 9 analysis variants).\n"
        f"- **Robust for school ages 6–17:** worldwide, years in school without learning ({age617['quality']:.1f}) exceed years not enrolled "
        f"({age617['enrol']:.1f}); 95% interval of the difference {age617['ci_lo']:.2f} to {age617['ci_hi']:.2f}.\n"
        f"- **Fragile for ages 4–17:** the margin ({base['diff']:.2f} years) disappears without India and China, "
        f"or if test-based learning is overstated by more than {m6['H1_breakeven_quality_overstatement']:.0%}.\n"
        "- The split is an **accounting identity** on HCI components (LAYS = expected years × test score ÷ 625). "
        "It shows where years are lost, not why. No causal claims are made anywhere in LearnYield."
    )
st.page_link("app_pages/country.py", label="Explore a country", icon=":material/arrow_forward:")
