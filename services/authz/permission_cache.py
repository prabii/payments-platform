"""Read-through cache of resolved permissions (ADR-014)."""
import json

# ADR-014: permissions are cached for 15 minutes per user.
PERMISSION_CACHE_TTL_SECONDS = 900


def cache_key(user_id: str) -> str:
    return f"authz:perms:{user_id}"


def get_permissions(redis, db, user_id: str) -> list[str]:
    cached = redis.get(cache_key(user_id))
    if cached is not None:
        return json.loads(cached)
    perms = db.load_permissions(user_id)
    redis.setex(cache_key(user_id), PERMISSION_CACHE_TTL_SECONDS, json.dumps(perms))
    return perms
