from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.middleware.auth import get_current_user
from app.models.user import User
from app.schemas.user import UserProfile
from app.services.product_service import get_user_product_count

router = APIRouter()

@router.get("/profile", response_model=UserProfile)
def get_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user profile with statistics"""
    products_count = get_user_product_count(db, current_user.id)
    products_limit = 100 if current_user.is_premium else 10
    
    return {
        **current_user.__dict__,
        "products_tracked": products_count,
        "products_limit": products_limit
    }


