import pandas as pd
import requests
from .base import BaseScraper

class YahooScraper(BaseScraper):
    def scrape(self) -> pd.DataFrame:
        url = "https://partners.fantasypros.com/api/v1/consensus-rankings.php?sport=NFL&year=2025&week=0&id=1663&position=ALL&type=ST&scoring=HALF&filters=9%3A317%3A747&export=csv"
        response = requests.get(url)
        response.raise_for_status()
        from io import StringIO
        df = pd.read_csv(StringIO(response.text), skiprows=3)
        # Standardize columns to match expected output
        df_out = pd.DataFrame({
            'Player': df['Player Name'],
            'Position': df['Position'],
            'Yahoo Ranking': df['Rank']
        })
        return df_out 