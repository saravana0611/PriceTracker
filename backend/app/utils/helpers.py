from decimal import Decimal
from typing import Optional

def calculate_price_change_percent(old_price: Decimal, new_price: Decimal) -> float:
    """Calculate percentage change in price"""
    if not old_price or not new_price or old_price == 0:
        return 0.0
    return float(((new_price - old_price) / old_price) * 100)

def format_price(price: Optional[Decimal], currency: str = "USD") -> str:
    """Format price with currency symbol"""
    if price is None:
        return "N/A"
    
    currency_symbols = {
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "INR": "₹"
    }
    symbol = currency_symbols.get(currency, currency)
    return f"{symbol}{float(price):.2f}"

def should_send_alert(
    current_price: Decimal,
    new_price: Decimal,
    threshold_percent: Optional[float] = None,
    threshold_amount: Optional[float] = None
) -> bool:
    """Determine if alert should be sent based on thresholds"""
    if new_price >= current_price:
        return False  # Price increased or stayed same
    
    price_drop = float(current_price - new_price)
    price_drop_percent = calculate_price_change_percent(current_price, new_price)
    
    # Check percentage threshold
    if threshold_percent and abs(price_drop_percent) >= threshold_percent:
        return True
    
    # Check amount threshold
    if threshold_amount and price_drop >= threshold_amount:
        return True
    
    # Default: alert on any price drop if no thresholds set
    if not threshold_percent and not threshold_amount:
        return True
    
    return False


