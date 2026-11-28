"""LearnYield chart system: one theme, one footer, validated palette (dataviz reference palette, light mode).

Leak types use categorical slots 1-3 (validated all-pairs: CVD dE 12.6, normal 23.0). Orange and aqua sit below
3:1 contrast on white, so every chart that uses them carries direct labels.
"""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

FOOTER = "Source: Our World in Data / World Bank (see README). LearnYield analysis."
FONT = "Inter, Segoe UI, Helvetica, Arial, sans-serif"
TEXT, TEXT2, GRID, SURFACE, NEUTRAL = "#191919", "#666666", "#e7e7e7", "#ffffff", "#bdbdbd"
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"
LEAK = {"Access": BLUE, "Retention": ORANGE, "Quality": AQUA}
GIRLS, BOYS = VIOLET, AQUA          # never pink/blue stereotypes; violet & aqua validated distinct
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
DIVERGING = [[0, "#ec4647"], [0.5, "#efefef"], [1, "#257de0"]]


def style(fig: go.Figure, title: str, subtitle: str | None = None, height: int = 460, source_note: str | None = None,
          legend: bool = True) -> go.Figure:
    """Headline title (the finding), subtitle (what/when/n), footer (source)."""
    t = f"<b>{title}</b>" + (f"<br><span style='font-size:13px;color:{TEXT2}'>{subtitle}</span>" if subtitle else "")
    foot = FOOTER + (f" {source_note}" if source_note else "")
    fig.update_layout(
        title=dict(text=t, x=0.01, xanchor="left", y=0.97, yanchor="top", font=dict(size=18, color=TEXT)),
        font=dict(family=FONT, size=13, color=TEXT), paper_bgcolor=SURFACE, plot_bgcolor=SURFACE,
        height=height, margin=dict(l=70, r=40, t=95 if subtitle else 70, b=80), showlegend=legend,
        legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0.01, xanchor="left", bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="white", font=dict(family=FONT, size=12, color=TEXT)),
        bargap=0.25,
    )
    fig.add_annotation(text=foot, xref="paper", yref="paper", x=0, y=-0.13, xanchor="left", yanchor="top",
                       showarrow=False, font=dict(size=10.5, color=TEXT2))
    fig.update_xaxes(showgrid=False, linecolor=NEUTRAL, ticks="outside", tickcolor=NEUTRAL, zeroline=False)
    fig.update_yaxes(gridcolor=GRID, gridwidth=1, zeroline=False, linecolor=NEUTRAL)
    return fig


def fmt_m(x: float) -> str:
    return f"{x / 1e6:.1f}m"


# ---------------------------------------------------------------------------------------------
# A. Basic education
def fig_world_no_edu(w: pd.DataFrame) -> go.Figure:
    pre = w[w.year <= 2000]
    post = w[w.year >= 2010]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=pre.year, y=pre.no_edu, mode="lines", line=dict(color=BLUE, width=2.5), name="1820–2000 series",
                             hovertemplate="%{x}: %{y:.1f}%<extra></extra>"))
    fig.add_trace(go.Scatter(x=post.year, y=post.no_edu, mode="lines+markers", line=dict(color=BLUE, width=2.5, dash="dot"),
                             marker=dict(size=8), name="2010–2020 (new source)", hovertemplate="%{x}: %{y:.1f}%<extra></extra>"))
    fig.add_vrect(x0=2000, x1=2010, fillcolor=GRID, opacity=0.6, line_width=0, annotation_text="source change", annotation_position="top")
    for yr, txt, pos in ((1820, "83%", "top right"), (1950, "51%", "top right"), (2020, "13%", "bottom left")):
        v = w.loc[w.year == yr, "no_edu"]
        if len(v):
            fig.add_annotation(x=yr, y=float(v.iloc[0]), text=f"<b>{txt}</b> ({yr})", showarrow=False, yshift=14, xanchor="left" if yr < 2000 else "right")
    fig.update_yaxes(title="% of population with no formal education", range=[0, 90], ticksuffix="%")
    fig.update_xaxes(title=None)
    return style(fig, "In 1820, 83% of people had no formal education. By 2020, 13% still do",
                 "World, share of population with no formal education. Dotted segment: different source after 2000, not a reversal",
                 legend=True)


def fig_top_no_edu(t: pd.DataFrame) -> go.Figure:
    t = t.sort_values("no_edu_2020")
    fig = go.Figure()
    for _, r in t.iterrows():
        fig.add_trace(go.Scatter(x=[r.no_edu_2020, r.no_edu_2015], y=[r.entity] * 2, mode="lines", line=dict(color=NEUTRAL, width=2),
                                 showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=t.no_edu_2015, y=t.entity, mode="markers", marker=dict(color=NEUTRAL, size=9), name="2015",
                             hovertemplate="%{y}, 2015: %{x:.0f}%<extra></extra>"))
    fig.add_trace(go.Scatter(x=t.no_edu_2020, y=t.entity, mode="markers+text", marker=dict(color=BLUE, size=10), name="2020",
                             text=[f"{v:.0f}%" for v in t.no_edu_2020], textposition="middle left", textfont=dict(size=11, color=TEXT),
                             hovertemplate="%{y}, 2020: %{x:.0f}%<extra></extra>"))
    fig.update_xaxes(title="% of population with no formal education", ticksuffix="%", range=[0, 80], showgrid=True, gridcolor=GRID)
    return style(fig, "In the Sahel, two in three people still have no formal education",
                 f"Highest shares in 2020, with 2015 for comparison (n={len(t)} shown of 166 countries). Values are integer-rounded",
                 height=520)


# ---------------------------------------------------------------------------------------------
# B. Out-of-school
REGIONS7 = ["Sub-Saharan Africa (WB)", "South Asia (WB)", "East Asia and the Pacific (WB)", "Middle East and North Africa (WB)",
            "Latin America and Caribbean (WB)", "Europe and Central Asia (WB)", "North America (WB)"]


def fig_oos_regions(agg: pd.DataFrame) -> go.Figure:
    a = agg[agg.entity.isin(REGIONS7) & (agg.year >= 2000)].copy()
    a["region"] = a.entity.str.replace(" (WB)", "", regex=False)
    order = a[a.year == 2019].sort_values("oos").region.tolist()
    colors = {"Sub-Saharan Africa": ORANGE, "South Asia": BLUE}
    fig = go.Figure()
    for reg in order:
        s = a[a.region == reg].sort_values("year")
        fig.add_trace(go.Scatter(x=s.year, y=s.oos / 1e6, mode="lines", name=reg, line=dict(color=colors.get(reg, NEUTRAL), width=2.5 if reg in colors else 1.5),
                                 hovertemplate=f"{reg} %{{x}}: %{{y:.1f}}m<extra></extra>"))
        last = s.iloc[-1]
        if reg in colors or last.oos > 30e6:
            fig.add_annotation(x=last.year, y=last.oos / 1e6, text=f"{reg} {last.oos / 1e6:.1f}m", xanchor="left", showarrow=False, xshift=6, font=dict(size=12))
    fig.update_yaxes(title="Out-of-school children, adolescents & youth (millions)", rangemode="tozero")
    fig.update_xaxes(range=[2000, 2025])
    w = agg[(agg.entity == "World")].set_index("year").oos
    return style(fig, f"Sub-Saharan Africa overtook South Asia: it now holds 40% of the world's {w.loc[2019] / 1e6:.0f}m out-of-school children",
                 f"World Bank regions, primary + secondary school age, 2000–2019 (World: {w.loc[2000] / 1e6:.0f}m in 2000, {w.loc[2019] / 1e6:.0f}m in 2019). UIS regional estimates",
                 legend=False)


def fig_visibility(v: pd.DataFrame) -> go.Figure:
    """Signature chart: how much of each headline total is backed by a recent country-level figure."""
    order = ["South Asia", "Sub-Saharan Africa", "World"]
    fig = go.Figure()
    v15 = v[v.cutoff == 2015].set_index("aggregate").loc[order]
    v10 = v[v.cutoff == 2010].set_index("aggregate").loc[order]
    fig.add_trace(go.Bar(y=order, x=v15.visible / 1e6, orientation="h", name="Country figure from 2015 or later", marker_color=BLUE,
                         text=[f"{s:.0%}" for s in v15.visible_share], textposition="inside", insidetextanchor="start", textfont=dict(color="white", size=13),
                         hovertemplate="%{y}: %{x:.1f}m with a country figure from 2015+<extra></extra>"))
    fig.add_trace(go.Bar(y=order, x=(v10.visible - v15.visible) / 1e6, orientation="h", name="… only from 2010–2014", marker_color="#9dc8f7",
                         text=[f"+{a - b:.0%}" for a, b in zip(v10.visible_share, v15.visible_share)], textposition="inside", textfont=dict(color=TEXT, size=12),
                         hovertemplate="%{y}: +%{x:.1f}m only with a 2010–2014 figure<extra></extra>"))
    fig.add_trace(go.Bar(y=order, x=(v15.aggregate_2019 - v10.visible) / 1e6, orientation="h", name="No country figure since 2010 (modelled only)", marker_color=GRID,
                         marker_line=dict(color=TEXT2, width=1), marker_pattern=dict(shape="/", fgcolor=NEUTRAL, size=6),
                         text=[f"{1 - s:.0%} unseen" for s in v10.visible_share], textposition="inside", textfont=dict(color=TEXT, size=13),
                         hovertemplate="%{y}: %{x:.1f}m with no country figure since 2010<extra></extra>"))
    for reg in order:
        fig.add_annotation(y=reg, x=v15.loc[reg, "aggregate_2019"] / 1e6, text=f"{v15.loc[reg, 'aggregate_2019'] / 1e6:.0f}m", showarrow=False, xanchor="left", xshift=6, font=dict(size=13))
    fig.update_layout(barmode="stack", bargap=0.35)
    fig.update_xaxes(title="Out-of-school children in the 2019 total (millions)", showgrid=True, gridcolor=GRID, range=[0, 285])
    fig.update_yaxes(showgrid=False)
    return style(fig, "Most of the world's out-of-school children are counted only by models",
                 "Share of each 2019 UIS total matched by countries' own latest figures. South Asia: 1% with a 2015+ figure (India's latest is 2013; Pakistan none)",
                 height=430, source_note="Approximate: countries' latest years vary.")


def fig_top_oos_rate(t: pd.DataFrame) -> go.Figure:
    t = t.sort_values("oos_rate")
    lab = [f"{e} ({int(y)})" for e, y in zip(t.entity, t.oos_year)]
    fig = go.Figure(go.Bar(y=lab, x=t.oos_rate * 100, orientation="h", marker_color=BLUE,
                           text=[f"{r:.0%} · {fmt_m(n)}" for r, n in zip(t.oos_rate, t.oos)], textposition="outside", textfont=dict(size=11),
                           hovertemplate="%{y}: %{x:.0f}% of school-age children out of school<extra></extra>", marker_cornerradius=4))
    fig.update_xaxes(title="% of primary + secondary school-age population out of school", ticksuffix="%", range=[0, 80], showgrid=True, gridcolor=GRID)
    return style(fig, "In South Sudan, Niger and Mali, half or more of school-age children are out of school",
                 f"Highest out-of-school rates, latest year from 2010 (n={len(t)} shown). Rate = UIS count ÷ WB school-age population, same year",
                 height=520, legend=False)


def fig_gender_count_vs_children(cw: dict) -> go.Figure:
    fig = go.Figure()
    cats = ["Count countries", "Count children"]
    boys = [cw["countries_boys_majority"], cw["children_boys_m"]]
    girls = [cw["countries_girls_majority"], cw["children_girls_m"]]
    tot = [b + g for b, g in zip(boys, girls)]
    fig.add_trace(go.Bar(y=cats, x=[b / t * 100 for b, t in zip(boys, tot)], orientation="h", name="Boys", marker_color=BOYS,
                         text=[f"Boys the majority in {boys[0]} countries", f"Boys {boys[1]:.1f}m"], textposition="inside", insidetextanchor="start", textfont=dict(color=TEXT)))
    fig.add_trace(go.Bar(y=cats, x=[g / t * 100 for g, t in zip(girls, tot)], orientation="h", name="Girls", marker_color=GIRLS,
                         text=[f"Girls in {girls[0]}", f"Girls {girls[1]:.1f}m"], textposition="inside", insidetextanchor="end", textfont=dict(color="white")))
    fig.add_vline(x=50, line=dict(color=TEXT, width=1, dash="dot"))
    fig.update_layout(barmode="stack", bargap=0.4)
    fig.update_xaxes(range=[0, 100], ticksuffix="%", title=None, showgrid=False)
    return style(fig, "Count countries and boys look left behind. Count children and it's girls",
                 f"Out-of-school children by sex in {cw['n']} countries with a figure from 2015 or later",
                 height=320)


# ---------------------------------------------------------------------------------------------
# C. Retention
def fig_dropoff_scatter(L: pd.DataFrame, pri_min=90, drop_min=20) -> go.Figure:
    x = L.dropna(subset=["dropoff"])
    leak = (x.pri_pair >= pri_min) & (x.dropoff >= drop_min)
    fig = go.Figure()
    fig.add_shape(type="rect", x0=pri_min, x1=100.5, y0=0, y1=100 - drop_min, fillcolor=ORANGE, opacity=0.08, line_width=0)
    fig.add_trace(go.Scatter(x=[0, 100], y=[0, 100], mode="lines", line=dict(color=NEUTRAL, dash="dot", width=1), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=x.pri_pair[~leak], y=x.sec_pair[~leak], mode="markers", name="Other countries", marker=dict(size=8, color=NEUTRAL, line=dict(color="white", width=1)),
                             text=x.entity[~leak], customdata=x.dropoff_year[~leak], hovertemplate="%{text} (%{customdata:.0f})<br>primary %{x:.0f}% → secondary %{y:.0f}%<extra></extra>"))
    fig.add_trace(go.Scatter(x=x.pri_pair[leak], y=x.sec_pair[leak], mode="markers", name=f"Retention leak (primary ≥{pri_min}%, drop-off ≥{drop_min} pts)",
                             marker=dict(size=10, color=ORANGE, line=dict(color="white", width=1.5)), text=x.entity[leak], customdata=x.dropoff_year[leak],
                             hovertemplate="%{text} (%{customdata:.0f})<br>primary %{x:.0f}% → secondary %{y:.0f}%<extra></extra>"))
    for code in x[leak].nlargest(5, "dropoff").index:
        r = x.loc[code]
        fig.add_annotation(x=r.pri_pair, y=r.sec_pair, text=r.entity, showarrow=False, xanchor="right", xshift=-8, font=dict(size=11))
    fig.update_xaxes(title="Primary net enrolment rate (%)", range=[40, 101])
    fig.update_yaxes(title="Secondary net enrolment rate (%)", range=[0, 101])
    return style(fig, f"{int(leak.sum())} countries get almost every child into primary, then lose a fifth or more before secondary",
                 f"Same-year primary vs secondary net enrolment, latest pair from 2010 (n={len(x)}). Dotted line = no drop-off. Drop-off is an enrolment gap, not a measured dropout rate",
                 height=520)


# ---------------------------------------------------------------------------------------------
# D. Learning
def fig_yield_by_income(g: pd.DataFrame) -> go.Figure:
    """Signature chart 2: years in school that become learning vs years that don't, by income group."""
    labels = [i.replace(" income", "") for i in g.index]
    fig = go.Figure()
    fig.add_trace(go.Bar(x=labels, y=g.lays_median, name="Years that become learning (LAYS)", marker_color=BLUE,
                         text=[f"{v:.1f}" for v in g.lays_median], textposition="inside", textfont=dict(color="white", size=13),
                         hovertemplate="%{x}: %{y:.1f} learning-adjusted years<extra></extra>"))
    fig.add_trace(go.Bar(x=labels, y=g.eys_median - g.lays_median, name="Years in school that don't (lost learning years)", marker_color=AQUA,
                         text=[f"<b>{v:.1f} lost</b><br>({s:.0%})" for v, s in zip(g.lost_median, g.waste_share_median)], textposition="inside", textfont=dict(color=TEXT, size=12),
                         hovertemplate="%{x}: %{y:.1f} years lost<extra></extra>"))
    fig.update_layout(barmode="stack", bargap=0.35)
    fig.update_yaxes(title="Years of school a child can expect (median)", range=[0, 14.5])
    return style(fig, "Middle-income systems waste the most school years. The poorest waste the largest share",
                 "Median expected years of school split into learning-adjusted and lost years, 2020 HCI wave (n: " + ", ".join(f"{l} {int(n)}" for l, n in zip(labels, g.n)) + "). Medians of components, so segments need not sum exactly",
                 height=480)


def fig_lays_change(ch: pd.DataFrame) -> go.Figure:
    ch = ch.sort_values("change")
    fig = go.Figure(go.Histogram(x=ch.change, xbins=dict(start=-2, end=2, size=0.1), marker_color=BLUE, marker_line=dict(color="white", width=1),
                                 hovertemplate="%{x}: %{y} countries<extra></extra>"))
    fig.add_vline(x=0, line=dict(color=TEXT, dash="dot", width=1))
    fig.update_xaxes(title="Change in learning-adjusted years of school, 2017 → 2020")
    fig.update_yaxes(title="Countries")
    med = ch.change.median()
    return style(fig, f"Learning barely moved: the median country gained {med:+.2f} learning-adjusted years in three years",
                 f"Countries with real 2017 and 2020 values (n={len(ch)}). The 20 countries whose 2020 value repeats 2018 are excluded", legend=False)


# ---------------------------------------------------------------------------------------------
# E. Gender parity
def fig_parity(p: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    p = p.iloc[::-1]
    fig.add_trace(go.Bar(y=p.level, x=-p.girls_lag, orientation="h", name="Girls lag (GPI < 0.97)", marker_color=GIRLS,
                         text=p.girls_lag, textposition="outside", customdata=p.girls_lag, hovertemplate="%{y}: girls lag in %{customdata} countries<extra></extra>"))
    fig.add_trace(go.Bar(y=p.level, x=p.boys_lag, orientation="h", name="Boys lag (GPI > 1.03)", marker_color=BOYS,
                         text=p.boys_lag, textposition="outside", hovertemplate="%{y}: boys lag in %{x} countries<extra></extra>"))
    fig.add_vline(x=0, line=dict(color=TEXT, width=1))
    fig.update_layout(barmode="relative", bargap=0.4)
    m = int(max(p.girls_lag.max(), p.boys_lag.max()) * 1.2)
    fig.update_xaxes(range=[-m, m], title="Number of countries (parity band 0.97–1.03 not shown)", tickvals=[-100, -50, 0, 50, 100], ticktext=["100", "50", "0", "50", "100"])
    return style(fig, "The higher the level, the more often it is boys who fall behind",
                 "Gender parity index (female ÷ male enrolment), latest year from 2010. n: " + ", ".join(f"{l.split()[0]} {n}" for l, n in zip(p.level[::-1], p.n[::-1])),
                 height=380)
