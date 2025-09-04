from pydantic import BaseModel, AnyUrl
from typing import Optional, List

class CreateUrl(BaseModel):
    url: AnyUrl
    validity: Optional[int] = 30
    shortcode: Optional[str]

class UrlResponse(BaseModel):
    shortLink: str
    expiry: str

class ClickInfo(BaseModel):
    timestamp: str
    referrer: Optional[str]
    geo: Optional[str]

class UrlStats(BaseModel):
    totalClicks: int
    originalUrl: AnyUrl
    createdAt: str
    expiry: str
    clickDetails: List[ClickInfo]
