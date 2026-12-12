from fastapi import APIRouter
from pydantic import BaseModel
from app.core.logger import logger
from app.core.database import save_scan

router = APIRouter()


class URLRequest(BaseModel):
    url: str


@router.post("/check-url")
def check_url(data: URLRequest):
    url = data.url.strip()
    logger.info(f"Checking URL: {url}")

    warnings = []

    if not url.startswith("https://"):
        warnings.append("URL does not use secure HTTPS protocol")

    if "@" in url:
        warnings.append("URL contains '@' symbol, often used in phishing")

    if len(url) > 75:
        warnings.append("URL is unusually long")

    if len(warnings) == 0:
        risk_level = "LOW"
    elif len(warnings) == 1:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    save_scan("URL", url, risk_level, warnings)

    return {
        "url": url,
        "risk_level": risk_level,
        "warnings": warnings
    }