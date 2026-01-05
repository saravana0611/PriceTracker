from typing import Optional, Dict
import re
from bs4 import BeautifulSoup
from app.scrapers.base_scraper import BaseScraper

class WalmartScraper(BaseScraper):
    def scrape(self, url: str) -> Optional[Dict]:
        html = self.fetch_html(url)
        if not html:
            return None
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Extract title
        title_elem = soup.find('h1', {'itemprop': 'name'}) or \
                    soup.find('h1', class_='prod-product-title')
        title = title_elem.get_text(strip=True) if title_elem else None
        
        # Extract price
        price = None
        price_selectors = [
            '[itemprop="price"]',
            '.price-current',
            '.prod-PriceHero .price',
            'span[data-automation-id="product-price"]'
        ]
        
        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                price_text = price_elem.get_text(strip=True)
                price = self.extract_price(price_text)
                if price:
                    break
        
        # Extract image
        image_elem = soup.find('img', {'itemprop': 'image'}) or \
                    soup.find('img', class_='prod-hero-image')
        image_url = None
        if image_elem:
            image_url = image_elem.get('src') or image_elem.get('data-src')
        
        # Check availability
        in_stock = True
        availability_elem = soup.find(string=re.compile('out of stock|unavailable', re.I))
        if availability_elem:
            in_stock = False
        
        return {
            'title': title,
            'price': price,
            'image_url': image_url,
            'in_stock': in_stock
        }

