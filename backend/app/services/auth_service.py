from datetime import datetime, timezone

from app.core.security import create_access_token, verify_password
from app.db.mongo import get_shared_db
from app.schemas.auth import LoginRequest, LoginResponse


async def login_user(payload: LoginRequest) -> LoginResponse:
    shared_db = get_shared_db()

    user = await shared_db["users"].find_one({"email": payload.email.lower(), "is_active": True})
    if user is None:
        raise ValueError("Invalid email or password")

    stored_hash = user.get("password_hash")
    if not stored_hash or not verify_password(payload.password, stored_hash):
        raise ValueError("Invalid email or password")

    tenant_id = user.get("tenant_id")
    tenant = await shared_db["tenants"].find_one({"_id": tenant_id})
    if tenant is None:
        raise ValueError("Tenant not found for this user")

    access_token = create_access_token(subject=str(user["_id"]))

    return LoginResponse(
        access_token=access_token,
        user_id=str(user["_id"]),
        tenant_id=str(tenant["_id"]),
        tenant_slug=tenant["slug"],
        role=user.get("role", "user"),
        full_name=user.get("full_name", ""),
        created_at=datetime.now(timezone.utc),
    )
