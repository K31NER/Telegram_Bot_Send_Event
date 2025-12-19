from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    TELEGRAM_TOKEN: str 
    CHAT_ID: int
    
    class Config:
        env_file = ".env"
        extra = "ignore"
        
settings = Settings()