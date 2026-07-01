import streamlit as st


def footer_home():

    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; items-align:center">
        <p style="font-weight:bold; color:white;"> Created with ❤️ by Mahmudulmadu</p>  
        
        </div>
                
                """, unsafe_allow_html=True)
    
def footer_dashboard():
    st.markdown(
        '<div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">'
        '<p style="font-weight:600; color:#94A3B8;">Created with ❤️ by Mahmudulmadu</p>'
        '</div>',
        unsafe_allow_html=True,
    )