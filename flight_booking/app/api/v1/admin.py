from fastapi import APIRouter, Depends
from app.api.dependency import require_role
from app.models.users import User

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/dashboard")
async def admin_dashboard(current_user: User = Depends(require_role(["admin"]))):
    return {"msg": f"Welcome admin {current_user.email}!"}