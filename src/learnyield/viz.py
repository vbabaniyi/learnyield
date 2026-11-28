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
# 14-year decomposition: learning (blue), quality leak (aqua), enrolment leak (orange)
DECOMP = {"learning": BLUE, "quality": AQUA, "enrolment": ORANGE}
GIRLS, BOYS = VIOLET, AQUA          # never pink/blue stereotypes; violet & aqua validated distinct
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
DIVERGING = [[0, "#ec4647"], [0.5, "#efefef"], [1, "#257de0"]]


def style(fig: go.Figure, title: str, subtitle: str | None = None, height: int = 460, source_note: str | None = None,
          legend: bool = True) -> go.Figure:
    """Headline title (the finding), subtitle (what/when/n), footer (source)."""
    t = f"<b>{title}</b>" + (f"<br><span style='font-size:13px;color:{TEXT2}'>{subtitle}</span>" if subtitle else "")
    foot = FOOTER + (f" {source_note}" if source_note else "")
    fig.update_layout(
        title=dict(text=t, x=0.01, xanchor="left", y=1, yanchor="top", yref="container", pad=dict(t=24), font=dict(size=18, color=TEXT)),
        font=dict(family=FONT, size=13, color=TEXT), paper_bgcolor=SURFACE, plot_bgcolor=SURFACE,
        height=height, margin=dict(l=70, r=40, t=115 if subtitle else 85, b=105), showlegend=legend,
        legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0.01, xanchor="left", bgcolor="rgba(0,0,0,0)", traceorder="normal"),
        hoverlabel=dict(bgcolor="white", font=dict(family=FONT, size=12, color=TEXT)),
        bargap=0.25,
    )
    fig.add_annotation(text=foot, xref="paper", yref="paper", x=0, y=0, yshift=-68, xanchor="left", yanchor="top",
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
    return style(fig, "In Mali, Niger and Burkina Faso, about two in three people have no formal education",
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
    fig.update_yaxes(title="Millions", rangemode="tozero")
    fig.update_xaxes(range=[2000, 2025])
    w = agg[(agg.entity == "World")].set_index("year").oos
    return style(fig, f"Sub-Saharan Africa overtook South Asia: it now holds 40% of the world's {w.loc[2019] / 1e6:.0f}m out-of-school children",
                 f"Out-of-school children, adolescents and youth of primary + secondary school age, World Bank regions, 2000–2019 (World: {w.loc[2000] / 1e6:.0f}m in 2000, {w.loc[2019] / 1e6:.0f}m in 2019). UIS regional estimates",
                 legend=False)


def fig_top_oos_rate(t: pd.DataFrame) -> go.Figure:
    t = t.sort_values("oos_rate")
    lab = [f"{e} ({int(y)})" for e, y in zip(t.entity, t.oos_year)]
    fig = go.Figure(go.Bar(y=lab, x=t.oos_rate * 100, orientation="h", marker_color=BLUE,
                           text=[f"{r:.0%} · {fmt_m(n)}" for r, n in zip(t.oos_rate, t.oos)], textposition="outside", textfont=dict(size=11),
                           hovertemplate="%{y}: %{x:.0f}% of school-age children out of school<extra></extra>", marker_cornerradius=4))
    fig.update_xaxes(title="% of primary + secondary school-age population out of school", ticksuffix="%", range=[0, 80], showgrid=True, gridcolor=GRID)
    return style(fig, "At their latest count, half or more of school-age children were out of school in South Sudan, Niger and Mali",
                 f"Highest out-of-school rates, latest year from 2010 (n={len(t)} shown). Rate = UIS count ÷ WB school-age population, same year",
                 height=520, legend=False)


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
    return style(fig, f"In {int(leak.sum())} countries, primary enrolment is 90% or more but secondary enrolment is 20+ points lower",
                 f"Same-year primary vs secondary net enrolment, latest pair from 2010 (n={len(x)}). Dotted line = no drop-off. Drop-off is an enrolment gap, not a measured dropout rate",
                 height=520)


# ---------------------------------------------------------------------------------------------
# D. Learning
def fig_lays_change(ch: pd.DataFrame) -> go.Figure:
    ch = ch.sort_values("change")
    fig = go.Figure(go.Histogram(x=ch.change, xbins=dict(start=-2, end=2, size=0.1), marker_color=BLUE, marker_line=dict(color="white", width=1),
                                 hovertemplate="%{x}: %{y} countries<extra></extra>"))
    fig.add_vline(x=0, line=dict(color=TEXT, dash="dot", width=1))
    fig.update_xaxes(title="Change in learning-adjusted years of school, 2017 → 2020")
    fig.update_yaxes(title="Countries")
    med = ch.change.median()
    return style(fig, f"No detectable progress in learning: the median country changed by {med:+.2f} learning-adjusted years, 2017–2020",
                 f"Countries with real 2017 and 2020 values (n={len(ch)}); 47% improved. Median 95% CI −0.16 to +0.06; Wilcoxon p = 0.11. The 20 carried-forward countries are excluded", legend=False)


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


# ---------------------------------------------------------------------------------------------
# Flagship: the 14-year yield decomposition
DECOMP_LABELS = {"learning": "Learning-adjusted years (LAYS)", "quality": "Years lost to low learning (below HCI benchmark)",
                 "enrolment": "Years not enrolled (ages 4–17)"}


def _decomp_bars(fig, labels, learn, qual, enrol, show_values=True):
    for key, vals, tcol in (("learning", learn, "white"), ("quality", qual, TEXT), ("enrolment", enrol, TEXT)):
        fig.add_trace(go.Bar(y=labels, x=vals, orientation="h", name=DECOMP_LABELS[key], marker_color=DECOMP[key],
                             marker_line=dict(color=SURFACE, width=2),
                             text=[f"{v:.1f}" if v >= 0.6 else "" for v in vals] if show_values else None, textposition="inside", insidetextanchor="middle", textangle=0,
                             textfont=dict(color=tcol, size=12), hovertemplate="%{y}: %{x:.1f} years<extra>" + DECOMP_LABELS[key] + "</extra>"))
    fig.add_vline(x=14, line=dict(color=TEXT2, width=1, dash="dot"))
    fig.update_layout(barmode="stack", bargap=0.3)
    fig.update_xaxes(range=[0, 14.2], dtick=2, title="Years out of the 14 a child could spend in school (ages 4–17)", showgrid=False)
    fig.update_yaxes(showgrid=False, autorange="reversed")


def fig_decomp_income(g: pd.DataFrame) -> go.Figure:
    """g: index = income group; columns learn, quality, enrol (child-weighted means), n."""
    labels = [f"{i.replace(' income', '')} (n={int(n)})" for i, n in zip(g.index, g.n)]
    fig = go.Figure()
    _decomp_bars(fig, labels, g.learn, g.quality, g.enrol)
    return style(fig, "In low-income countries the biggest loss is children not enrolled; in middle-income countries, low learning",
                 "Child-weighted average of the 14 possible school years (ages 4–17), HCI 2020 wave. Low learning = shortfall from the HCI benchmark (TIMSS advanced, 625)",
                 height=380)


def fig_decomp_countries(x: pd.DataFrame, title: str, subtitle: str, height: int = 620) -> go.Figure:
    """x: rows = countries (entity), columns learn, quality, enrol; plotted in given order."""
    fig = go.Figure()
    _decomp_bars(fig, list(x.entity), x.learn, x.quality, x.enrol)
    return style(fig, title, subtitle, height=height)


def fig_leak_map(L: pd.DataFrame) -> go.Figure:
    """Choropleth of the dominant leak's margin: quality leak minus enrolment leak (years)."""
    x = L.dropna(subset=["leak_quality", "leak_enrolment"])
    x = x[~x.index.str.startswith("OWID")]
    diff = x.leak_quality - x.leak_enrolment
    lim = 5.0
    fig = go.Figure(go.Choropleth(locations=x.index, z=diff.clip(-lim, lim), text=x.entity, colorscale=[[0, ORANGE], [0.5, "#efefef"], [1, AQUA]],
                                  zmin=-lim, zmax=lim, marker_line=dict(color="white", width=0.4),
                                  customdata=list(zip(x.leak_quality, x.leak_enrolment, x.lays_2020)),
                                  hovertemplate="<b>%{text}</b><br>Low learning %{customdata[0]:.1f} y · Not enrolled %{customdata[1]:.1f} y<br>Learning-adjusted %{customdata[2]:.1f} y<extra></extra>",
                                  colorbar=dict(title=dict(text="Years", side="right"), tickvals=[-lim, 0, lim],
                                                ticktext=["Not enrolled<br>larger", "Even", "Low learning<br>larger"], len=0.75, thickness=12)))
    fig.update_geos(showframe=False, showcoastlines=False, projection_type="natural earth", bgcolor=SURFACE, landcolor="#f5f5f5", showland=True,
                    lataxis_range=[-56, 78], projection_rotation_lon=10, domain=dict(x=[0, 0.92], y=[0, 1]))
    fig.update_layout(margin=dict(l=10, r=10, b=80))
    return style(fig, "Where non-enrolment is the larger leak (orange) and where low learning is (teal)",
                 f"Years lost to low learning (EYS − LAYS, vs HCI benchmark) minus years not enrolled (14 − EYS), HCI 2020 wave (n={len(x)}). Grey: no HCI data. The balance shifts toward enrolment at lower learning benchmarks", height=520)


def fig_oos_sex(t: pd.DataFrame, n_total: int) -> go.Figure:
    """t: largest out-of-school populations with girls' share; diverging around parity."""
    t = t.sort_values("girls_share_oos")
    dev = (t.girls_share_oos - 0.5) * 100
    lab = [f"{e} ({int(y)})" for e, y in zip(t.entity, t.oos_year)]
    fig = go.Figure(go.Bar(y=lab, x=dev, orientation="h", marker_color=[GIRLS if v > 0 else BOYS for v in dev], marker_cornerradius=4,
                           text=[f"{s:.0%} girls · {fmt_m(n)}" for s, n in zip(t.girls_share_oos, t.oos)], textposition="outside", textfont=dict(size=11),
                           hovertemplate="%{y}: %{text}<extra></extra>"))
    fig.add_vline(x=0, line=dict(color=TEXT, width=1))
    m = float(dev.abs().max()) + 9
    fig.update_xaxes(range=[-m, m], title="Girls' share of out-of-school children, minus 50 (percentage points)  ← more boys · more girls →", showgrid=True, gridcolor=GRID)
    return style(fig, "Girls are the majority out of school in Yemen, Cameroon and Chad; boys in the Philippines and Mexico",
                 f"The {len(t)} largest out-of-school populations with a figure from 2015 or later (of {n_total} countries)", height=560, legend=False)
