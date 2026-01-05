from typing import Optional, Dict
import re
from bs4 import BeautifulSoup
from app.scrapers.base_scraper import BaseScraper

class EbayScraper(BaseScraper):
    def scrape(self, url: str) -> Optional[Dict]:
        html = self.fetch_html(url)
        if not html:
            return None
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Extract title
        title_elem = soup.find('h1', {'id': 'x-item-title-label'}) or \
                    soup.find('h1', class_='it-ttl')
        title = title_elem.get_text(strip=True) if title_elem else None
        
        # Extract price
        price = None
        price_selectors = [
            '#prcIsum',
            '.notranslate',
            '.u-flL.condText',
            '#mm-saleDscPrc'
        ]
        
        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                price_text = price_elem.get_text(strip=True)
                price = self.extract_price(price_text)
                if price:
                    break
        
        # Extract image
        image_elem = soup.find('img', {'id': 'icImg'}) or \
                    soup.find('img', class_='img')
        image_url = None
        if image_elem:
            image_url = image_elem.get('src') or image_elem.get('data-src')
        
        # Check availability (eBay usually shows if item is available)
        in_stock = True
        buy_button = soup.find('a', {'id': 'binBtn_btn'}) or \
                    soup.find('span', string=re.compile('Buy It Now', re.I))
        if not buy_button:
            # Check for "Sold" or "Ended" indicators
            sold_elem = soup.find(string=re.compile('sold|ended', re.I))
            if sold_elem:
                in_stock = False
        
        return {
            'title': title,
            'price': price,
            'image_url': image_url,
            'in_stock': in_stock
        }

