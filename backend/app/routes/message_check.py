from fastapi import APIRouter
from pydantic import BaseModel
from app.core.logger import logger
from app.core.database import save_scan

router = APIRouter()


class MessageRequest(BaseModel):
    message: str


SCAM_KEYWORDS = [
    "urgent", "kyc", "otp", "account block", "account suspended",
    "verify now", "click here", "lottery", "winner", "prize",
    "bank alert", "update immediately", "limited time", "free money"
]


@router.post("/check-message")
def check_message(data: MessageRequest):
    message = data.message.strip()
    lower_msg = message.lower()
    logger.info(f"Checking Message: {message[:50]}")

    warnings = []

    found_keywords = [kw for kw in SCAM_KEYWORDS if kw in lower_msg]
    if found_keywords:
        warnings.append(f"Suspicious scam keywords detected: {', '.join(found_keywords)}")

    if "http://" in lower_msg:
        warnings.append("Message contains an insecure HTTP link")

    if "@" in message and ("http://" in lower_msg or "https://" in lower_msg):
        warnings.append("Message contains a link with '@' symbol (possible phishing)")

    if len(warnings) == 0:
        risk_level = "LOW"
    elif len(warnings) == 1:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    save_scan("MESSAGE", message, risk_level, warnings)

    return {
        "message": message,
        "risk_level": risk_level,
        "warnings": warnings
    }