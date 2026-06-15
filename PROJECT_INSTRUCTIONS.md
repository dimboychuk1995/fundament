# Project Instructions (Keep Open)

This file is the single source of truth for project foundation decisions.
Keep this file open while working.

## Current Foundation Scope
- Backend stack: Python + FastAPI + MongoDB
- Multi-tenancy model:
  - Shared database stores tenants and users
  - Each tenant gets its own dedicated MongoDB database
- API-first approach for future mobile app integration

## Rules For This Phase
1. Build stable backend foundation first.
2. Every tenant registration must:
   - Create tenant record in shared DB
   - Create tenant admin user in shared DB
   - Create dedicated tenant DB
3. Keep naming deterministic and safe (slug + db naming rules).
4. Prefer additive changes (do not break existing endpoints).

## Registration Fields (Tenant Onboarding)
- company
- full_name
- phone
- email
- password
- address

## Implementation Notes
- Shared DB collections:
  - tenants
  - users
- Dedicated tenant DB name pattern:
  - tenant_<slug>_<short_id>
- Global uniqueness constraints in shared DB:
  - tenants.slug unique
  - users.email unique

## Next Iterations (Planned)
- Authentication flow (password, JWT) [in progress]
- Tenant-scoped RBAC
- Mobile auth/session endpoints
- Tenant data repositories and migrations

## Operational Checklist
- Copy .env.example -> .env
- Set MONGO_URI and SHARED_DB_NAME
- Run backend and test POST /api/v1/tenants/register

## Change Log
- 2026-06-12: Initial multi-tenant registration foundation created.
