from app.tasks.celery_app import celery_app
from app.database import SessionLocal
from app.models.alert import Alert
from app.models.product import Product
from app.models.user import User
from app.services.email_service import send_email, send_price_alert_email_content
from app.services.alert_service import mark_alert_as_sent
from app.utils.helpers import format_price

@celery_app.task
def send_price_alert_email(alert_id: int):
    """Send price alert email"""
    db = SessionLocal()
    try:
        alert = db.query(Alert).filter(Alert.id == alert_id).first()
        if not alert:
            return {"status": "error", "reason": "alert_not_found"}
        
        if alert.is_sent:
            return {"status": "skipped", "reason": "already_sent"}
        
        # Get user and product
        user = db.query(User).filter(User.id == alert.user_id).first()
        product = db.query(Product).filter(Product.id == alert.product_id).first()
        
        if not user or not product:
            return {"status": "error", "reason": "user_or_product_not_found"}
        
        # Generate email content
        old_price_str = format_price(alert.old_price, product.currency)
        new_price_str = format_price(alert.new_price, product.currency)
        price_change_percent = float(alert.price_change_percent) if alert.price_change_percent else 0.0
        
        html_content = send_price_alert_email_content(
            product.product_title or "Product",
            product.product_url,
            old_price_str,
            new_price_str,
            price_change_percent
        )
        
        # Send email
        subject = f"💰 Price Drop Alert: {product.product_title or 'Your tracked product'}"
        success = send_email(user.email, subject, html_content)
        
        if success:
            mark_alert_as_sent(db, alert_id)
            return {"status": "success", "alert_id": alert_id}
        else:
            return {"status": "error", "reason": "email_send_failed"}
            
    except Exception as e:
        return {"status": "error", "reason": str(e)}
    finally:
        db.close()


