import numpy as np
import pandas as pd
import streamlit as st

from learnyield import analysis as A
from learnyield import viz as V
from services import data
from services.ui import chart

L = data.latest()
D0 = data.decomposition()
m6 = data.results("m06_results")
bench = pd.DataFrame(m6["benchmark_sensitivity"]).set_index("benchmark")

st.subheader("The 257 million children out of school are half the story", anchor=False)
st.markdown(
    "Every child could spend up to **14 years** in school between ages 4 and 17. Using World Bank Human Capital Index data for "
    "172 countries, LearnYield splits those years into **learning-adjusted years**, years **lost to low learning** (learning below a test "
    "benchmark), and years **not enrolled**. Worldwide, the learning loss is about as large as the enrolment loss. The out-of-school headline "
    "misses the other half. Which leak is bigger in a given country decides what to fund first."
)

b = st.segmented_control(
    "Learning standard", [625, 575, 550, 500], default=625, key="benchmark",
    format_func=lambda v: {625: "625 · HCI default (TIMSS advanced)", 575: "575", 550: "550 · TIMSS high", 500: "500 · TIMSS intermediate"}[v],
    help="The HCI counts a school year as fully productive only if students reach 625 on its harmonised test scale (the TIMSS 'advanced' "
         "benchmark). A lower standard shrinks the learning loss. LearnYield shows how conclusions change with this choice.") or 625
D = A.decomposition_at_benchmark(D0, b)
w = A.weighted(D)
bs = bench.loc[b]

with st.container(horizontal=True):
    st.metric("Learning-adjusted years", f"{w['learn']:.1f} of 14", border=True,
              help="Child-weighted average across 169 countries (1.49bn school-age children), HCI 2020 wave")
    st.metric("Years lost to low learning", f"{w['quality']:.1f}", border=True, help=f"Shortfall from a test score of {b}")
    st.metric("Years not enrolled", f"{w['enrol']:.1f}", border=True, help="14 minus expected years of school (ages 4–17, incl. pre-primary ages 4–5)")
    st.metric("Low learning ÷ not enrolled", f"{bs.ratio:.2f}×", border=True,
              help="Across the four standards this ratio is 0.70–1.33×: comparable magnitudes under every standard tested")

g = D.dropna(subset=["income"]).groupby("income").apply(A.weighted, include_groups=False).reindex(A.INCOME_ORDER)
chart(V.fig_decomp_income(g), alt="Stacked bars by income group: learning-adjusted years, years lost to low learning, years not enrolled")

st.markdown("#### What holds, and what depends on the standard")
c1, c2, c3 = st.columns(3)
with c1.container(border=True, height="stretch"):
    st.markdown("**Holds under every standard**")
    st.markdown(f"In **low-income countries, non-enrolment is the larger leak** ({bench.low_income_enrol_dominant.min():.0%}–"
                f"{bench.low_income_enrol_dominant.max():.0%} of them). Getting children into school comes first there.")
with c2.container(border=True, height="stretch"):
    st.markdown("**Holds as a magnitude**")
    st.markdown(f"Worldwide, years lost to low learning are **{bench.ratio.min():.1f}–{bench.ratio.max():.1f}×** the years lost to non-enrolment. "
                "An out-of-school-only strategy addresses about half the loss.")
with c3.container(border=True, height="stretch"):
    st.markdown("**Depends on the standard**")
    st.markdown(f"In middle- and high-income countries, which leak is larger depends on the learning standard. At this standard, "
                f"countries with more than about **{bs.eys_threshold:.0f} expected years of school** lose more to low learning "
                f"(this one rule classifies {bs.threshold_accuracy:.0%} of countries). Pick the standard above to see the shift.")

chart(V.fig_leak_map(L.assign(eys=L.eys, lays_2020=(14 - D.enrol.reindex(L.index)) - D.quality.reindex(L.index))),
      alt="World map: orange where years not enrolled exceed years lost to low learning, teal where the reverse")

with st.expander("What this measure is, and isn't", icon=":material/info:"):
    st.markdown(
        "- The split is an **accounting identity** on HCI components (learning-adjusted years = expected years × test score ÷ 625). "
        "It shows where years are lost, not why, and makes no causal claim.\n"
        "- 'Years not enrolled' is a synthetic-cohort measure built from enrolment rates, including optional pre-primary at ages 4–5. "
        "For 80 countries the 2020 expected years repeat 2018.\n"
        "- 'Low learning' is relative to a benchmark: even Singapore shows a small shortfall at 625.\n"
        "- Mechanically, the rule 'more than about 10 expected years ⇒ low learning is the larger leak' follows from how the HCI is built. "
        "It is offered as a transparent triage rule, not a discovery."
    )
st.page_link("app_pages/country.py", label="Explore a country", icon=":material/arrow_forward:")
