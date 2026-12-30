import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("AQ.Ab8RN6L6q5gbZPGcmDN-PKx5xblI7JV4FILGudzyuduX0Ngcdw"),
    temperature=0.2,
)