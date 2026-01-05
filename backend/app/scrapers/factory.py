from typing import Optional
from app.scrapers.base_scraper import BaseScraper
from app.scrapers.amazon_scraper import AmazonScraper
from app.scrapers.ebay_scraper import EbayScraper
from app.scrapers.walmart_scraper import WalmartScraper

class ScraperFactory:
    _scrapers = {
        'amazon': AmazonScraper,
        'ebay': EbayScraper,
        'walmart': WalmartScraper,
    }
    
    @classmethod
    def get_scraper(cls, retailer: str) -> Optional[BaseScraper]:
        scraper_class = cls._scrapers.get(retailer.lower())
        if scraper_class:
            return scraper_class()
        return None


