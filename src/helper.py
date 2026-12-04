from deep_translator import GoogleTranslator
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langdetect import detect

SUPPORTED_LANGS = {
    "en": "english", "hi": "hindi", "bn": "bengali", "pa": "punjabi",
    "or": "odia", "ml": "malayalam", "te": "telugu", "gu": "gujarati",
}


# Read all PDFs in a folder
def load_pdf_file(path):
    return DirectoryLoader(path, glob="*.pdf", loader_cls=PyPDFLoader).load()


# Cut the text into small chunks
def text_split(documents):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=20)
    return splitter.split_documents(documents)


# Turn text into 384-number vectors
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


# langdetect can't recognise Odia, so users must pick it manually
def detect_language(text):
    try:
        lang = detect(text)
        return lang if lang in SUPPORTED_LANGS else "en"
    except Exception:
        return "en"


def translate_to_english(text, lang):
    return text if lang == "en" else GoogleTranslator(source="auto", target="en").translate(text)


def translate_from_english(text, lang):
    return text if lang == "en" else GoogleTranslator(source="en", target=lang).translate(text)