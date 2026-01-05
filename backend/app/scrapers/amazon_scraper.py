from typing import Optional, Dict
from bs4 import BeautifulSoup
from app.scrapers.base_scraper import BaseScraper

class AmazonScraper(BaseScraper):
    def scrape(self, url: str) -> Optional[Dict]:
        html = self.fetch_html(url)
        if not html:
            return None
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Extract title
        title_elem = soup.find('span', {'id': 'productTitle'}) or \
                    soup.find('h1', class_='a-size-large')
        title = title_elem.get_text(strip=True) if title_elem else None
        
        # Extract price
        price = None
        price_selectors = [
            'span.a-price-whole',
            '#priceblock_ourprice',
            '#priceblock_dealprice',
            '.a-price .a-offscreen',
            'span[data-a-color="price"] .a-offscreen'
        ]
        
        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                price_text = price_elem.get_text(strip=True)
                price = self.extract_price(price_text)
                if price:
                    break
        
        # Extract image
        image_elem = soup.find('img', {'id': 'landingImage'}) or \
                    soup.find('img', {'id': 'imgBlkFront'}) or \
                    soup.find('div', {'id': 'main-image'})
        image_url = None
        if image_elem:
            image_url = image_elem.get('src') or image_elem.get('data-src')
        
        # Check availability
        availability_elem = soup.find('div', {'id': 'availability'})
        in_stock = True
        if availability_elem:
            availability_text = availability_elem.get_text(strip=True).lower()
            if 'out of stock' in availability_text or 'unavailable' in availability_text:
                in_stock = False
        
        return {
            'title': title,
            'price': price,
            'image_url': image_url,
            'in_stock': in_stock
        }


