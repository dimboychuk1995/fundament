from datetime import datetime, timezone
from uuid import uuid4

from pymongo.errors import DuplicateKeyError
from slugify import slugify

from app.core.security import get_password_hash
from app.db.mongo import get_shared_db, get_tenant_db
from app.schemas.tenant import RegisterTenantRequest, RegisterTenantResponse


def _build_tenant_slug(company: str) -> str:
    base = slugify(company)[:40] or "tenant"
    suffix = uuid4().hex[:6]
    return f"{base}-{suffix}"


def _build_tenant_db_name(slug: str) -> str:
    normalized = slug.replace("-", "_")
    return f"tenant_{normalized}"


async def register_tenant(payload: RegisterTenantRequest) -> RegisterTenantResponse:
    shared_db = get_shared_db()
    now = datetime.now(timezone.utc)

    tenant_slug = _build_tenant_slug(payload.company)
    tenant_db_name = _build_tenant_db_name(tenant_slug)

    tenant_doc = {
        "company": payload.company,
        "slug": tenant_slug,
        "db_name": tenant_db_name,
        "contact": {
            "full_name": payload.full_name,
            "phone": payload.phone,
            "email": payload.email.lower(),
            "address": payload.address,
        },
        "created_at": now,
        "updated_at": now,
    }

    try:
        tenant_insert = await shared_db["tenants"].insert_one(tenant_doc)
    except DuplicateKeyError as exc:
        raise ValueError("Tenant already exists, please retry registration") from exc

    tenant_id = tenant_insert.inserted_id

    user_doc = {
        "tenant_id": tenant_id,
        "email": payload.email.lower(),
        "password_hash": get_password_hash(payload.password),
        "full_name": payload.full_name,
        "phone": payload.phone,
        "role": "tenant_owner",
        "is_active": True,
        "created_at": now,
        "updated_at": now,
    }

    try:
        user_insert = await shared_db["users"].insert_one(user_doc)
    except DuplicateKeyError as exc:
        await shared_db["tenants"].delete_one({"_id": tenant_id})
        raise ValueError("User with this email already exists") from exc

    tenant_db = get_tenant_db(tenant_db_name)

    await tenant_db["meta"].insert_one(
        {
            "tenant_id": tenant_id,
            "tenant_slug": tenant_slug,
            "company": payload.company,
            "created_at": now,
        }
    )
    await tenant_db["meta"].create_index("tenant_slug", unique=True)

    return RegisterTenantResponse(
        tenant_id=str(tenant_id),
        tenant_slug=tenant_slug,
        tenant_db_name=tenant_db_name,
        owner_user_id=str(user_insert.inserted_id),
        created_at=now,
    )
