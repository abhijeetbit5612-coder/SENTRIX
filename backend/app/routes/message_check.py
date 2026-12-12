from fastapi import APIRouter
from pydantic import BaseModel
from app.core.logger import logger
from app.core.database import save_scan
from app.core.ai_analyser import analyze_with_ai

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
    rule_score = 0

    # 1. Rule-based checks
    found_keywords = [kw for kw in SCAM_KEYWORDS if kw in lower_msg]
    if found_keywords:
        warnings.append(f"Suspicious scam keywords detected: {', '.join(found_keywords)}")
        rule_score += min(30 + (len(found_keywords) - 1) * 15, 60)

    if "http://" in lower_msg:
        warnings.append("Message contains an insecure HTTP link")
        rule_score += 25

    if "@" in message and ("http://" in lower_msg or "https://" in lower_msg):
        warnings.append("Message contains a link with '@' symbol (possible phishing)")
        rule_score += 30

    rule_score = min(rule_score, 100)

    # 2. Gemini AI analysis
    ai_result = analyze_with_ai(message, scan_type="message")
    ai_enabled = ai_result["ai_enabled"]
    ai_score = ai_result["ai_score"]

    # 3. Hybrid Score (40% Rules + 60% AI; fallback to Rules if AI is off)
    if ai_enabled:
        final_score = round((0.4 * rule_score) + (0.6 * ai_score))
    else:
        final_score = rule_score

    # 4. Final Risk Level
    if final_score >= 70:
        risk_level = "HIGH"
    elif final_score >= 35:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    save_scan("MESSAGE", message, risk_level, warnings)

    return {
        "message": message,
        "risk_level": risk_level,
        "final_score": final_score,
        "rule_score": rule_score,
        "ai_score": ai_score,
        "scam_category": ai_result["scam_category"],
        "explanation": ai_result["explanation"],
        "ai_enabled": ai_enabled,
        "warnings": warnings,
    }