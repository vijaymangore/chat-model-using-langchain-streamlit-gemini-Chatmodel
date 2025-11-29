#Import dependencies
import os
import streamlit as st
import langchain
import langchain_google_genai
import dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv# to access .env file or read variable present inside the .env file

load_dotenv() # readed the .env file
#accesing api key and moddel
os.environ["GOOGLE_API_KEY"]=os.getenv("api_key")


chat_model= ChatGoogleGenerativeAI(model="gemini-2.5-pro") # model called

if "converse" not in st.session_state:
    st.session_state["converse"]=[]
    st.session_state["memory"]=[]
    st.session_state["memory"].append("system","answer a like a genius")

prompt=st.chat_input("say something")

if prompt:
    st.session_state["memory"].append(("human",prompt))
    with st.chat_message("user"):
        st.write(prompt)

    output=chat_model.invoke(st.session_state["memory"])  
    st.session_state["memory"].append(("ai",output.content))  
        
    st.session_state["converse"].append({"role":"human","data":prompt})
    st.session_state["converse"].append({"role":"ai","data":output.content})


    if prompt=="bye":
        st.session_state["converse"]=[]
        st.session_state["memory"]=[]

for y in st.session_state["converse"]:
     with st.chat_message(y["role"]):
         st.write(y["data"]) 







