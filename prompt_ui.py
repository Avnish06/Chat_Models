from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.header("Research tool")

user_input = st.text_input('Enter your prompt here:')

if st.button('submit'):
    if not user_input.strip():
        st.warning('Please enter a prompt.')
    else:
        model = ChatOpenAI()
        result = model.invoke(user_input)
        st.write(result.content)
