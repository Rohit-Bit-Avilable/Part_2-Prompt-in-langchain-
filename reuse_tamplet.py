from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt


load_dotenv()

llm = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen")


import streamlit as st 

st.header("Research Tool ")

# dynamic prompting 

paper_input = st.selectbox ("Click the research paper ",["Large Language Models: From Internal Architecture and Distributed Training Optimisation to Adaptation Strategies","A Survey of Large Language Models","STARS: Extending Interactive Task Learning with Large Language Models"])

style_input = st.selectbox("Choose the input style ",["Beginner-Friendly","Practical / Application-Based","mathmetical","programming/Cooding"])

length_input = st.selectbox("enter length os input",['1 paragraph',"Couple of paragraph","More"])
tamplete = load_prompt('tampelte.json')

prompts =tamplete.invoke({
    "paper_input":paper_input,
      "style_input":style_input,
        "length_input":length_input
})

if st.button("summerize"):
    result = llm.invoke(prompts)
    st.write(result.text)