from __future__ import annotations
import smtplib
from email.mime.text import MIMEText
from typing import List
from stock_agent.config import SETTINGS


def send_email(subject: str, body: str, to_addr: str | None = None):
    to_addr = to_addr or SETTINGS.alert_email_to
    if not (SETTINGS.smtp_host and SETTINGS.smtp_user and SETTINGS.smtp_pass and to_addr):
        raise RuntimeError("Email settings are incomplete. Configure SMTP and ALERT_EMAIL_TO in .env")

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = SETTINGS.smtp_user
    msg["To"] = to_addr

    with smtplib.SMTP(SETTINGS.smtp_host, SETTINGS.smtp_port) as server:
        server.starttls()
        server.login(SETTINGS.smtp_user, SETTINGS.smtp_pass)
        server.send_message(msg)


def format_price_alerts(alerts: List[dict]) -> str:
    lines = ["Price Alerts:"]
    for a in alerts:
        lines.append(f"- {a['ticker']}: {a['price']} ({a['pct_change']:.2f}%) vs prev {a['prev_close']}")
    return "\n".join(lines)
