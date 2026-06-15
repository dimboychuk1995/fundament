from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.auth_routes import router as auth_router
from app.api.tenant_routes import router as tenant_router
from app.core.config import settings
from app.db.mongo import ensure_indexes, ping_mongo


@asynccontextmanager
async def lifespan(_: FastAPI):
    await ping_mongo()
    await ensure_indexes()
    yield


app = FastAPI(title="Multi-Tenant API", version="0.1.0", lifespan=lifespan)

static_dir = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(static_dir / "index.html")


app.include_router(tenant_router)
app.include_router(auth_router)
