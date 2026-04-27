from fastapi import APIRouter, HTTPException, status
from typing import List, Optional
from app import store
from app.schemas import webhook as webhook_schema

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"]
)

@router.get("/", response_model=List[webhook_schema.Webhook])
def get_webhooks():
    return store.get_all_webhooks()

@router.post("/", response_model=webhook_schema.Webhook, status_code=status.HTTP_201_CREATED)
def create_webhook(webhook: webhook_schema.WebhookCreate):
    return store.create_webhook(webhook)

@router.get("/{id}", response_model=webhook_schema.Webhook)
def get_webhook(id: str):
    webhook = store.get_webhook_by_id(id)
    if webhook is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Webhook not found")
    return webhook

@router.put("/{id}", response_model=webhook_schema.Webhook)
def update_webhook(id: str, webhook: webhook_schema.WebhookUpdate):
    updated_webhook = store.update_webhook(id, webhook)
    if updated_webhook is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Webhook not found")
    return updated_webhook

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_webhook(id: str):
    if not store.delete_webhook(id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Webhook not found")
    return

@router.post("/{id}/send", status_code=status.HTTP_202_ACCEPTED)
def send_webhook_event(id: str, payload: dict):
    # In a real app, this would trigger the actual sending and retries
    # For this example, we'll just log it and return success
    webhook = store.get_webhook_by_id(id)
    if webhook is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Webhook not found")
    
    print(f"Simulating sending event to webhook {id}: {payload}")
    # TODO: Implement actual sending and retry logic here
    return {"message": "Event processing initiated"}

@router.get("/delivery_log", response_model=List[webhook_schema.DeliveryLogEntry])
def get_delivery_log():
    # In a real app, this would fetch from a persistent store
    return store.get_delivery_log()
