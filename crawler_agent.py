# crawler_agent.py
from langchain_community.document_loaders import WebBaseLoader

def crawl_website(url):
    loader = WebBaseLoader(url)
    documents = loader.load()
    raw_text = "\n".join([doc.page_content for doc in documents])
    return raw_text

if __name__ == "__main__":
    url = input("https://www.traveloka.com/en-en")  # Change URL kl manual
    raw_data = crawl_website(url)

    with open("raw_data.txt", "w", encoding="utf-8") as f:
        f.write(raw_data)

    print("[+] Raw data saved to raw_data.txt")
