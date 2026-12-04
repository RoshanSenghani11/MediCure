# 🏥 MediCure AI

A multilingual health awareness chatbot that answers questions using WHO fact sheets.

> ⚠️ For educational use only. This is not medical advice. In an emergency, contact emergency services.

## ✨ Features
- Answers based on WHO fact sheets (RAG)
- Simple, easy-to-understand language
- English, Hindi, Gujarati, Bengali, Punjabi, Odia, Malayalam and Telugu
- Voice input and read-aloud (depends on browser support)
- Remembers the previous question for follow-ups

## 🛠️ Tech Stack
| Part | Technology |
|---|---|
| Backend | Python, Flask |
| AI framework | LangChain |
| LLM | Groq (`openai/gpt-oss-20b`) |
| Embeddings | `all-MiniLM-L6-v2` |
| Vector database | Pinecone |
| Frontend | HTML, CSS, JavaScript |

## ⚙️ How It Works
Question → search WHO content in Pinecone → Groq writes a simple answer → translated if needed

## 🚀 Setup
You need Python 3.10, a [Groq](https://console.groq.com) key and a [Pinecone](https://www.pinecone.io) key.

```bash
git clone https://github.com/RoshanSenghani11/MediCure-AI.git
cd MediCure-AI
python -m venv med
med\Scripts\activate      # macOS/Linux: source med/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```text
GROQ_API_KEY=your_key
PINECONE_API_KEY=your_key
```

Create a `Data` folder, add WHO fact sheet PDFs, then run:

```bash
python store_index.py   # builds the index (replaces an existing "medicure" index)
python app.py
```

Open http://127.0.0.1:5001

## 📁 Project Structure
```text
├── app.py
├── store_index.py
├── setup.py
├── requirements.txt
├── src/          # helper functions and prompt
├── templates/    # chat.html
└── static/       # CSS and JavaScript
```

## 📌 Limitations
- Answers only cover the uploaded topics and can be wrong
- Dashboard and alerts show sample data
- Translations may contain mistakes

## 📚 Data Source
[World Health Organization fact sheets](https://www.who.int/news-room/fact-sheets). The PDFs are not included in this repository. This project is not affiliated with or endorsed by WHO.

## 👤 Author
Roshan Senghani