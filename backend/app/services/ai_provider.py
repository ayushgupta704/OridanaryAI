import os
from app.core.config import settings

class AIProvider:
    """
    Theory:
    To avoid platform dependency and lock-in, the AIProvider wraps LLM clients (OpenAI, Gemini, Groq)
    into a unified call contract.

    Purpose ('Why'):
    Groq provides ultra-high-speed inference (Llama 3 at 500+ tok/s), which guarantees instant dashboard
    loading times without waiting for slow API response lags.

    Implementation ('How'):
    Configure the OpenAI client SDK to point to Groq's custom Base URL (`https://api.groq.com/openai/v1`)
    using the Llama 3 models.
    """
    def __init__(self, provider_name: str = "groq"):
        self.provider = provider_name.lower()
        self.openai_key = settings.OPENAI_API_KEY
        self.gemini_key = settings.GEMINI_API_KEY
        self.groq_key = settings.GROQ_API_KEY
        
    def generate_explanation(self, prompt: str) -> str:
        if self.provider == "groq" and self.groq_key:
            return self._call_groq(prompt)
        elif self.provider == "openai" and self.openai_key:
            return self._call_openai(prompt)
        elif self.provider == "gemini" and self.gemini_key:
            return self._call_gemini(prompt)
        else:
            # Fallback mock explanation if keys are missing
            return (
                f"[Developer Alert: No API Key provided for '{self.provider.upper()}'] "
                f"Generated default review template for context: {prompt[:80]}..."
            )
            
    def _call_groq(self, prompt: str) -> str:
        try:
            from openai import OpenAI
            # Query Groq using the standard OpenAI client wrapper
            client = OpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=self.groq_key
            )
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=250
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"[Groq LLama3 Error: {str(e)}] Fallback explanation generated."

    def _call_openai(self, prompt: str) -> str:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.openai_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=250
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"[OpenAI Error: {str(e)}] Fallback explanation generated."

    def _call_gemini(self, prompt: str) -> str:
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.gemini_key)
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"[Gemini Error: {str(e)}] Fallback explanation generated."
