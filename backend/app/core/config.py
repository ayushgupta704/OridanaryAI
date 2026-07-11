import os
from dotenv import load_dotenv

# Load environmental configs
load_dotenv()

class Settings:
    # Project Settings
    PROJECT_NAME: str = "OrdinaryAI"
    VERSION: str = "1.0.0"
    
    # DB URL config (defaults to local SQLite for lean hackathon setup)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ordinary_ai.db")
    
    # API Keys
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    ZEROX_API_KEY: str = os.getenv("ZEROX_API_KEY", "")
    LIFI_API_KEY: str = os.getenv("LIFI_API_KEY", "")
    
    # Base L2 Network Nodes
    BASE_RPC_URL: str = os.getenv("BASE_RPC_URL", "https://mainnet.base.org")
    
    # CROO Escrow Contracts
    CROO_ESCROW_CONTRACT: str = os.getenv("CROO_ESCROW_CONTRACT", "0x0000000000000000000000000000000000000000")
    
    # Redis cache endpoint
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")

settings = Settings()
