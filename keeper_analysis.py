import pandas as pd
import numpy as np

# Read the CSV file
df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')

# Clean up the data
df = df.dropna(subset=['Player'])  # Remove empty rows
df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
df['Round'] = pd.to_numeric(df['Round'], errors='coerce')

print("=== FANTASY FOOTBALL KEEPER ANALYSIS ===\n")

# 1. Basic Statistics
print("1. BASIC STATISTICS")
print(f"Total players in keeper pool: {len(df)}")
print(f"Number of teams: {df['Team'].nunique()}")
print(f"Teams: {', '.join(sorted(df['Team'].unique()))}")
print()

# 2. Position Distribution
print("2. POSITION DISTRIBUTION")
position_counts = df['Position'].value_counts()
print(position_counts)
print()

# 3. Team Analysis
print("3. TEAM ANALYSIS")
team_stats = df.groupby('Team').agg({
    'Player': 'count',
    'FantasyPros Ranking': ['mean', 'min', 'max'],
    'Round': 'mean'
}).round(2)
team_stats.columns = ['Player Count', 'Avg Ranking', 'Best Ranking', 'Worst Ranking', 'Avg Round']
print(team_stats.sort_values('Avg Ranking'))
print()

# 4. Best Keeper Values (Low Round + High Ranking)
print("4. BEST KEEPER VALUES")
df['Value Score'] = df['FantasyPros Ranking'] - (df['Round'] * 12)  # Lower is better (12-team draft)
best_values = df.nsmallest(10, 'Value Score', keep='first')[['Team', 'Player', 'Position', 'Round', 'FantasyPros Ranking', 'Value Score']]
print("Top 10 Keeper Values (Low Round + High Ranking):")
print(best_values)
print()

# 5. Position Analysis by Round
print("5. POSITION ANALYSIS BY ROUND")
round_position = df.groupby(['Round', 'Position']).size().unstack(fill_value=0)
print(round_position)
print()

# 6. Years Kept Analysis
print("6. YEARS KEPT ANALYSIS")
years_kept_stats = df['Years Kept Already'].value_counts().sort_index()
print("Distribution of years kept:")
for years, count in years_kept_stats.items():
    print(f"{years} years: {count} players")
print()

# 7. FantasyPros Tier Analysis
print("7. FANTASYPROS TIER ANALYSIS")
tier_counts = df['FantasyPros Tier'].value_counts().sort_index()
print("Players by FantasyPros Tier:")
for tier, count in tier_counts.items():
    print(f"Tier {tier}: {count} players")
print()

# 8. ECR vs ADP Analysis
print("8. ECR vs ADP ANALYSIS")
ecr_adp = df['FantasyPros ECR vs ADP'].value_counts().head(10)
print("Most common ECR vs ADP differences:")
print(ecr_adp)
print()

# 9. Top Players by Position
print("9. TOP PLAYERS BY POSITION")
for position in ['QB', 'RB', 'WR', 'TE']:
    pos_players = df[df['Position'] == position].nsmallest(5, 'FantasyPros Ranking', keep='first')
    print(f"\nTop 5 {position}s:")
    for _, player in pos_players.iterrows():
        print(f"  {player['Player']} (Rank: {player['FantasyPros Ranking']}, Round: {player['Round']}, Team: {player['Team']})")

# 10. Waiver/Free Agent Analysis
print("\n10. WAIVER/FREE AGENT ANALYSIS")
waiver_players = df[df['Notes'].str.contains('Waiver|Free Agent', na=False)]
print(f"Waiver/Free Agent players: {len(waiver_players)}")
if len(waiver_players) > 0:
    print("Top waiver/free agent values:")
    waiver_values = waiver_players.nsmallest(5, 'FantasyPros Ranking', keep='first')[['Player', 'Position', 'FantasyPros Ranking', 'Notes']]
    print(waiver_values)

print("\n=== ANALYSIS COMPLETE ===") 