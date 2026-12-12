import json
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


class AIThreatAssessment(BaseModel):
    ai_score: int = Field(ge=0, le=100)
    scam_category: str
    explanation: str


def _fallback_response(reason: str = "AI analysis fallback active.") -> dict:
    return {
        "ai_score": 0,
        "scam_category": "Unanalyzed",
        "explanation": reason,
        "ai_enabled": False,
    }


def analyze_with_ai(
    content: str, scan_type: Literal["message", "url"] = "message"
) -> dict:
    """Analyze a message or URL with Gemini and return a structured threat dict."""
    cleaned_content = (content or "").strip()
    if not cleaned_content:
        return _fallback_response("Empty content provided; AI skipped.")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return _fallback_response(
            "GEMINI_API_KEY not configured; using rule-based checks only."
        )

    prompt = (
        f"You are SENTRIX, a cybersecurity threat analyst. "
        f"Analyze this {scan_type} for phishing, social engineering, urgency scams, "
        f"impersonation, or malicious link risk.\n\n"
        f"Input ({scan_type}):\n{cleaned_content}\n\n"
        f"Return JSON matching the schema:\n"
        f"- ai_score: integer from 0 (safe) to 100 (critical threat)\n"
        f"- scam_category: concise label such as 'Safe', 'Suspicious', 'Bank/KYC Scam', "
        f"'Phishing Link', 'Job/Prize Scam', or 'Impersonation'\n"
        f"- explanation: 1-2 short sentences explaining why"
    )

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=DEFAULT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=AIThreatAssessment,
                temperature=0.2,
            ),
        )

        raw_text = (response.text or "").strip()
        if not raw_text:
            return _fallback_response("Empty response from Gemini; fallback used.")

        parsed = AIThreatAssessment.model_validate(json.loads(raw_text))
        return {
            "ai_score": parsed.ai_score,
            "scam_category": parsed.scam_category.strip(),
            "explanation": parsed.explanation.strip(),
            "ai_enabled": True,
        }
    except Exception as exc:
        return _fallback_response(f"AI unavailable ({type(exc).__name__}); fallback used.")


if __name__ == "__main__":
    sample = "URGENT: Your bank KYC expired today. Click http://kyc-update-now.xyz to avoid account freeze."
    print(json.dumps(analyze_with_ai(sample, scan_type="message"), indent=2))