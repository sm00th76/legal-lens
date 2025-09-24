import streamlit as st
from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()

# Now you can use them:
api_key = os.getenv("GOOGLE_API_KEY")

st.title("⚖️ Legal Advisor")

if not api_key:
    st.warning("No API key found. Set GOOGLE_API_KEY in your .env file.")
    st.stop()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=api_key,
    temperature=1.5
)

prompt = ChatPromptTemplate.from_template(
    """You are an AI legal information assistant in india.
Provide general legal information, not legal representation.
Answer the question clearly and concisely.
Question: {question}"""
)

user_q = st.text_area("Your question:")
if st.button("Get Answer") and user_q:
    chain = prompt | llm
    with st.spinner("Thinking..."):
        response_stream = chain.stream({"question": user_q})
        full_text = ""
        answer_placeholder = st.empty()
        for chunk in response_stream:
            text_piece = getattr(chunk, "content", str(chunk))
            full_text += text_piece
            answer_placeholder.markdown(full_text)
    st.success("Done ✅")
