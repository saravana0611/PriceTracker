from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    retailer = Column(String(50), nullable=False)  # amazon, ebay, walmart
    product_url = Column(String, nullable=False)
    product_title = Column(String(500))
    product_image_url = Column(String)
    current_price = Column(Numeric(10, 2))
    currency = Column(String(3), default="USD")
    alert_threshold_percent = Column(Numeric(5, 2))  # e.g., 10.00 for 10%
    alert_threshold_amount = Column(Numeric(10, 2))  # e.g., 50.00
    is_active = Column(Boolean, default=True)
    last_checked_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="products")
    price_history = relationship("PriceHistory", back_populates="product", cascade="all, delete-orphan")
    alerts = relationship("Alert", back_populates="product", cascade="all, delete-orphan")


