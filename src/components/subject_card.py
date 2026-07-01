import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:linear-gradient(160deg,#1D2140 0%,#171A34 100%); border-left: 8px solid #EB459E; padding:25px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.08); box-shadow:0 12px 30px rgba(0,0,0,0.35); margin-bottom:20px;">
        <h3 style="margin:0; color: #F1F5F9; font-size: 1.5rem ">{name}</h3>
        <p style="color:#94A3B8; margin:10px 0;">Code : <span style="background:rgba(88,101,242,0.22); color:#A5B4FC; padding:2px 8px; border-radius:5px;">{code} </span> | Section : {section}</p>

        """

    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background: rgba(235,69,158,0.15); color:#E2E8F0; padding:5px 12px; border-radius:12px; font-size:0.9rem">{icon} <b>{value}</b> {label} </div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()