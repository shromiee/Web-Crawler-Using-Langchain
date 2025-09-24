# 🌐 LangChain Web Crawler & Cleaner

This assignment is a web crawler using Langchain and Ollama as the LLM
It includes:
- `crawler_agent.py` → Crawl a website and save raw text
- `cleaner_agent.py` → Clean raw text using OpenAI LLM and export CSV
- `app.py` → Streamlit web interface for crawling, cleaning, and downloading results

---

Installation
1. Clone or unzip this project.  
2. Install dependencies:
   bash
   pip install -r requirements.txt
   
3. Set your OpenAI API key (It is better to use OpenAI than Ollama):
   - Linux/Mac:
     bash
     export OPENAI_API_KEY="your_api_key"
     
   - Windows (Powershell):
     powershell
     setx OPENAI_API_KEY "your_api_key"
     (IF USING OLLAMA NO NEED TO SET API)

---


### HOW TO USE
Run the Streamlit app:
```bash
streamlit run app.py
```
Then open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 📂 Output
- `raw_data.txt` → Raw webpage text
- `output.csv` → Side-by-side unclean + cleaned text
