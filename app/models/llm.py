import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

class LLMModel:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable not set in .env")
        self.client = genai.Client(api_key=self.api_key)
        self.model = "gemini-3.5-flash-lite"

    def answer_query(self, query, context_docs):
        context_text = "\n\n".join([doc["text"] for doc in context_docs])
        system_prompt = (
            "You are an AI research assistant helping users understand documents. "
            "Answer the user's question based on the provided context from their documents. "
            "Be helpful, clear, and concise. Only say you don't know if the context "
            "is completely unrelated to the question."
        )
        user_prompt = f"Context from documents:\n{context_text}\n\nQuestion: {query}\nAnswer:"

        response = self.client.models.generate_content(
            model=self.model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.3,
                max_output_tokens=500,
            ),
        )
        return response.text