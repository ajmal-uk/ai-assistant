import google.generativeai as genai
from openai import OpenAI
import os
from utils.config import Config
from utils.logger import logger

class LLMManager:
    def __init__(self):
        self.providers = []
        self._setup_providers()
        
    def _setup_providers(self):
        # 1. Google Gemini (Preferred for speed/cost if free tier)
        if Config.GOOGLE_API_KEY:
            try:
                genai.configure(api_key=Config.GOOGLE_API_KEY)
                self.providers.append({
                    "name": "gemini",
                    "client": genai.GenerativeModel('gemini-pro'),
                    "type": "google"
                })
                logger.info("Gemini provider initialized.")
            except Exception as e:
                logger.error(f"Failed to init Gemini: {e}")

        # 2. Groq (Fast inference)
        if Config.GROQ_API_KEY:
            try:
                client = OpenAI(
                    base_url="https://api.groq.com/openai/v1",
                    api_key=Config.GROQ_API_KEY
                )
                self.providers.append({
                    "name": "groq",
                    "client": client,
                    "model": "llama3-70b-8192",
                    "type": "openai_compatible"
                })
                logger.info("Groq provider initialized.")
            except Exception as e:
                logger.error(f"Failed to init Groq: {e}")

        # 3. OpenRouter (Fallback for many models)
        if Config.OPENROUTER_API_KEY:
            try:
                client = OpenAI(
                    base_url="https://openrouter.ai/api/v1",
                    api_key=Config.OPENROUTER_API_KEY
                )
                self.providers.append({
                    "name": "openrouter",
                    "client": client,
                    "model": "anthropic/claude-3-haiku", # Example
                    "type": "openai_compatible"
                })
                logger.info("OpenRouter provider initialized.")
            except Exception as e:
                logger.error(f"Failed to init OpenRouter: {e}")

    async def generate(self, prompt, image_data=None):
        """
        Generates response trying providers in order.
        """
        for provider in self.providers:
            try:
                logger.info(f"Trying provider: {provider['name']}")
                if provider['type'] == 'google':
                    if image_data:
                        # Gemini vision
                        model = genai.GenerativeModel('gemini-pro-vision')
                        response = model.generate_content([prompt, image_data])
                    else:
                        response = provider['client'].generate_content(prompt)
                    return response.text
                
                elif provider['type'] == 'openai_compatible':
                    # OpenAI compatible (Groq, OpenRouter)
                    # Note: Vision support varies, assuming text for now or specific vision models
                    messages = [{"role": "user", "content": prompt}]
                    response = provider['client'].chat.completions.create(
                        model=provider['model'],
                        messages=messages
                    )
                    return response.choices[0].message.content
                    
            except Exception as e:
                logger.error(f"Provider {provider['name']} failed: {e}")
                continue
        
        return "I apologize, but all my language centers are currently offline or unresponsive."
