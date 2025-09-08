"""
Configuration management for the Bedtime Podcast Generator.
"""
import os
import logging
from typing import Optional
from pydantic import validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with validation."""
    
    # ElevenLabs API Configuration
    eleven_api_key: str
    voice_id: str = "charlie"
    
    # Audio Configuration
    output_format: str = "mp3_44100_128"
    chunk_size: int = 2500
    stability: float = 0.5
    similarity_boost: float = 0.5
    style: float = 0.0
    use_speaker_boost: bool = True
    
    # Application Settings
    log_level: str = "INFO"
    output_filename: str = "bedtime_story"
    input_dir: str = "input"
    output_dir: str = "output"
    
    @validator('eleven_api_key')
    def validate_api_key(cls, v):
        if not v or v == "your_elevenlabs_api_key_here":
            raise ValueError("ELEVEN_API_KEY must be set to a valid API key")
        return v
    
    @validator('chunk_size')
    def validate_chunk_size(cls, v):
        if v < 100 or v > 5000:
            raise ValueError("chunk_size must be between 100 and 5000 characters")
        return v
    
    @validator('log_level')
    def validate_log_level(cls, v):
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if v.upper() not in valid_levels:
            raise ValueError(f"log_level must be one of {valid_levels}")
        return v.upper()
    
    class Config:
        env_file = ".env"
        case_sensitive = False


def setup_logging(log_level: str) -> logging.Logger:
    """Set up logging configuration."""
    logging.basicConfig(
        level=getattr(logging, log_level),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)


def get_settings() -> Settings:
    """Get application settings."""
    try:
        return Settings()
    except Exception as e:
        print(f"Configuration error: {e}")
        print("Please check your .env file and ensure all required settings are provided.")
        raise
