from sqlalchemy.orm import Session
from datetime import datetime
from decimal import Decimal
from app.models.alert import Alert
from app.models.product import Product
from app.utils.helpers import should_send_alert, calculate_price_change_percent
from app.tasks.email_sender import send_price_alert_email

def create_alert(
    db: Session,
    user_id: int,
    product_id: int,
    old_price: Decimal,
    new_price: Decimal,
    alert_type: str = "price_drop"
) -> Alert:
    """Create a new alert"""
    price_change_percent = calculate_price_change_percent(old_price, new_price)
    
    alert = Alert(
        user_id=user_id,
        product_id=product_id,
        old_price=old_price,
        new_price=new_price,
        price_change_percent=Decimal(str(price_change_percent)),
        alert_type=alert_type
    )
    
    db.add(alert)
    db.commit()
    db.refresh(alert)
    
    # Send email asynchronously
    send_price_alert_email.delay(alert.id)
    
    return alert

def get_user_alerts(
    db: Session,
    user_id: int,
    skip: int = 0,
    limit: int = 100
) -> tuple[list[Alert], int]:
    """Get all alerts for a user"""
    query = db.query(Alert).filter(Alert.user_id == user_id)
    total = query.count()
    alerts = query.order_by(Alert.created_at.desc()).offset(skip).limit(limit).all()
    
    # Add product title to each alert
    for alert in alerts:
        product = db.query(Product).filter(Product.id == alert.product_id).first()
        if product:
            alert.product_title = product.product_title
    
    return alerts, total

def mark_alert_as_sent(db: Session, alert_id: int) -> bool:
    """Mark alert as sent"""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        return False
    
    alert.is_sent = True
    alert.sent_at = datetime.utcnow()
    db.commit()
    return True


