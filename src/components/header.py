import streamlit as st

def header_home():
    logo_url = "https://play-lh.googleusercontent.com/9M9QqVXTvm1Whl3eW5ffsB5MhWE464AjdR-yUGmHbpwbhapOhvgNKAUtz3ln6JAIWA"

    st.markdown(
        f"""
        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; padding-top: 2rem;">
        <img src="{logo_url}" alt="Logo" style="width: 100px; height: auto; margin-bottom: 20px;">
        <h1 style="color: white; font-size: 3rem; line-height: 1.1; margin-bottom: 0.5rem;">AURA Class</h1>
        </div>

        """, unsafe_allow_html=True
    )

\
\