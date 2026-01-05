from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.schemas.alert import AlertListResponse, AlertResponse
from app.services.alert_service import get_user_alerts

router = APIRouter()

@router.get("", response_model=AlertListResponse)
def list_alerts(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all price alerts for current user"""
    alerts, total = get_user_alerts(db, current_user.id, skip, limit)
    return {
        "alerts": alerts,
        "total": total
    }


