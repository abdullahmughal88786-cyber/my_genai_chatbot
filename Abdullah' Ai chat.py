from google import genai
import streamlit as st

def query(user_query):
    api_key ="AIzaSyDgLT3Px3CEaXsuTC6xYCMvUyi7ufqs7pM"
    my_ai = genai.Client(api_key = api_key)

    responce = my_ai.models.generate_content(
        model = "gemini-2.5-flash-preview",
        contents = user_query
    )
    return responce.text

if 'message' not in st.session_state:
    st.session_state.message = []

for i in st.session_state.message:
    with st.chat_message(i["role"]):
        st.markdown(i["msg"])

st.title("Abdullah's Ai")

user_input = st.chat_input("Ask question")

if user_input:
    st.session_state.message.append({
        "role" : "user",
        "msg" : user_input
    })
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("Assistant"):
        with st.spinner("Thinking"):
            result = query(user_input)
            
        st.markdown(user_input)
        st.markdown (result)
    st.session_state.message.append({
        "role" : "Assistant",
        "msg" : result
    })
