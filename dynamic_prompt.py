from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate


load_dotenv()

llm = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen")


import streamlit as st 

st.header("Research Tool ")

# dynamic prompting 

paper_input = st.selectbox ("Click the research paper ",["Large Language Models: From Internal Architecture and Distributed Training Optimisation to Adaptation Strategies","A Survey of Large Language Models","STARS: Extending Interactive Task Learning with Large Language Models"])

style_input = st.selectbox("Choose the input style ",["Beginner-Friendly","Practical / Application-Based","mathmetical","programming/Cooding"])

length_input = st.selectbox("enter length os input",['1 paragraph',"Couple of paragraph","More"])

template = PromptTemplate(
    template="""
Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}
Explanation Length: {length_input}

1. Mathematical Details:
   - Include relevant mathematical equations if present in the paper.
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.
2. Analogies:
   - Use relatable analogies to simplify complex ideas.

If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.
Ensure the summary is clear, accurate, and aligned with the provided style and length.
""",
    input_variables=["paper_input", "style_input", "length_input"],
)

prompts = template.invoke({
    "paper_input":paper_input,
      "style_input":style_input,
        "length_input":length_input
})

if st.button("summerize"):
    result = llm.invoke(prompts)
    st.write(result.text)