from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional, List
from decimal import Decimal

class ProductBase(BaseModel):
    product_url: str
    alert_threshold_percent: Optional[float] = None
    alert_threshold_amount: Optional[float] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    alert_threshold_percent: Optional[float] = None
    alert_threshold_amount: Optional[float] = None
    is_active: Optional[bool] = None

class PriceHistoryItem(BaseModel):
    price: Decimal
    recorded_at: datetime
    
    class Config:
        from_attributes = True

class ProductResponse(BaseModel):
    id: int
    retailer: str
    product_url: str
    product_title: Optional[str]
    product_image_url: Optional[str]
    current_price: Optional[Decimal]
    currency: str
    alert_threshold_percent: Optional[Decimal]
    alert_threshold_amount: Optional[Decimal]
    is_active: bool
    last_checked_at: Optional[datetime]
    created_at: datetime
    price_change_24h: Optional[Decimal] = None
    price_change_percent: Optional[float] = None
    
    class Config:
        from_attributes = True

class ProductDetail(ProductResponse):
    price_history: List[PriceHistoryItem] = []

class ProductListResponse(BaseModel):
    products: List[ProductResponse]
    total: int
    page: int
    per_page: int


