import re
from urllib.parse import urlparse
from typing import Optional

def validate_product_url(url: str) -> tuple[bool, str]:
    """Validate product URL and determine retailer"""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        
        if 'amazon.com' in domain or 'amazon.co.uk' in domain or 'amazon.in' in domain:
            if '/dp/' in parsed.path or '/gp/product/' in parsed.path:
                return True, 'amazon'
        elif 'ebay.com' in domain or 'ebay.co.uk' in domain:
            if '/itm/' in parsed.path or '/p/' in parsed.path:
                return True, 'ebay'
        elif 'walmart.com' in domain:
            if '/ip/' in parsed.path:
                return True, 'walmart'
        elif 'target.com' in domain:
            if '/p/' in parsed.path:
                return True, 'target'
        elif 'bestbuy.com' in domain:
            if '/site/' in parsed.path or '/p/' in parsed.path:
                return True, 'bestbuy'
        
        return False, 'unsupported'
    except Exception:
        return False, 'invalid'

def extract_product_id_from_url(url: str, retailer: str) -> Optional[str]:
    """Extract product ID from URL"""
    try:
        parsed = urlparse(url)
        path = parsed.path
        
        if retailer == 'amazon':
            match = re.search(r'/dp/([A-Z0-9]+)', path) or re.search(r'/gp/product/([A-Z0-9]+)', path)
            return match.group(1) if match else None
        elif retailer == 'ebay':
            match = re.search(r'/itm/(\d+)', path) or re.search(r'/p/(\d+)', path)
            return match.group(1) if match else None
        elif retailer == 'walmart':
            match = re.search(r'/ip/([^/]+)', path)
            return match.group(1) if match else None
        
        return None
    except Exception:
        return None

