import streamlit as st


def style_base_layout():
    """Global dark theme: fonts, typography, buttons, inputs. Applied everywhere."""
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Poppins:wght@500;600;700;800&display=swap');

/* Hide Streamlit chrome */
#MainMenu, header, footer { visibility: hidden; }
.block-container { padding-top: 1.5rem !important; max-width: 1080px; }

/* Typography */
html, body, .stApp, p, li, label, span, div[data-testid="stMarkdownContainer"] {
    font-family: 'Outfit', sans-serif;
}
.stApp p, .stApp li { color: #CBD5E1; }
h1, h2, h3, h4 { font-family: 'Poppins', sans-serif; letter-spacing: -0.02em; color: #F1F5F9; }
h1 { font-size: 3rem !important; font-weight: 800 !important; line-height: 1.1 !important; margin-bottom: 0.3rem !important; }
h2 { font-size: 2rem !important; font-weight: 700 !important; line-height: 1.15 !important; }
h3 { font-size: 1.35rem !important; font-weight: 600 !important; }

/* Buttons - base */
.stButton > button, .stFormSubmitButton > button {
    border-radius: 14px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.4rem !important;
    border: none !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease !important;
}
/* Primary + form submit -> brand gradient */
.stButton > button[kind="primary"], .stFormSubmitButton > button {
    background: linear-gradient(135deg, #5865F2 0%, #EB459E 100%) !important;
    color: #ffffff !important;
    box-shadow: 0 8px 22px rgba(88, 101, 242, 0.45) !important;
}
/* Secondary -> outlined */
.stButton > button[kind="secondary"] {
    background: rgba(88, 101, 242, 0.12) !important;
    color: #C7CCFF !important;
    border: 1.5px solid #5865F2 !important;
}
/* Tertiary -> ghost */
.stButton > button[kind="tertiary"] {
    background: transparent !important;
    color: #94A3B8 !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    filter: brightness(1.08) !important;
}

/* Camera "Take Photo" / "Clear photo" buttons */
div[data-testid="stCameraInput"] button {
    background: linear-gradient(135deg, #5865F2 0%, #EB459E 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    box-shadow: 0 8px 22px rgba(88, 101, 242, 0.45) !important;
    transition: transform 0.2s ease, filter 0.2s ease !important;
}
div[data-testid="stCameraInput"] button:hover {
    transform: translateY(-2px) scale(1.02) !important;
    filter: brightness(1.08) !important;
}

/* Inputs */
.stTextInput input, .stNumberInput input, .stTextArea textarea,
div[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border: 1.5px solid rgba(255, 255, 255, 0.10) !important;
    background: #1B1F3B !important;
    color: #E5E7EB !important;
}
.stTextInput input:focus, .stTextArea textarea:focus,
div[data-baseweb="select"] > div:focus-within {
    border-color: #5865F2 !important;
    box-shadow: 0 0 0 3px rgba(88, 101, 242, 0.25) !important;
}
label, .stTextInput label, .stSelectbox label, .stFileUploader label {
    font-weight: 600 !important;
    color: #CBD5E1 !important;
}
</style>
        """,
        unsafe_allow_html=True,
    )


def style_background_home():
    """Landing page: deep brand-lit gradient with elevated 'portal' cards."""
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(150deg, #0F1030 0%, #1A1442 45%, #2A1650 74%, #3B1442 100%) !important;
    background-attachment: fixed !important;
}
/* The two portal choices become elevated dark cards with a soft glow */
div[data-testid="stColumn"] {
    background: linear-gradient(160deg, #1D2140 0%, #171A34 100%) !important;
    padding: 2.4rem 1.5rem !important;
    border-radius: 26px !important;
    text-align: center !important;
    box-shadow: 0 24px 55px rgba(0, 0, 0, 0.45), 0 0 0 1px rgba(136, 121, 255, 0.18) !important;
    transition: transform 0.25s ease, box-shadow 0.25s ease !important;
}
div[data-testid="stColumn"]:hover {
    transform: translateY(-6px) !important;
    box-shadow: 0 32px 65px rgba(0, 0, 0, 0.55), 0 0 0 1px rgba(235, 69, 158, 0.35) !important;
}
div[data-testid="stColumn"] h2 { color: #F1F5F9 !important; }
div[data-testid="stHorizontalBlock"] { align-items: center; gap: 2rem; }
</style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    """Teacher / student dashboards: deep dark gradient so cards & text pop."""
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(160deg, #0E1020 0%, #141636 58%, #1C1230 100%) !important;
    background-attachment: fixed !important;
}
</style>
        """,
        unsafe_allow_html=True,
    )
