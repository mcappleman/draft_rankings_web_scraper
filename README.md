# Fantasy Football Draft Rankings Web Scraper

This project scrapes fantasy football draft rankings from multiple sources and merges them with your keeper list to generate a comprehensive draft cheat sheet in CSV format.

## Features
- Scrapes rankings from FantasyPros, Yahoo, NBC Sports, and Sleeper (scraper logic to be implemented)
- Merges rankings with your custom keeper list
- Outputs a CSV ready for Google Sheets

## Prerequisites
- Python 3.8+
- Google Chrome (for Selenium)

## Setup

1. **Clone the repository** (if you haven't already):
   ```sh
   git clone <your-repo-url>
   cd draft_rankings_web_scraper
   ```

2. **Create and activate a virtual environment:**
   ```sh
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

4. **Add your keeper list:**
   - Place your keeper CSV (e.g., `Eligible Keeper List 2025 - Keepers.csv`) in the project root.
   - Ensure the columns match: `ID, Keeper Rank, Team, Player, Position, Round, Years Kept Already, Notes, ...`

## Usage

1. **Run the scraper:**
   ```sh
   python main.py
   ```

2. **Output:**
   - The merged draft cheat sheet will be saved to `data/draft_cheat_sheet.csv`.

## Customization
- Implement the scraping logic in each file under `scrapers/` to fetch rankings from each site.
- The merging logic in `main.py` will automatically add the rankings to your keeper list based on Player and Position.

## Notes
- Selenium will require ChromeDriver, which is managed automatically by `webdriver-manager`.
- If you encounter issues with ChromeDriver, ensure your Chrome browser is up to date.

## License
MIT 