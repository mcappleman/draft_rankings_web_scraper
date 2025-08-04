import pandas as pd

# Read the CSV file
df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')

# Clean up the data
df = df.dropna(subset=['Player'])
df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
df['Round'] = pd.to_numeric(df['Round'], errors='coerce')

print("=== KEEPER RULES ANALYSIS ===\n")
print("📋 KEEPER RULES:")
print("1. Max 3 players per team")
print("2. Max 3 years kept per player")
print("=" * 80)

# Filter out players who have been kept for 3+ years
eligible_players = df[df['Years Kept Already'] < 3].copy()
ineligible_players = df[df['Years Kept Already'] >= 3].copy()

print(f"\n🚫 INELIGIBLE PLAYERS (3+ years kept): {len(ineligible_players)}")
print("=" * 80)
for _, player in ineligible_players.iterrows():
    print(f"❌ {player['Player']} ({player['Position']}) - {player['Years Kept Already']} years kept, Rank #{player['FantasyPros Ranking']} ({player['Team']})")

print(f"\n✅ ELIGIBLE PLAYERS: {len(eligible_players)}")
print("=" * 80)

# Calculate value score for eligible players
eligible_players['Value Score'] = eligible_players['FantasyPros Ranking'] - (eligible_players['Round'] * 12)

# Show each team's eligible keepers (top 3 by value)
print("\n🏈 TEAM-BY-TEAM ELIGIBLE KEEPERS:")
print("=" * 80)

for team in sorted(eligible_players['Team'].unique()):
    team_players = eligible_players[eligible_players['Team'] == team].sort_values('Value Score')
    print(f"\n{team.upper()} - {len(team_players)} eligible keepers:")
    
    # Show top 3 by value score
    top_3 = team_players.head(3)
    for i, (_, player) in enumerate(top_3.iterrows(), 1):
        value_desc = "🔥 ELITE" if player['Value Score'] < -80 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -40 else "⚠️ FAIR"
        print(f"  {i}. {value_desc} {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']}, {player['Years Kept Already']} years kept")
    
    # Show remaining eligible players
    remaining = team_players.iloc[3:] if len(team_players) > 3 else pd.DataFrame()
    if len(remaining) > 0:
        print(f"     ... and {len(remaining)} more eligible players")

# Show overall best keeper values (eligible only)
print(f"\n🏆 TOP 20 ELIGIBLE KEEPER VALUES:")
print("=" * 80)
top_values = eligible_players.nsmallest(20, 'Value Score', keep='first')
for i, (_, player) in enumerate(top_values.iterrows(), 1):
    value_desc = "🔥 ELITE" if player['Value Score'] < -80 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -40 else "⚠️ FAIR"
    print(f"{i:2d}. {value_desc} {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']}) - {player['Years Kept Already']} years kept")

# Position analysis for eligible players
print(f"\n🎯 ELIGIBLE PLAYERS BY POSITION:")
print("=" * 80)
for position in ['QB', 'RB', 'WR', 'TE']:
    pos_players = eligible_players[eligible_players['Position'] == position]
    top_10_count = len(pos_players[pos_players['FantasyPros Ranking'] <= 10])
    top_25_count = len(pos_players[pos_players['FantasyPros Ranking'] <= 25])
    print(f"{position}: {len(pos_players)} total, {top_10_count} top-10, {top_25_count} top-25")

# Team strength after applying rules
print(f"\n📊 TEAM STRENGTH (ELIGIBLE PLAYERS ONLY):")
print("=" * 80)
team_stats = eligible_players.groupby('Team').agg({
    'Player': 'count',
    'FantasyPros Ranking': ['mean', 'min', 'max'],
    'Value Score': 'max'
}).round(2)

team_stats.columns = ['Eligible Count', 'Avg Ranking', 'Best Ranking', 'Worst Ranking', 'Best Value Score']
team_stats = team_stats.sort_values('Avg Ranking')

for team, stats in team_stats.iterrows():
    strength = "🔥 ELITE" if stats['Avg Ranking'] < 100 else "⭐ STRONG" if stats['Avg Ranking'] < 120 else "✅ AVERAGE" if stats['Avg Ranking'] < 140 else "⚠️ WEAK"
    print(f"{strength} {team}: {stats['Eligible Count']} eligible, {stats['Avg Ranking']:.1f} avg ranking, best value: {stats['Best Value Score']:.1f}")

# Waiver/Free Agent eligible keepers
print(f"\n💎 ELIGIBLE WAIVER/FREE AGENT KEEPERS:")
print("=" * 80)
waiver_eligible = eligible_players[eligible_players['Notes'].str.contains('Waiver|Free Agent', na=False)]
top_waivers = waiver_eligible.nsmallest(10, 'FantasyPros Ranking', keep='first')

for _, player in top_waivers.iterrows():
    print(f"🎁 {player['Player']} ({player['Position']}) - Rank #{player['FantasyPros Ranking']} ({player['Team']}) - {player['Notes']} - {player['Years Kept Already']} years kept")

print(f"\n=== ANALYSIS COMPLETE ===")
print(f"Total players: {len(df)}")
print(f"Eligible keepers: {len(eligible_players)}")
print(f"Ineligible keepers: {len(ineligible_players)}") 