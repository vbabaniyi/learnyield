"""Small display helpers shared by pages."""
import streamlit as st

PLOTLY_CONFIG = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"], "toImageButtonOptions": {"scale": 2}}


def chart(fig, alt: str, key: str | None = None):
    """Show a LearnYield Plotly figure with its own validated styling (theme=None keeps the palette and footer)."""
    st.plotly_chart(fig, theme=None, alt=alt, config=PLOTLY_CONFIG, key=key)


def fmt_m(x: float, digits: int = 1) -> str:
    if x != x:  # NaN
        return "n/a"
    if abs(x) >= 1e9:
        return f"{x / 1e9:.{digits}f}bn"
    if abs(x) >= 1e6:
        return f"{x / 1e6:.{digits}f}m"
    if abs(x) >= 1e3:
        return f"{x / 1e3:.0f}k"
    return f"{x:.0f}"


def fmt_range(v, prefix="", digits=1) -> str:
    return f"{prefix}{fmt_m(v[0], digits)} – {prefix}{fmt_m(v[2], digits)} (central {prefix}{fmt_m(v[1], digits)})"
