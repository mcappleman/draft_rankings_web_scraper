from .base import BaseScraper
import pandas as pd

class NBCSportsScraper(BaseScraper):
    def scrape(self) -> pd.DataFrame:
        # TODO: Implement actual scraping logic
        return pd.DataFrame(columns=pd.Index(['Player', 'Position', 'NBCSports Ranking'])) 