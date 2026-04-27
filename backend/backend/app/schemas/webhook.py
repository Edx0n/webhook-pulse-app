from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Dict, Any
from datetime import datetime

class WebhookBase(BaseModel):
    name: str
    url: HttpUrl
    description: Optional[str] = None

class WebhookCreate(WebhookBase):
    pass

class WebhookUpdate(WebhookBase):
    pass

class Webhook(WebhookBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class DeliveryLogEntry(BaseModel):
    id: str
    webhook_id: str
    payload: Dict[str, Any]
    status: str # e.g., 'sent', 'failed', 'retrying'
    timestamp: datetime
    response_code: Optional[int] = None
    response_body: Optional[str] = None
