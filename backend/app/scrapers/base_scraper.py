from abc import ABC, abstractmethod
from typing import Optional, Dict
import httpx
from bs4 import BeautifulSoup
import re

class BaseScraper(ABC):
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def fetch_html(self, url: str) -> Optional[str]:
        """Fetch HTML content from URL"""
        try:
            with httpx.Client(timeout=10.0, headers=self.headers, follow_redirects=True) as client:
                response = client.get(url)
                response.raise_for_status()
                return response.text
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    @abstractmethod
    def scrape(self, url: str) -> Optional[Dict]:
        """Scrape product data from URL"""
        pass
    
    def extract_price(self, text: str) -> Optional[float]:
        """Extract price from text"""
        # Remove currency symbols and extract number
        price_match = re.search(r'[\d,]+\.?\d*', text.replace(',', ''))
        if price_match:
            try:
                return float(price_match.group().replace(',', ''))
            except ValueError:
                return None
        return None


