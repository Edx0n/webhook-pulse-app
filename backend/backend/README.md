# Webhook Pulse API

![badge0](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)
![badge1](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

## Overview

This is the backend API for the Webhook Pulse service. It provides endpoints to manage webhook subscriptions, ingest events, and view delivery logs.

## Features

-   **Webhook Management:** Create, read, update, and delete webhook subscriptions.
-   **Event Ingestion:** Simulate sending events to configured webhooks.
-   **Delivery Logging:** View a log of event delivery attempts and their status.

## Tech Stack

-   **Language:** Python 3.11
-   **Framework:** FastAPI
-   **Data Storage:** In-memory (for demonstration purposes)

## Getting Started

### Prerequisites

-   Python 3.11+
-   pip

### Installation

1.  Clone the repository and navigate to the `backend/` directory:
    ```bash
    git clone <your-repo-url>
    cd webhook-pulse-app/backend
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Run

Start the FastAPI development server:

```bash
 uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Reference

| Endpoint             | Method | Description                                       | Request Body Schema                               |
| :------------------- | :----- | :------------------------------------------------ | :------------------------------------------------ | 
| `/webhooks/`         | `GET`  | List all registered webhooks.                     | N/A                                               |
| `/webhooks/`         | `POST` | Register a new webhook.                           | `WebhookCreate`                                   |
| `/webhooks/{id}`     | `GET`  | Retrieve a specific webhook by ID.                | N/A                                               |
| `/webhooks/{id}`     | `PUT`  | Update an existing webhook by ID.                | `WebhookUpdate`                                   |
| `/webhooks/{id}`     | `DELETE`| Delete a webhook by ID.                          | N/A                                               |
| `/webhooks/{id}/send`| `POST` | Simulate sending an event to a webhook.           | JSON payload (e.g., `{"key": "value"}`)
| `/webhooks/delivery_log` | `GET`  | Retrieve the delivery log entries.                | N/A                                               |

**Schema Definitions:**

-   **`WebhookBase`**: `{ "name": "string", "url": "url", "description": "string (optional)" }`
-   **`WebhookCreate`**: Extends `WebhookBase`.
-   **`WebhookUpdate`**: Extends `WebhookBase`.
-   **`Webhook`**: `{ "id": "string", "name": "string", "url": "url", "description": "string (optional)", "created_at": "datetime", "updated_at": "datetime" }`
-   **`DeliveryLogEntry`**: `{ "id": "string", "webhook_id": "string", "payload": "object", "status": "string", "timestamp": "datetime", "response_code": "integer (optional)", "response_body": "string (optional)" }`
