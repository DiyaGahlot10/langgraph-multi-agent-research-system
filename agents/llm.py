from langchain_google_genai import ChatGoogleGenerativeAI

from utils.config import GEMINI_API_KEY

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    google_api_key=GEMINI_API_KEY,
    temperature=0.2,
)
