# import streamlit as st
# import requests
# import numpy as np
# import sounddevice as sd
# import io
# from scipy.io.wavfile import write
# import wave
# import openai
# from openai import OpenAI
# client = OpenAI(api_key="API_KEY")



# def speech_to_text(file_path):
#     audio_file= open(file_path, "rb")
#     transcription = client.audio.transcriptions.create(
#       model="whisper-1",
#       file=audio_file
#     )
#     print("transcript:")
#     print(transcription.text)
#     return transcription.text



# def describe_image(image_url):
#     response = client.chat.completions.create(
#       model="gpt-4o",
#       messages=[
#         {
#           "role": "user",
#           "content": [
#             {"type": "text", "text": "describe this image like an IELTS exam"},
#             {
#               "type": "image_url",
#               "image_url": {
#                 "url": image_url,
#               },
#             },
#           ],
#         }
#       ],
#       max_tokens=300,
#     )
#     print("Chat GPT:")
#     print(response.choices[0].message.content)
#     return response.choices[0].message.content



# def compare_descriptions(model_desc, user_desc):
#     st.write(f" Description: {model_desc}")
#     st.write(f"Your Description: {user_desc}")
#     completion = client.chat.completions.create(
#       model="gpt-3.5-turbo",
#       messages=[
#       {"role": "system", "content": "You are a language teacher. you have a predefined description of an image, and also a user written dscription. you just have to judge the language, grammer and vocabolary of the user provided description. keep in mind that the user is a beginner so be supportive and helpful."},
#       {"role": "user", "content": f"Description: {model_desc},user Description: {user_desc}. based on these two respond what all the user can improve in their description of the image "}
#       ]
#     )

#     print(completion.choices[0].message.content)
#     st.subheader('Feedback')
#     st.write(f"Analysis: {completion.choices[0].message.content.strip()}")


# def app():
#     st.header('Image Comprehension')
#     st.write('Learn to understand and describe images in your target language. This task focuses on improving your speaking skills and vocabulary.')

#     if 'image_shown' not in st.session_state:
#         st.session_state.image_shown = False
#     if 'recording_started' not in st.session_state:
#         st.session_state.recording_started = False

#     # Start button to display the image
#     if st.button('Start'):
#         st.session_state.image_shown = True
#         st.session_state.image_generated = False

#     if st.session_state.image_shown:
#         # Display the image
#         print(st.session_state.image_generated)
#         if st.session_state.image_generated == False:
#             url = f"https://picsum.photos/1280/720"
#             response = requests.get(url)
#             image_url = response.url
#             st.session_state.image_url=image_url
#             st.session_state.image_generated = True
#             print(st.session_state.image_generated)
#         st.image(st.session_state.image_url, caption='Describe this image.')
#         st.subheader('You have to describe and talk about what you see in the image. Take yur time look and analyse the image think about what you want to say and then start.\n You will have 30 seconds to speak about it. Focus on rich decription fluid speech.')

#         if st.button('Start Talking'):
#             st.session_state.recording_started = True
#             duration = 30  # seconds
#             sample_rate = 44100  # Sample rate
#             st.write('Recording started... speak now!')
#             myrecording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
#             sd.wait()  # Wait until recording is finished
#             st.write('Recording Done!')
#             st.session_state.recording_started = False
#             # Convert the NumPy array to audio file
#             st.write('Recording stopped.')
#             output_file = "output2.wav"
#             with wave.open(output_file, 'w') as wf:
#                 wf.setnchannels(1)  # Stereo
#                 wf.setsampwidth(2)  # Sample width in bytes
#                 wf.setframerate(sample_rate)
#                 wf.writeframes(myrecording.tobytes())

#             print(f"Audio saved to {output_file}")
#             user_description = speech_to_text("output2.wav")
#             model_description = describe_image(st.session_state.image_url)
#             compare_descriptions(model_description, user_description)


import streamlit as st
import requests
import numpy as np
import sounddevice as sd
import io
from scipy.io.wavfile import write
import wave
import openai
from openai import OpenAI
client = OpenAI(api_key="API_KEY")


def speech_to_text(file_path):
    audio_file= open(file_path, "rb")
    transcription = client.audio.transcriptions.create(
      model="whisper-1",
      file=audio_file
    )
    print("transcript:")
    print(transcription.text)
    return transcription.text


def describe_image(image_url):
    response = client.chat.completions.create(
      model="gpt-4o",
      messages=[
        {
          "role": "user",
          "content": [
            {"type": "text", "text": "describe this image like an IELTS exam"},
            {
              "type": "image_url",
              "image_url": {
                "url": image_url,
              },
            },
          ],
        }
      ],
      max_tokens=300,
    )
    print("Chat GPT:")
    print(response.choices[0].message.content)
    return response.choices[0].message.content


def compare_descriptions(model_desc, user_desc):
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.write(f" Description: {model_desc}")
    st.write(f"Your Description: {user_desc}")

    completion = client.chat.completions.create(
      model="gpt-3.5-turbo",
      messages=[
      {"role": "system", "content": "You are a language teacher. you have a predefined description of an image, and also a user written dscription. you just have to judge the language, grammer and vocabolary of the user provided description. keep in mind that the user is a beginner so be supportive and helpful."},
      {"role": "user", "content": f"Description: {model_desc},user Description: {user_desc}. based on these two respond what all the user can improve in their description of the image "}
      ]
    )

    print(completion.choices[0].message.content)

    st.markdown('<div class="feedback">', unsafe_allow_html=True)
    st.subheader('Feedback')
    st.write(f"Analysis: {completion.choices[0].message.content.strip()}")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


def app():
    # 🎨 CSS (same theme, no logic touched)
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

        /* Feedback box */
        .feedback {
            background: rgba(0,0,0,0.3);
            padding: 15px;
            border-radius: 10px;
            margin-top: 15px;
        }

        /* Image styling */
        img {
            border-radius: 15px;
            margin-top: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.header('Image Comprehension')
    st.write('Learn to understand and describe images in your target language. This task focuses on improving your speaking skills and vocabulary.')

    if 'image_shown' not in st.session_state:
        st.session_state.image_shown = False
    if 'recording_started' not in st.session_state:
        st.session_state.recording_started = False

    if st.button('Start'):
        st.session_state.image_shown = True
        st.session_state.image_generated = False

    if st.session_state.image_shown:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        print(st.session_state.image_generated)
        if st.session_state.image_generated == False:
            url = f"https://picsum.photos/1280/720"
            response = requests.get(url)
            image_url = response.url
            st.session_state.image_url=image_url
            st.session_state.image_generated = True
            print(st.session_state.image_generated)

        st.image(st.session_state.image_url, caption='Describe this image.')

        st.subheader('You have to describe and talk about what you see in the image. Take yur time look and analyse the image think about what you want to say and then start.\n You will have 30 seconds to speak about it. Focus on rich decription fluid speech.')

        if st.button('Start Talking'):
            st.session_state.recording_started = True
            duration = 30
            sample_rate = 44100
            st.write('Recording started... speak now!')

            myrecording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
            sd.wait()

            st.write('Recording Done!')
            st.session_state.recording_started = False

            st.write('Recording stopped.')
            output_file = "output2.wav"

            with wave.open(output_file, 'w') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(myrecording.tobytes())

            print(f"Audio saved to {output_file}")

            user_description = speech_to_text("output2.wav")
            model_description = describe_image(st.session_state.image_url)

            compare_descriptions(model_description, user_description)

        st.markdown('</div>', unsafe_allow_html=True)