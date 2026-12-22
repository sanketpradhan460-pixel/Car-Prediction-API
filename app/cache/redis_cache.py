import json
import logging
import redis
from app.core.config import settings

try:
    redis_client = (
        redis.Redis.from_url(
            settings.REDIS_URL,
            socket_connect_timeout=2,
            socket_timeout=2,
            decode_responses=True,
        )
        if settings.REDIS_URL
        else None
    )
except Exception as exc:
    logging.warning(f"Invalid REDIS_URL, disabling Redis cache: {exc}")
    redis_client = None


def get_cached_prediction(key: str):
    if redis_client is None:
        return None
    try:
        value = redis_client.get(key)
        if value is not None:
            return json.loads(value)
    except redis.RedisError as exc:
        logging.warning(f"Redis GET failed, bypassing cache: {exc}")
    return None


def set_cache_prediction(key: str, value: float, expiration: int = 3600):
    if redis_client is None:
        return
    try:
        redis_client.setex(key, expiration, json.dumps(value))
    except redis.RedisError as exc:
        logging.warning(f"Redis SET failed, skipping cache write: {exc}")


