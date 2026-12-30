from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
import streamlit as st
from dotenv import load_dotenv

load_dotenv(
)



llm = ChatGroq(model="openai/gpt-oss-20b")
chat_history = [
    SystemMessage(content="You are a helful ai assistance")
]

while True:
    user_input = input("You:")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == "exit":
        break
    result =llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Ai",result.content)

print (chat_history)