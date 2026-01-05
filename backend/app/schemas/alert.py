from pydantic import BaseModel
from datetime import datetime
from decimal import Decimal
from typing import Optional

class AlertResponse(BaseModel):
    id: int
    product_id: int
    product_title: Optional[str]
    old_price: Decimal
    new_price: Decimal
    price_change_percent: Optional[Decimal]
    alert_type: str
    is_sent: bool
    sent_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True

class AlertListResponse(BaseModel):
    alerts: list[AlertResponse]
    total: int


