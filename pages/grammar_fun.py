# import streamlit as st
# import openai

# from openai import OpenAI
# client = OpenAI(api_key="API_KEY")


# def generate_grammar_exercise():
#     # Using OpenAI to generate a grammar exercise
#     completion = client.chat.completions.create(
#       model="gpt-3.5-turbo",
#       messages=[
#       {"role": "system", "content": "You are a language teacher. your job is to tech people english grammar, via fun and interesting short exercises by sharing with them some fill in the blanks or multiple choice questions. Please give one question only"},
#       {"role": "user", "content": "Create a fun grammar exercise (fill in the blanks or multiple choice) based on English language. Please give one question only"}
#       ]
#     )
#     print(completion.choices[0].message.content)
#     return completion.choices[0].message.content.strip()

# def check_answer(question, user_answer):
#     # Using OpenAI to check the user's answer and provide feedback
#     completion = client.chat.completions.create(
#       model="gpt-3.5-turbo",
#       messages=[
#       {"role": "system", "content": "You are a language teacher. your job is to tech people english grammar. you will be give a question and an answer, both by the user. you have to evaluate it and share feedback. please be supportive and helpful."},
#       {"role": "user", "content": f"Question: {question}\nAnswer: {user_answer}\nEvaluate the correctness of the answer and provide feedback:"}
#       ]
#     )
#     print(completion.choices[0].message.content)
#     return completion.choices[0].message.content.strip()



# def app():
#     st.header('Grammar and Fun')
#     st.write('Sharpen your grammar skills with these exercises.')

#     # State management for exercise generation and user input
#     if 'exercise' not in st.session_state:
#         st.session_state.exercise = None
#     if 'user_response' not in st.session_state:
#         st.session_state.user_response = ''

#     # Generate exercise button
#     if st.button('Start'):
#         st.session_state.exercise = generate_grammar_exercise()
    
#     if st.session_state.exercise:
#         st.subheader('Exercise:')
#         st.write(st.session_state.exercise)

#         # User input for response
#         user_response = st.text_input('Your answer:', key="response")

#         if st.button('Check Answer'):
#             if user_response:
#                 st.session_state.user_response = user_response
#                 feedback = check_answer(st.session_state.exercise, user_response)
#                 st.subheader('Feedback on Your Answer:')
#                 st.write(feedback)
#             else:
#                 st.error("Please enter an answer before checking.")

import streamlit as st
import openai

from openai import OpenAI
client = OpenAI(api_key="API_KEY")


def generate_grammar_exercise():
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a language teacher. your job is to tech people english grammar, via fun and interesting short exercises by sharing with them some fill in the blanks or multiple choice questions. Please give one question only"},
      {"role": "user", "content": "Create a fun grammar exercise (fill in the blanks or multiple choice) based on English language. Please give one question only"}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()

def check_answer(question, user_answer):
    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a language teacher. your job is to tech people english grammar. you will be give a question and an answer, both by the user. you have to evaluate it and share feedback. please be supportive and helpful."},
      {"role": "user", "content": f"Question: {question}\nAnswer: {user_answer}\nEvaluate the correctness of the answer and provide feedback:"}
      ]
    )
    print(completion.choices[0].message.content)
    return completion.choices[0].message.content.strip()


def app():
    # 🎨 CSS ONLY (no logic touched)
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

        /* Card container */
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

    st.header('Grammar and Fun')
    st.write('Sharpen your grammar skills with these exercises.')

    if 'exercise' not in st.session_state:
        st.session_state.exercise = None
    if 'user_response' not in st.session_state:
        st.session_state.user_response = ''

    if st.button('Start'):
        st.session_state.exercise = generate_grammar_exercise()
    
    if st.session_state.exercise:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.subheader('Exercise:')
        st.write(st.session_state.exercise)

        user_response = st.text_input('Your answer:', key="response")

        if st.button('Check Answer'):
            if user_response:
                st.session_state.user_response = user_response
                feedback = check_answer(st.session_state.exercise, user_response)

                st.markdown('<div class="feedback">', unsafe_allow_html=True)
                st.subheader('Feedback on Your Answer:')
                st.write(feedback)
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.error("Please enter an answer before checking.")

        st.markdown('</div>', unsafe_allow_html=True)