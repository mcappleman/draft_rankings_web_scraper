from abc import ABC, abstractmethod
import pandas as pd

class BaseScraper(ABC):
    @abstractmethod
    def scrape(self) -> pd.DataFrame:
        """
        Scrape the website and return a DataFrame with standardized columns:
        ['Rank', 'Player', 'Position', 'Team', 'Source']
        """
        pass 