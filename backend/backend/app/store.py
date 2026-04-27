from typing import List, Dict, Optional
from datetime import datetime, timezone
import uuid
from app.schemas.webhook import Webhook, WebhookCreate, WebhookUpdate, DeliveryLogEntry

# In-memory storage
_webhooks: Dict[str, Webhook] = {}
_delivery_log: List[DeliveryLogEntry] = []

def _now():
    return datetime.now(timezone.utc)

def _seed_data():
    global _webhooks
    webhook1 = Webhook(
        id=str(uuid.uuid4()),
        name="GitHub Push Events",
        url="https://example.com/github/push",
        description="Receives GitHub push notifications",
        created_at=_now(),
        updated_at=_now()
    )
    webhook2 = Webhook(
        id=str(uuid.uuid4()),
        name="Stripe Webhooks",
        url="https://example.com/stripe/events",
        description="Handles Stripe payment events",
        created_at=_now(),
        updated_at=_now()
    )
    webhook3 = Webhook(
        id=str(uuid.uuid4()),
        name="Internal Service Alert",
        url="https://internal.example.com/alerts",
        description="For internal system alerts",
        created_at=_now(),
        updated_at=_now()
    )
    _webhooks[webhook1.id] = webhook1
    _webhooks[webhook2.id] = webhook2
    _webhooks[webhook3.id] = webhook3

    _delivery_log.append(DeliveryLogEntry(
        id=str(uuid.uuid4()),
        webhook_id=webhook1.id,
        payload={"ref": "refs/heads/main", "before": "abc", "after": "def"},
        status="sent",
        timestamp=_now() - 1 * 60 * 60, # 1 hour ago
        response_code=200
    ))
    _delivery_log.append(DeliveryLogEntry(
        id=str(uuid.uuid4()),
        webhook_id=webhook2.id,
        payload={"type": "charge.succeeded", "data": {"id": "ch_123"}},
        status="failed",
        timestamp=_now() - 30 * 60, # 30 minutes ago
        response_code=500,
        response_body="Internal Server Error"
    ))

_seed_data()

def get_all_webhooks() -> List[Webhook]:
    return list(_webhooks.values())

def get_webhook_by_id(id: str) -> Optional[Webhook]:
    return _webhooks.get(id)

def create_webhook(webhook_data: WebhookCreate) -> Webhook:
    new_id = str(uuid.uuid4())
    new_webhook = Webhook(
        id=new_id,
        name=webhook_data.name,
        url=webhook_data.url,
        description=webhook_data.description,
        created_at=_now(),
        updated_at=_now()
    )
    _webhooks[new_id] = new_webhook
    return new_webhook

def update_webhook(id: str, webhook_data: WebhookUpdate) -> Optional[Webhook]:
    if id not in _webhooks:
        return None
    
    existing_webhook = _webhooks[id]
    update_data = webhook_data.dict(exclude_unset=True)
    
    updated_webhook = existing_webhook.copy(update=update_data)
    updated_webhook.updated_at = _now()
    
    _webhooks[id] = updated_webhook
    return updated_webhook

def delete_webhook(id: str) -> bool:
    if id in _webhooks:
        del _webhooks[id]
        return True
    return False

def get_delivery_log() -> List[DeliveryLogEntry]:
    return _delivery_log

# In a real application, you would add functions here to:
# - Persist data to a database (e.g., PostgreSQL, MongoDB)
# - Implement the actual webhook sending logic with retries (e.g., using Celery, RQ, or asyncio tasks)
# - Add more sophisticated logging and monitoring
