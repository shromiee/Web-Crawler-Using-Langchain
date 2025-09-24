# cleaner_agent.py
import pandas as pd
from langchain_community.chat_models import ChatOllama

def clean_with_llm(raw_text):
    llm = ChatOllama(model="llama2") 
    prompt = f"""
    You are a data cleaner. Clean the following webpage text:
    - Remove HTML artifacts, menus, ads, and unrelated junk.
    - Keep only meaningful readable text.

    Text:
    {raw_text}
    """
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    try:
        with open("raw_data.txt", "r", encoding="utf-8") as f:
            raw_text = f.read()

        clean_text = clean_with_llm(raw_text)

        df = pd.DataFrame({
            "Unclean Data": [raw_text],
            "Clean Data": [clean_text]
        })

        df.to_csv("output.csv", index=False, encoding="utf-8-sig")
        print("[+] Data exported to output.csv")

    except FileNotFoundError:
        print("[-] raw_data.txt not found. Run crawler_agent.py first.")
