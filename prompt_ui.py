       # -----Static Prompt------#
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

import streamlit as st 

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",
                )


st.header("Research Tool")
user_input = st.text_input("Enter your ptompt")

if st.button("summarize") :
    result = llm.invoke(user_input)
    st.write(result.text)




