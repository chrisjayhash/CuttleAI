"""Environment-backed application configuration."""
import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-only-change-me")
    API_PREFIX = os.getenv("API_PREFIX", "/api/v1")
