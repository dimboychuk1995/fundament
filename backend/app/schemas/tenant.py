from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class RegisterTenantRequest(BaseModel):
    company: str = Field(min_length=2, max_length=150)
    full_name: str = Field(min_length=2, max_length=120)
    phone: str = Field(min_length=5, max_length=30)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    address: str = Field(min_length=4, max_length=250)


class RegisterTenantResponse(BaseModel):
    tenant_id: str
    tenant_slug: str
    tenant_db_name: str
    owner_user_id: str
    created_at: datetime
