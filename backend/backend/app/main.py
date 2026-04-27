from fastapi import FastAPI
from app.routers import webhooks

app = FastAPI()

app.include_router(webhooks.router)
