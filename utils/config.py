import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    
    # System Settings
    VOICE_ENABLED = os.getenv("VOICE_ENABLED", "true").lower() == "true"
    ALWAYS_LISTENING = os.getenv("ALWAYS_LISTENING", "false").lower() == "true"
    
    # Paths
    DB_PATH = os.path.join(os.getcwd(), "memory.db")
