from functools import lru_cache #Least Recently Used (LRU) strategy cache

from pydantic import BaseSettings

class Settings(BaseSettings):
    env_name: str = "Local" #Name of the current environment
    base_url: str = "http://localhost:8000" #Domain of the app
    db_url: str = "sqlite:///./shortener.db" #Address of the database

    class Config:
        env_file = ".env" #pydantic loads environment variables from the .env file

@lru_cache 
def get_settings() -> Settings:
    settings = Settings()
    print(f"Loading settings for: {settings.env_name}")
    return settings