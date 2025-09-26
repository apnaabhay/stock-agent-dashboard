from __future__ import annotations
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Optional

# Load env from .env if present
load_dotenv()

class Settings(BaseModel):
    smtp_host: Optional[str] = Field(default=os.getenv("SMTP_HOST"))
    smtp_port: int = Field(default=int(os.getenv("SMTP_PORT", "587")))
    smtp_user: Optional[str] = Field(default=os.getenv("SMTP_USER"))
    smtp_pass: Optional[str] = Field(default=os.getenv("SMTP_PASS"))
    alert_email_to: Optional[str] = Field(default=os.getenv("ALERT_EMAIL_TO"))

    news_api_key: Optional[str] = Field(default=os.getenv("NEWS_API_KEY"))
    news_lang: str = Field(default=os.getenv("NEWS_LANG", "en"))
    news_country: str = Field(default=os.getenv("NEWS_COUNTRY", "us"))

    pct_change_threshold: float = Field(default=float(os.getenv("PCT_CHANGE_THRESHOLD", "2.0")))

SETTINGS = Settings()
