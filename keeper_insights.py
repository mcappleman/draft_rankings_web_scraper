import pandas as pd

# Read the CSV file
df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')

# Clean up the data
df = df.dropna(subset=['Player'])
df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
df['Round'] = pd.to_numeric(df['Round'], errors='coerce')

print("=== KEY KEEPER INSIGHTS ===\n")

# 1. Best Keeper Values (Value = Ranking - Round*12, lower is better)
df['Value Score'] = df['FantasyPros Ranking'] - (df['Round'] * 12)
best_values = df.nsmallest(15, 'Value Score', keep='first')

print("🏆 TOP 15 KEEPER VALUES (Best Value for Round Cost):")
print("=" * 80)
for _, player in best_values.iterrows():
    value_desc = "🔥 ELITE" if player['Value Score'] < -80 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD"
    print(f"{value_desc} {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']})")
print()

# 2. Team Strength Analysis
team_avg_rankings = df.groupby('Team')['FantasyPros Ranking'].mean().sort_values()
print("📊 TEAM KEEPER STRENGTH (Average Ranking - Lower is Better):")
print("=" * 80)
for team, avg_rank in team_avg_rankings.items():
    strength = "🔥 ELITE" if avg_rank < 100 else "⭐ STRONG" if avg_rank < 120 else "✅ AVERAGE" if avg_rank < 140 else "⚠️ WEAK"
    print(f"{strength} {team}: {avg_rank:.1f} avg ranking")
print()

# 3. Position Scarcity Analysis
print("🎯 POSITION ANALYSIS:")
print("=" * 80)
for position in ['QB', 'RB', 'WR', 'TE']:
    pos_players = df[df['Position'] == position]
    top_10_count = len(pos_players[pos_players['FantasyPros Ranking'] <= 10])
    top_25_count = len(pos_players[pos_players['FantasyPros Ranking'] <= 25])
    print(f"{position}: {len(pos_players)} total, {top_10_count} top-10, {top_25_count} top-25")
print()

# 4. Waiver/Free Agent Gems
waiver_players = df[df['Notes'].str.contains('Waiver|Free Agent', na=False)]
top_waivers = waiver_players.nsmallest(10, 'FantasyPros Ranking', keep='first')

print("💎 TOP WAIVER/FREE AGENT KEEPERS:")
print("=" * 80)
for _, player in top_waivers.iterrows():
    print(f"🎁 {player['Player']} ({player['Position']}) - Rank #{player['FantasyPros Ranking']} ({player['Team']}) - {player['Notes']}")
print()

# 5. Rookie Analysis
rookies = df[df['Years Kept Already'] == 0]
top_rookies = rookies.nsmallest(10, 'FantasyPros Ranking', keep='first')

print("🌟 TOP ROOKIE KEEPERS (0 Years Kept):")
print("=" * 80)
for _, player in top_rookies.iterrows():
    print(f"🆕 {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']})")
print()

# 6. Long-term Keepers (3+ years)
long_term = df[df['Years Kept Already'] >= 3]
if len(long_term) > 0:
    print("⏰ LONG-TERM KEEPERS (3+ Years):")
    print("=" * 80)
    for _, player in long_term.iterrows():
        print(f"🔄 {player['Player']} ({player['Position']}) - {player['Years Kept Already']} years, Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']})")
    print()

# 7. Round 10+ Steals
late_rounds = df[df['Round'] >= 10]
top_late = late_rounds.nsmallest(10, 'FantasyPros Ranking', keep='first')

print("💎 ROUND 10+ STEALS:")
print("=" * 80)
for _, player in top_late.iterrows():
    print(f"🎯 {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} ({player['Team']})")
print()

# 8. ECR vs ADP Insights
print("📈 ECR vs ADP INSIGHTS:")
print("=" * 80)
ecr_analysis = df['FantasyPros ECR vs ADP'].value_counts().head(5)
for diff, count in ecr_analysis.items():
    if diff != '-':
        print(f"ECR {diff} ADP: {count} players")
print()

print("=== ANALYSIS COMPLETE ===") 