import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        /* Import Elegant Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&family=Montserrat:wght@300;400&display=swap');
        
        /* Full page centering and background */
        .stApp {
            background-color: #fafafa;
        }

        /* The Main Elegant Title */
        .valuxe-title {
            font-family: 'Cinzel', serif;
            font-size: 5rem;
            font-weight: 400;
            letter-spacing: 15px;
            text-align: center;
            color: #1a1a1a;
            margin-top: 10vh;
            animation: fadeInDown 1.5s ease-out;
        }

        /* The Minimal Subtitle */
        .valuxe-subtitle {
            font-family: 'Montserrat', sans-serif;
            font-size: 1rem;
            letter-spacing: 8px;
            text-align: center;
            color: #4a4a4a;
            margin-bottom: 50px;
            animation: fadeInUp 2s ease-out;
        }

        /* Motion Scroll Down Indicator */
        .scroll-indicator {
            text-align: center;
            font-size: 2rem;
            color: #888;
            animation: bounce 2s infinite;
            margin-bottom: 30px;
        }

        /* Animations */
        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes bounce {
            0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
            40% { transform: translateY(-15px); }
            60% { transform: translateY(-7px); }
        }
        
        /* Hide Streamlit default sidebar on the landing page */
        [data-testid="collapsedControl"] { display: none; }
        </style>
    """, unsafe_allow_html=True)