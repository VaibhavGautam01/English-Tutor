# import streamlit as st

# def app():
#     st.title('Language Tutor')
#     st.write('Enhance your language skills with tailored exercises!')

import streamlit as st

def app():
    # Inject custom CSS
    st.markdown("""
        <style>
        /* Main background */
        .stApp {
            background: linear-gradient(135deg, #1e3c72, #2a5298);
            color: white;
            font-family: 'Segoe UI', sans-serif;
        }

        /* Title styling */
        h1 {
            text-align: center;
            font-size: 3rem;
            color: #ffffff;
            margin-bottom: 10px;
        }

        /* Subtitle text */
        .subtitle {
            text-align: center;
            font-size: 1.3rem;
            color: #e0e0e0;
            margin-bottom: 30px;
        }

        /* Card container */
        .card {
            background: rgba(255, 255, 255, 0.1);
            padding: 25px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0,0,0,0.2);
            text-align: center;
        }

        /* Button styling */
        .stButton>button {
            background-color: #ff7e5f;
            color: white;
            border-radius: 25px;
            padding: 10px 25px;
            font-size: 16px;
            border: none;
        }

        .stButton>button:hover {
            background-color: #feb47b;
            color: black;
        }
        </style>
    """, unsafe_allow_html=True)

    # UI Content
    st.title('🌍 Language Tutor')
    st.markdown('<div class="subtitle">Enhance your language skills with tailored exercises!</div>', unsafe_allow_html=True)

    st.markdown("""
        <div class="card">
            <h3>🚀 Get Started</h3>
            <p>Practice vocabulary, grammar, and conversation in an interactive way.</p>
        </div>
    """, unsafe_allow_html=True)

    st.button("Start Learning")