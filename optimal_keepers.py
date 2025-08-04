import pandas as pd

# Read the CSV file
df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')

# Clean up the data
df = df.dropna(subset=['Player'])
df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
df['Round'] = pd.to_numeric(df['Round'], errors='coerce')

# Filter eligible players (less than 3 years kept)
eligible_players = df[df['Years Kept Already'] < 3].copy()
eligible_players['Value Score'] = eligible_players['FantasyPros Ranking'] - (eligible_players['Round'] * 12)

print("=== OPTIMAL KEEPER SELECTIONS ===\n")
print("📋 RULES: Max 3 players per team, Max 3 years kept per player")
print("=" * 80)

# Show ineligible players first
ineligible = df[df['Years Kept Already'] >= 3]
if len(ineligible) > 0:
    print(f"\n🚫 INELIGIBLE PLAYERS (3+ years kept): {len(ineligible)}")
    print("=" * 80)
    for _, player in ineligible.iterrows():
        print(f"❌ {player['Player']} ({player['Position']}) - {player['Years Kept Already']} years kept, Rank #{player['FantasyPros Ranking']} ({player['Team']})")

# Optimal keeper selections for each team
print(f"\n🏈 OPTIMAL 3-KEEPER SELECTIONS BY TEAM:")
print("=" * 80)

for team in sorted(eligible_players['Team'].unique()):
    team_players = eligible_players[eligible_players['Team'] == team].sort_values('Value Score')
    
    print(f"\n{team.upper()} - OPTIMAL KEEPERS:")
    print("-" * 50)
    
    # Show all keepers by value score
    total_value = 0
    
    for i, (_, player) in enumerate(team_players.iterrows(), 1):
        value_desc = "🔥 ELITE" if player['Value Score'] < -80 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -40 else "⚠️ FAIR"
        total_value += player['Value Score']
        print(f"{i:2d}. {value_desc} {player['Player']} ({player['Position']})")
        print(f"    Round {player['Round']} → Rank #{player['FantasyPros Ranking']} (Value: {player['Value Score']:.1f})")
        print(f"    Years kept: {player['Years Kept Already']}")
        if pd.notna(player['Notes']) and player['Notes']:
            print(f"    Notes: {player['Notes']}")
        print()
    
    print(f"📊 TEAM SUMMARY: Total Value Score: {total_value:.1f}")
    print(f"   Average Ranking: {team_players['FantasyPros Ranking'].mean():.1f}")
    print(f"   Average Round: {team_players['Round'].mean():.1f}")
    print(f"   Total Players: {len(team_players)}")

# League-wide analysis
print(f"\n🏆 LEAGUE-WIDE KEEPER LANDSCAPE:")
print("=" * 80)

# Best overall keepers
print("🔥 TOP 10 OVERALL KEEPER VALUES:")
print("-" * 50)
top_overall = eligible_players.nsmallest(10, 'Value Score', keep='first')
for i, (_, player) in enumerate(top_overall.iterrows(), 1):
    print(f"{i:2d}. {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']})")

# Position breakdown
print(f"\n🎯 POSITION BREAKDOWN:")
print("-" * 50)
for position in ['QB', 'RB', 'WR', 'TE']:
    pos_players = eligible_players[eligible_players['Position'] == position]
    top_3_pos = pos_players.nsmallest(3, 'FantasyPros Ranking', keep='first')
    print(f"\n{position} - Top 3 by ranking:")
    for _, player in top_3_pos.iterrows():
        print(f"  • {player['Player']} - Rank #{player['FantasyPros Ranking']} (Round {player['Round']}, {player['Team']})")

# Team strength rankings
print(f"\n📊 TEAM STRENGTH RANKINGS (Based on All Eligible Keepers):")
print("-" * 50)
team_rankings = []

for team in sorted(eligible_players['Team'].unique()):
    team_players = eligible_players[eligible_players['Team'] == team].sort_values('Value Score')
    
    avg_ranking = team_players['FantasyPros Ranking'].mean()
    total_value = team_players['Value Score'].sum()
    best_player = team_players.iloc[0]['Player']
    best_rank = team_players.iloc[0]['FantasyPros Ranking']
    
    team_rankings.append({
        'Team': team,
        'Avg Ranking': avg_ranking,
        'Total Value': total_value,
        'Best Player': best_player,
        'Best Rank': best_rank,
        'Player Count': len(team_players)
    })

# Sort by average ranking
team_rankings.sort(key=lambda x: x['Avg Ranking'])

for i, team_data in enumerate(team_rankings, 1):
    strength = "🔥 ELITE" if team_data['Avg Ranking'] < 100 else "⭐ STRONG" if team_data['Avg Ranking'] < 120 else "✅ AVERAGE" if team_data['Avg Ranking'] < 140 else "⚠️ WEAK"
    print(f"{i:2d}. {strength} {team_data['Team']}: {team_data['Avg Ranking']:.1f} avg ranking, {team_data['Total Value']:.1f} total value")
    print(f"    Best: {team_data['Best Player']} (Rank #{team_data['Best Rank']}) - {team_data['Player Count']} total players")

print(f"\n=== ANALYSIS COMPLETE ===")
print(f"Total eligible players: {len(eligible_players)}")
print(f"Players excluded by 3-year rule: {len(df) - len(eligible_players)}") 