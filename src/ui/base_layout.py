import streamlit as st

def style_background_home():
    st.markdown("""
    <style>
    .stApp {
        background-color: #9736e1bf !important;
    }

    div[data-testid="stColumn"] {
        background-color: #4fb505bf !important;
        padding: 2rem;
        border-radius: 30px;
        text-align: center;
    }

    div[data-testid="stHorizontalBlock"] {
        align-items: center;
    }
    </style>
    """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown(
        """
        <style>
         .stApp {
            background-color: #439953bf !important ;
            
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def style_base_layout():
    st.markdown(
        """
        <style>

        /* @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&family=Outfit:wght@100..900&display=swap');
        */
                .stApp {
        /* Hide top tool bar of streamlit */

        #MainMenu, footer, header {
            visibility: hidden;
        }
        .block-container {
            padding-top: 1.5rem !important;
            
        }

        h1 {
            font-family: 'Climate Crisis', sans-serif;
            font-size: 3rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
        
        }


        h2{
                font-family: 'Climate Crisis', sans-serif;
                font-size: 3rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
            
            }

        h3, h4, p {
            font-family: 'Outfit', sans-serif;
           
        }

         button{
                border-radius: 1.5rem !important;
                background-color: #0b17edbf !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #0bf74abf !important;
                color:  !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        
        </style>
        """,
        unsafe_allow_html=True
    )