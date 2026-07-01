"""Configuration."""
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    secret_key: str = Field(default="g4_bias-secret-key", alias="G2_SECRET_KEY")
    jwt_secret: str = Field(default="g4_bias-jwt-secret", alias="G2_JWT_SECRET")
    auth_enabled: bool = Field(default=True, alias="G2_AUTH_ENABLED")
    prometheus_port: int = Field(default=8111, alias="G2_PROMETHEUS_PORT")
    class Config:
        env_prefix = "G2_"
        case_sensitive = False

settings = Settings()
