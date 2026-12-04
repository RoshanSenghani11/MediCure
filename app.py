from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_pinecone import PineconeVectorStore

from src.helper import SUPPORTED_LANGS, detect_language, get_embeddings
from src.prompt import system_prompt

load_dotenv()
app = Flask(__name__)

store = PineconeVectorStore.from_existing_index("medicure", get_embeddings())
retriever = store.as_retriever(search_kwargs={"k": 3})
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.4,
               max_tokens=2048, reasoning_effort="low")
prompt = ChatPromptTemplate.from_messages([("system", system_prompt), ("human", "{question}")])
chain = prompt | llm | StrOutputParser()


@app.route("/")
def index():
    return render_template("chat.html")


@app.route("/api/analyze-symptoms", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    text = str(data.get("symptoms", "")).strip()
    lang = data.get("language", "en")
    if not text or len(text) > 1000:
        return jsonify(analysis="Please enter up to 1000 characters.", error=True)
    if lang not in SUPPORTED_LANGS:
        lang = "en"
    if lang == "en" and not text.isascii():
        lang = detect_language(text)  # non-English script typed

    try:
        question = text
        if lang != "en":
            question = llm.invoke(f"Translate to English. Reply with only the translation:\n{text}").content
        previous = data.get("previous") or {}
        prev_q = str(previous.get("q", ""))[:1000]
        prev_a = str(previous.get("a", ""))[:1500]
        docs = retriever.invoke(question)
        full_question = question
        if prev_q:
            docs += retriever.invoke(f"{prev_q} {question}")
            full_question = f"Previous question: {prev_q}\nPrevious answer: {prev_a}\nNew question: {question}"
        context = "\n\n".join(dict.fromkeys(d.page_content for d in docs))
        answer = chain.invoke({"context": context, "question": full_question})
        memory = {"q": question, "a": answer}
        if lang != "en":
            answer = llm.invoke(f"Translate into {SUPPORTED_LANGS[lang]}. Use simple everyday spoken words, not formal or bookish ones. Keep common words like dengue or doctor if people normally say them. Reply with only the translation:\n{answer}").content
        return jsonify(analysis=answer, error=False)
    except Exception:
        app.logger.exception("Request failed")
        return jsonify(analysis="Sorry, something went wrong.", error=True)


if __name__ == "__main__":
    app.run(port=5001)