import streamlit as st


def aura_logo(size=100):
    """Inline SVG logo for AURA Class: a gradient badge with an 'A' monogram
    inside recognition 'aura' rings. Returned as a single flush-left line so it
    can be embedded in st.markdown(..., unsafe_allow_html=True) without Markdown
    treating the indented HTML as a code block."""
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" '
        'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AURA Class logo">'
        '<defs><linearGradient id="auraGrad" x1="0" y1="0" x2="100" y2="100" '
        'gradientUnits="userSpaceOnUse">'
        '<stop stop-color="#5865F2"/><stop offset="1" stop-color="#EB459E"/>'
        '</linearGradient></defs>'
        '<rect x="6" y="6" width="88" height="88" rx="24" fill="url(#auraGrad)"/>'
        '<circle cx="50" cy="50" r="31" stroke="#ffffff" stroke-opacity="0.22" stroke-width="3" fill="none"/>'
        '<circle cx="50" cy="50" r="23" stroke="#ffffff" stroke-opacity="0.38" stroke-width="3" fill="none"/>'
        '<path d="M50 29 L35 71" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M50 29 L65 71" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M41 57 L59 57" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="50" cy="29" r="4.5" fill="#ffffff"/>'
        '</svg>'
    )


def header_home():
    st.markdown(
        '<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; padding-top:2rem;">'
        f'<div style="margin-bottom:20px;">{aura_logo(110)}</div>'
        '<h1 style="color:white; font-size:3rem; line-height:1.1; margin-bottom:0.5rem;">AURA Class</h1>'
        '</div>',
        unsafe_allow_html=True,
    )


def header_dashboard():
    st.markdown(
        '<div style="display:flex; align-items:center; justify-content:center; gap:14px">'
        f'{aura_logo(80)}'
        '<h2 style="text-align:left; color:#5865F2; margin:0; line-height:1.05">AURA<br/>CLASS</h2>'
        '</div>',
        unsafe_allow_html=True,
    )
