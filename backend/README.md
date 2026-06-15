# Multi-Tenant Backend Foundation

FastAPI + MongoDB foundation for tenant registration.

## What is implemented
- Shared DB for:
  - tenants
  - users
- Dedicated DB per tenant created during registration
- API endpoint for tenant onboarding
- Password hashing on registration
- Login endpoint with JWT access token
- Plain frontend page (no framework) to create first tenant

## Quick start
1. Create .env from .env.example
2. Install dependencies
3. Start API server

## Run
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Endpoint
- POST /api/v1/tenants/register
- POST /api/v1/auth/login

## Frontend (No Framework)
- Open in browser: http://localhost:8000/
- The page submits directly to backend endpoint.

## Create First Tenant (Check Flow)
1. Start MongoDB locally (default: mongodb://localhost:27017)
2. Run backend server
3. Open http://localhost:8000/
4. Fill the form and click Create Tenant
5. Verify response data on page (tenant_id, tenant_slug, tenant_db_name)
6. Use the same email/password in Login form to verify auth
