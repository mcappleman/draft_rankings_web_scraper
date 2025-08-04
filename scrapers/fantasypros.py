from .base import BaseScraper
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

class FantasyProsScraper(BaseScraper):
    def scrape(self) -> pd.DataFrame:
        url = "https://www.fantasypros.com/nfl/rankings/half-point-ppr-cheatsheets.php"
        # Set up Selenium WebDriver
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get(url)
        time.sleep(3)  # Wait for page to load

        players = []
        positions = []
        ranks = []

        try:
            rows = driver.find_elements(By.CSS_SELECTOR, 'tr.player-row')
            for row in rows:
                cells = row.find_elements(By.TAG_NAME, 'td')
                if len(cells) >= 4:
                    rank = cells[0].text.strip()
                    # Player name
                    player = cells[2].find_element(By.CSS_SELECTOR, 'div.player-cell a.player-cell-name').text.strip()
                    # Position (e.g., 'WR1' -> 'WR')
                    pos_raw = cells[3].text.strip()
                    pos = ''.join([c for c in pos_raw if c.isalpha()])
                    players.append(player)
                    positions.append(pos)
                    try:
                        ranks.append(int(rank))
                    except Exception:
                        ranks.append(None)
            driver.quit()
        except Exception:
            driver.quit()

        df = pd.DataFrame({
            'Player': players,
            'Position': positions,
            'FantasyPros Ranking': ranks
        })
        return df 