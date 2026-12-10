from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt


load_dotenv()
model = ChatOpenAI()

st.header('Reasearch Tool')

#Template

template = load_prompt('template.json')


# fill the placeholder Template

prompt = template.invoke({

    'paper_input': paper_input,
    'style_input':style_input,
    'length_input':length_input,

})

if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)