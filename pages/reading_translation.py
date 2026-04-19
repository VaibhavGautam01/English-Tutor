# import streamlit as st
# import openai
# from openai import OpenAI
# client = OpenAI(api_key="API_KEY")


# def generate_random_sentence():
#     # Using OpenAI to generate a random sentence (you can specify the language or context here)
#     completion = client.chat.completions.create(
#       model="gpt-3.5-turbo",
#       messages=[
#       {"role": "system", "content": "You are a language teacher. your job is to generate a long sentence in Hindi"},
#       {"role": "user", "content": " Please generate a long sentence in hindi"}
#       ]
#     )
#     print(completion.choices[0].message.content)
#     return completion.choices[0].message.content.strip()

# def verify_translation(original, translation):
#     # Using OpenAI to verify the translation and provide feedback
#     completion = client.chat.completions.create(
#       model="gpt-3.5-turbo",
#       messages=[
#       {"role": "system", "content": "You are a language teacher. your job is to check the translation done by the user from hindi to english. You will be given an original sentence and a translation of it done by the user. You have to point out what is wrong in it, or what can be improved. if everything is fine appreciate the user"},
#       {"role": "user", "content": f"Original sentence in hindi: {original},user translation: {translation}. based on the original sentance and the user generated translation guide, tell what is wrong and right. "}
#       ]
#     )
#     print(completion.choices[0].message.content)
#     return completion.choices[0].message.content.strip()


# def app():
#     st.header('Reading and Translation')
#     st.write('Test your translation skills. Translate the following sentence into English.')

#     # State management for sentence generation and user input
#     if 'generated_sentence' not in st.session_state:
#         st.session_state.generated_sentence = None
#     if 'translation_input' not in st.session_state:
#         st.session_state.translation_input = ''

#     # Generate sentence button
#     if st.button('Start'):
#         st.session_state.generated_sentence = generate_random_sentence()
    
#     if st.session_state.generated_sentence:
#         st.subheader('Sentence to Translate:')
#         st.write(st.session_state.generated_sentence)

#         # User input for translation
#         user_translation = st.text_input('Your translation:', key="translation")

#         if st.button('Verify Translation'):
#             if user_translation:
#                 st.session_state.translation_input = user_translation
#                 correction = verify_translation(st.session_state.generated_sentence, user_translation)
#                 st.subheader('Translation Feedback:')
#                 st.write(correction)
#             else:
#                 st.error("Please enter a translation before verifying.")

import streamlit as st
import openai
from openai import OpenAI
client = OpenAI(api_key="API_KEY")


def generate_random_sentence():
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a language teacher. your job is to generate a long sentence in Hindi"},
      {"role": "user", "content": " Please generate a long sentence in hindi"}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()

def verify_translation(original, translation):
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a language teacher. your job is to check the translation done by the user from hindi to english. You will be given an original sentence and a translation of it done by the user. You have to point out what is wrong in it, or what can be improved. if everything is fine appreciate the user"},
      {"role": "user", "content": f"Original sentence in hindi: {original},user translation: {translation}. based on the original sentance and the user generated translation guide, tell what is wrong and right. "}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()


def app():
    # 🎨 CSS (same theme, no logic changes)
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(135deg, #1e3c72, #2a5298);
            color: white;
            font-family: 'Segoe UI', sans-serif;
        }

        h1, h2, h3 {
            text-align: center;
            color: white;
        }

        /* Card */
        .card {
            background: rgba(255, 255, 255, 0.12);
            padding: 20px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 30px rgba(0,0,0,0.2);
            margin-top: 20px;
        }

        /* Input */
        .stTextInput>div>div>input {
            border-radius: 10px;
            padding: 10px;
        }

        /* Buttons */
        .stButton>button {
            background: linear-gradient(90deg, #ff7e5f, #feb47b);
            color: white;
            border-radius: 25px;
            padding: 10px 25px;
            border: none;
            transition: 0.3s;
        }

        .stButton>button:hover {
            transform: scale(1.05);
            background: linear-gradient(90deg, #feb47b, #ff7e5f);
            color: black;
        }

        /* Feedback */
        .feedback {
            background: rgba(0,0,0,0.3);
            padding: 15px;
            border-radius: 10px;
            margin-top: 15px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.header('Reading and Translation')
    st.write('Test your translation skills. Translate the following sentence into English.')

    if 'generated_sentence' not in st.session_state:
        st.session_state.generated_sentence = None
    if 'translation_input' not in st.session_state:
        st.session_state.translation_input = ''

    if st.button('Start'):
        st.session_state.generated_sentence = generate_random_sentence()
    
    if st.session_state.generated_sentence:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader('Sentence to Translate:')
        st.write(st.session_state.generated_sentence)

        user_translation = st.text_input('Your translation:', key="translation")

        if st.button('Verify Translation'):
            if user_translation:
                st.session_state.translation_input = user_translation
                correction = verify_translation(st.session_state.generated_sentence, user_translation)

                st.markdown('<div class="feedback">', unsafe_allow_html=True)
                st.subheader('Translation Feedback:')
                st.write(correction)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.error("Please enter a translation before verifying.")

        st.markdown('</div>', unsafe_allow_html=True)