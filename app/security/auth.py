import time
from fastapi import Header, HTTPException
from app.storage.usage import usage_store


# In a real system, API keys would be stored in a database
VALID_API_KEYS = {
    "test-api-key-123"
}

RATE_LIMIT = 100          # requests
WINDOW_SECONDS = 60       # per minute


def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    now = time.time()
    record = usage_store.get(x_api_key)

    if record is None:
        usage_store[x_api_key] = {
            "count": 1,
            "window_start": now,
            "total_requests": 1
        }
        return x_api_key

    # Check if current window expired
    if now - record["window_start"] > WINDOW_SECONDS:
        record["count"] = 1
        record["window_start"] = now
    else:
        record["count"] += 1
        if record["count"] > RATE_LIMIT:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")

    record["total_requests"] += 1
    return x_api_key