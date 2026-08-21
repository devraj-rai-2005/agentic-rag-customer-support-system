from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config.settings import settings


embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2",
    google_api_key=settings.GOOGLE_API_KEY
)