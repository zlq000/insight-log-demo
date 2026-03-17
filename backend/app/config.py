from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # 基础配置
    APP_NAME: str = "InsightLog"
    DEBUG: bool = True
    API_PREFIX: str = "/api/v1"
    
    # 数据库
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/insight_log"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 天
    
    # AI 配置
    LLM_PROVIDER: str = "openai"  # openai / langbridge
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_BASE_URL: Optional[str] = None
    LANGBRIDGE_API_KEY: Optional[str] = None
    LANGBRIDGE_BASE_URL: Optional[str] = None
    
    # 模型配置
    EMBEDDING_MODEL: str = "text-embedding-ada-002"
    CHAT_MODEL: str = "gpt-3.5-turbo"
    
    # 推送配置
    PUSH_ENABLED: bool = False
    PUSH_MORNING_TIME: str = "07:00"
    PUSH_EVENING_TIME: str = "22:30"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
