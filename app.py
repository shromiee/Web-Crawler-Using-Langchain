# app.py
import streamlit as st
import pandas as pd
from langchain_community.document_loaders.web_base import WebBaseLoader
from langchain_community.chat_models import ChatOllama

def crawl_website(url):
    loader = WebBaseLoader(url)
    documents = loader.load()
    raw_text = "\n".join([doc.page_content for doc in documents])
    return raw_text

def clean_with_llm(raw_text, user_prompt):
    llm = ChatOllama(model="llama2")  
    prompt = f"""
    You are a data cleaner. 
    Instructions: {user_prompt} ✍️
    
    Text:
    {raw_text}
    """
    response = llm.invoke(prompt)
    return response.content

# Streamlit
st.title("🌐 Simple Web Crawler & Cleaner with LangChain")

url = st.text_input("Enter a URL to crawl:")  # 🌐 Paste URL here
user_prompt = st.text_area("Enter your cleaning prompt:", 
                           "Remove ads, menus, and keep only meaningful readable content.")  # ✍️ Modify prompt

if st.button("🚀 Run Crawler"):
    if url.strip() == "":
        st.error("Please enter a valid URL 🌐")
    else:
        with st.spinner("Crawling website..."):
            raw_data = crawl_website(url)
        st.success("✅ Website crawled successfully!")

        with st.spinner("Cleaning data with LLM..."):
            clean_data = clean_with_llm(raw_data, user_prompt)
        st.success("✅ Data cleaned successfully!")

        st.subheader("📌 Raw Data (Uncleaned)")
        st.text_area("Unclean Data", raw_data[:2000] + " ...", height=200)

        st.subheader("📌 Clean Data")
        st.text_area("Clean Data", clean_data, height=200)

        df = pd.DataFrame({
            "Unclean Data": [raw_data],
            "Clean Data": [clean_data]
        })

        csv = df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8")

        st.download_button(
            label="💾 Download CSV",
            data=csv,
            file_name="output.csv",
            mime="text/csv"
        )
