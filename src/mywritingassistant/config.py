from pydantic_settings import BaseSettings

class Config(BaseSettings):
    anthropic_api_key: str
    model: str = "claude-sonnet-4-5"
    temperature: float = 0.7
    max_tokens: int = 1000

    class Config:
        env_file = ".env"


config = Config()