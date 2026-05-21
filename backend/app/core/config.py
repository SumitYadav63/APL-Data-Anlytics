from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # RapidAPI Cricbuzz Configuration
    RAPIDAPI_KEY: str = "1dac08dfd8mshd1ece31d443c119p163f32jsn0cbd80b0790c"
    RAPIDAPI_HOST: str = "cricbuzz-cricket.p.rapidapi.com"
    RAPIDAPI_BASE_URL: str = "https://cricbuzz-cricket.p.rapidapi.com"
    
    # Ollama Cloud Configuration
    OLLAMA_API_KEY: str = ""
    OLLAMA_BASE_URL: str = "https://api.ollama.com"
    OLLAMA_MODEL: str = "deepseek-r1:14b"
    
    # Application Configuration
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"
    
    # CORS Configuration
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000"
    ]
    
    # Cache Configuration
    CACHE_TTL: int = 300  # 5 minutes
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
