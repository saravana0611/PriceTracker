from app.tasks.celery_app import celery_app
from app.database import SessionLocal
from app.models.product import Product
from app.models.price_history import PriceHistory
from app.scrapers.factory import ScraperFactory
from app.services.alert_service import create_alert
from app.utils.helpers import should_send_alert
from datetime import datetime
from decimal import Decimal

@celery_app.task
def check_product_price(product_id: int):
    """Check price for a single product"""
    db = SessionLocal()
    try:
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product or not product.is_active:
            return {"status": "skipped", "reason": "product_not_active"}
        
        # Get scraper for retailer
        scraper = ScraperFactory.get_scraper(product.retailer)
        if not scraper:
            return {"status": "error", "reason": "scraper_not_found"}
        
        # Scrape current price
        scraped_data = scraper.scrape(product.product_url)
        if not scraped_data or not scraped_data.get("price"):
            return {"status": "error", "reason": "scrape_failed"}
        
        new_price = Decimal(str(scraped_data["price"]))
        old_price = product.current_price
        
        # Update product
        product.current_price = new_price
        product.last_checked_at = datetime.utcnow()
        
        # Update title and image if changed
        if scraped_data.get("title"):
            product.product_title = scraped_data["title"]
        if scraped_data.get("image_url"):
            product.product_image_url = scraped_data["image_url"]
        
        # Save price to history
        price_history = PriceHistory(
            product_id=product.id,
            price=new_price,
            in_stock=scraped_data.get("in_stock", True)
        )
        db.add(price_history)
        
        # Check if alert should be sent
        if old_price and old_price != new_price:
            threshold_percent = float(product.alert_threshold_percent) if product.alert_threshold_percent else None
            threshold_amount = float(product.alert_threshold_amount) if product.alert_threshold_amount else None
            
            if should_send_alert(old_price, new_price, threshold_percent, threshold_amount):
                create_alert(
                    db,
                    product.user_id,
                    product.id,
                    old_price,
                    new_price,
                    "price_drop" if new_price < old_price else "price_change"
                )
        
        db.commit()
        return {"status": "success", "old_price": str(old_price), "new_price": str(new_price)}
        
    except Exception as e:
        db.rollback()
        return {"status": "error", "reason": str(e)}
    finally:
        db.close()

@celery_app.task
def check_all_products():
    """Check prices for all active products"""
    db = SessionLocal()
    try:
        products = db.query(Product).filter(Product.is_active == True).all()
        results = []
        for product in products:
            result = check_product_price.delay(product.id)
            results.append({"product_id": product.id, "task_id": result.id})
        return {"status": "queued", "count": len(products), "tasks": results}
    finally:
        db.close()


