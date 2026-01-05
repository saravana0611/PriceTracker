from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from decimal import Decimal
from typing import Optional
from app.models.product import Product
from app.models.price_history import PriceHistory
from app.schemas.product import ProductCreate, ProductUpdate
from app.utils.validators import validate_product_url
from app.utils.helpers import calculate_price_change_percent
from app.scrapers.factory import ScraperFactory

def get_user_products(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None
) -> tuple[list[Product], int]:
    """Get all products for a user"""
    query = db.query(Product).filter(Product.user_id == user_id)
    
    if is_active is not None:
        query = query.filter(Product.is_active == is_active)
    
    total = query.count()
    products = query.order_by(desc(Product.created_at)).offset(skip).limit(limit).all()
    
    # Calculate price changes for each product
    for product in products:
        if product.current_price:
            # Get price 24 hours ago
            day_ago = datetime.utcnow() - timedelta(days=1)
            old_price_record = db.query(PriceHistory).filter(
                PriceHistory.product_id == product.id,
                PriceHistory.recorded_at <= day_ago
            ).order_by(desc(PriceHistory.recorded_at)).first()
            
            if old_price_record:
                product.price_change_24h = Decimal(str(product.current_price)) - Decimal(str(old_price_record.price))
                product.price_change_percent = calculate_price_change_percent(
                    Decimal(str(old_price_record.price)),
                    Decimal(str(product.current_price))
                )
    
    return products, total

def get_product_by_id(db: Session, product_id: int, user_id: int) -> Optional[Product]:
    """Get a specific product by ID"""
    return db.query(Product).filter(
        Product.id == product_id,
        Product.user_id == user_id
    ).first()

def create_product(db: Session, user_id: int, product_data: ProductCreate) -> Product:
    """Create a new product to track"""
    # Validate URL
    is_valid, retailer = validate_product_url(product_data.product_url)
    if not is_valid:
        raise ValueError(f"Invalid product URL or unsupported retailer")
    
    # Scrape initial product data
    scraper = ScraperFactory.get_scraper(retailer)
    scraped_data = scraper.scrape(product_data.product_url)
    
    if not scraped_data:
        raise ValueError("Failed to scrape product data")
    
    # Create product
    product = Product(
        user_id=user_id,
        retailer=retailer,
        product_url=product_data.product_url,
        product_title=scraped_data.get("title"),
        product_image_url=scraped_data.get("image_url"),
        current_price=Decimal(str(scraped_data.get("price", 0))) if scraped_data.get("price") else None,
        alert_threshold_percent=product_data.alert_threshold_percent,
        alert_threshold_amount=product_data.alert_threshold_amount,
        last_checked_at=datetime.utcnow()
    )
    
    db.add(product)
    db.commit()
    db.refresh(product)
    
    # Save initial price to history
    if product.current_price:
        price_history = PriceHistory(
            product_id=product.id,
            price=product.current_price,
            in_stock=scraped_data.get("in_stock", True)
        )
        db.add(price_history)
        db.commit()
    
    return product

def update_product(
    db: Session,
    product_id: int,
    user_id: int,
    product_data: ProductUpdate
) -> Optional[Product]:
    """Update product settings"""
    product = get_product_by_id(db, product_id, user_id)
    if not product:
        return None
    
    if product_data.alert_threshold_percent is not None:
        product.alert_threshold_percent = Decimal(str(product_data.alert_threshold_percent))
    if product_data.alert_threshold_amount is not None:
        product.alert_threshold_amount = Decimal(str(product_data.alert_threshold_amount))
    if product_data.is_active is not None:
        product.is_active = product_data.is_active
    
    product.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: int, user_id: int) -> bool:
    """Delete a product"""
    product = get_product_by_id(db, product_id, user_id)
    if not product:
        return False
    
    db.delete(product)
    db.commit()
    return True

def get_price_history(db: Session, product_id: int, user_id: int, days: int = 30) -> list[PriceHistory]:
    """Get price history for a product"""
    product = get_product_by_id(db, product_id, user_id)
    if not product:
        return []
    
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    return db.query(PriceHistory).filter(
        PriceHistory.product_id == product_id,
        PriceHistory.recorded_at >= cutoff_date
    ).order_by(PriceHistory.recorded_at).all()

def get_user_product_count(db: Session, user_id: int) -> int:
    """Get count of active products for user"""
    return db.query(Product).filter(
        Product.user_id == user_id,
        Product.is_active == True
    ).count()


