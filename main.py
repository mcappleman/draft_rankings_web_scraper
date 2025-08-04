import os
import pandas as pd
from scrapers.fantasypros import FantasyProsScraper
from scrapers.yahoo import YahooScraper
from scrapers.nbcsports import NBCSportsScraper
from scrapers.sleeper import SleeperScraper
from utils import normalize_player_key

def add_merge_key(df):
    df['merge_key'] = df.apply(lambda row: normalize_player_key(row['Player'], row['Position']), axis=1)
    return df

def main():
    # Read keeper list
    keepers = pd.read_csv("Eligible Keeper List 2025 - Keepers.csv")
    keepers = add_merge_key(keepers)

    # Get rankings from each site
    fp = FantasyProsScraper().scrape()
    yahoo = YahooScraper().scrape()
    print("Yahoo DataFrame head:")
    print(yahoo.head())
    print("Yahoo DataFrame shape:", yahoo.shape)
    nbc = NBCSportsScraper().scrape()
    sleeper = SleeperScraper().scrape()

    # Add merge_key to each ranking DataFrame
    for df in [fp, yahoo, nbc, sleeper]:
        if not df.empty:
            add_merge_key(df)

    # Merge rankings into keepers using merge_key
    merged = keepers
    for df in [fp, yahoo, nbc, sleeper]:
        if not df.empty:
            # Only keep merge_key and ranking columns
            ranking_cols = [col for col in df.columns if col not in ['Player', 'Position', 'merge_key']]
            merged = pd.merge(merged, df[['merge_key'] + ranking_cols], on="merge_key", how="left")

    os.makedirs('data', exist_ok=True)
    merged.to_csv('data/draft_cheat_sheet.csv', index=False)

if __name__ == "__main__":
    main() 