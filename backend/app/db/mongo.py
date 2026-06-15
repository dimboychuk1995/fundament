from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.core.config import settings


_client: AsyncIOMotorClient | None = None


def get_client() -> AsyncIOMotorClient:
    global _client
    if _client is None:
        _client = AsyncIOMotorClient(settings.mongo_uri)
    return _client


def get_shared_db() -> AsyncIOMotorDatabase:
    return get_client()[settings.shared_db_name]


def get_tenant_db(db_name: str) -> AsyncIOMotorDatabase:
    return get_client()[db_name]


async def ping_mongo() -> None:
    await get_client().admin.command("ping")


async def ensure_indexes() -> None:
    shared_db = get_shared_db()

    await shared_db["tenants"].create_index("slug", unique=True)
    await shared_db["users"].create_index("email", unique=True)
    await shared_db["users"].create_index([("tenant_id", 1), ("email", 1)], unique=True)
