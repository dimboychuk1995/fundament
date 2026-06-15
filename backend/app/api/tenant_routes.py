from fastapi import APIRouter, HTTPException, status

from app.schemas.tenant import RegisterTenantRequest, RegisterTenantResponse
from app.services.tenant_service import register_tenant

router = APIRouter(prefix="/api/v1/tenants", tags=["tenants"])


@router.post("/register", response_model=RegisterTenantResponse, status_code=status.HTTP_201_CREATED)
async def register_tenant_endpoint(payload: RegisterTenantRequest) -> RegisterTenantResponse:
    try:
        return await register_tenant(payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
