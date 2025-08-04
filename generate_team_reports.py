import pandas as pd
from datetime import datetime

def generate_team_report(team_name, df, eligible_players):
    """Generate a comprehensive report for a specific team"""
    
    # Filter team data
    team_players = eligible_players[eligible_players['Team'] == team_name].sort_values('Value Score')
    
    # Calculate team stats
    total_value = team_players['Value Score'].sum()
    avg_ranking = team_players['FantasyPros Ranking'].mean()
    avg_round = team_players['Round'].mean()
    
    # Get top 3 keepers
    top_3 = team_players.head(3)
    
    # Position breakdown
    position_counts = team_players['Position'].value_counts()
    
    # Waiver/Free Agent players
    waiver_players = team_players[team_players['Notes'].str.contains('Waiver|Free Agent', na=False)]
    
    # Rookies (0 years kept)
    rookies = team_players[team_players['Years Kept Already'] == 0]
    
    # Generate the report
    report = f"""# {team_name.upper()} - Keeper Analysis & Draft Strategy

**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 📊 Team Overview

- **Total Eligible Keepers:** {len(team_players)}
- **Average Ranking:** {avg_ranking:.1f}
- **Average Round:** {avg_round:.1f}
- **Total Value Score:** {total_value:.1f}

---

## 🏆 Top 3 Keeper Recommendations

"""
    
    for i, (_, player) in enumerate(top_3.iterrows(), 1):
        value_desc = "🔥 ELITE" if player['Value Score'] < -100 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -20 else "⚠️ FAIR"
        report += f"### {i}. {value_desc} {player['Player']} ({player['Position']})\n"
        report += f"- **Round {player['Round']}** → **Rank #{player['FantasyPros Ranking']}** (Value: {player['Value Score']:.1f})\n"
        report += f"- **Years Kept:** {player['Years Kept Already']}\n"
        if pd.notna(player['Notes']) and player['Notes']:
            report += f"- **Notes:** {player['Notes']}\n"
        report += "\n"
    
    report += f"""## 📈 Position Breakdown

"""
    for position, count in position_counts.items():
        report += f"- **{position}:** {count} players\n"
    
    report += f"""
## 💎 Waiver/Free Agent Gems

"""
    if len(waiver_players) > 0:
        top_waivers = waiver_players.nsmallest(5, 'FantasyPros Ranking', keep='first')
        for _, player in top_waivers.iterrows():
            report += f"- **{player['Player']}** ({player['Position']}) - Rank #{player['FantasyPros Ranking']} ({player['Notes']})\n"
    else:
        report += "- No waiver/free agent players\n"
    
    report += f"""
## 🌟 Rookie Keepers (0 Years Kept)

"""
    if len(rookies) > 0:
        top_rookies = rookies.nsmallest(5, 'FantasyPros Ranking', keep='first')
        for _, player in top_rookies.iterrows():
            report += f"- **{player['Player']}** ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']}\n"
    else:
        report += "- No rookie keepers\n"
    
    report += f"""
## 🎯 Draft Strategy Recommendations

### Keeper Strategy
"""
    
    # Keeper strategy recommendations
    if len(top_3) >= 3:
        report += f"**Recommended Keepers:** {top_3.iloc[0]['Player']}, {top_3.iloc[1]['Player']}, {top_3.iloc[2]['Player']}\n\n"
        
        # Analyze keeper strengths
        positions_kept = top_3['Position'].value_counts()
        if 'WR' in positions_kept and positions_kept['WR'] >= 2:
            report += "**Strategy:** WR-heavy keeper approach. Focus on RB and QB in early rounds.\n\n"
        elif 'RB' in positions_kept and positions_kept['RB'] >= 2:
            report += "**Strategy:** RB-heavy keeper approach. Target elite WRs in early rounds.\n\n"
        else:
            report += "**Strategy:** Balanced keeper approach. BPA (Best Player Available) in early rounds.\n\n"
    
    report += f"""### Draft Priorities

"""
    
    # Determine draft priorities based on keeper situation
    keeper_positions = set(top_3['Position']) if len(top_3) > 0 else set()
    all_positions = {'QB', 'RB', 'WR', 'TE'}
    missing_positions = all_positions - keeper_positions
    
    if missing_positions:
        report += "**Priority Positions to Target:**\n"
        for pos in missing_positions:
            report += f"- {pos}\n"
        report += "\n"
    
    # Round-specific advice
    report += f"""### Round-by-Round Strategy

**Early Rounds (1-3):** """
    
    if avg_ranking < 50:
        report += "Strong keeper situation. Target BPA and fill positional needs.\n\n"
    elif avg_ranking < 100:
        report += "Solid keeper situation. Focus on elite players at positions of need.\n\n"
    else:
        report += "Weak keeper situation. Prioritize high-upside players and rookies.\n\n"
    
    report += f"""**Middle Rounds (4-8):** Target high-upside players and handcuffs.

**Late Rounds (9-15):** Focus on lottery tickets and depth pieces.

---

## 📋 Complete Keeper Options

"""
    
    for i, (_, player) in enumerate(team_players.iterrows(), 1):
        value_desc = "🔥 ELITE" if player['Value Score'] < -100 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -20 else "⚠️ FAIR"
        report += f"{i:2d}. {value_desc} {player['Player']} ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']} (Value: {player['Value Score']:.1f})\n"
        if pd.notna(player['Notes']) and player['Notes']:
            report += f"    Notes: {player['Notes']}\n"
    
    report += f"""
---

*Report generated automatically for {team_name}*
"""
    
    return report

def generate_draft_strategy_guide(df, eligible_players):
    """Generate a comprehensive draft strategy guide"""
    
    # Calculate league-wide stats
    total_players = len(eligible_players)
    avg_ranking = eligible_players['FantasyPros Ranking'].mean()
    
    # Position scarcity analysis
    position_counts = eligible_players['Position'].value_counts()
    
    # Best keeper values by position
    best_by_position = {}
    for position in ['QB', 'RB', 'WR', 'TE']:
        pos_players = eligible_players[eligible_players['Position'] == position]
        if len(pos_players) > 0:
            best_player = pos_players.nsmallest(1, 'FantasyPros Ranking', keep='first').iloc[0]
            best_by_position[position] = best_player
    
    guide = f"""# Fantasy Football Draft Strategy Guide

**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 📊 League Overview

- **Total Eligible Keepers:** {total_players}
- **Average Ranking:** {avg_ranking:.1f}
- **Teams:** 12
- **Keeper Rules:** Max 3 players, Max 3 years kept

---

## 🎯 Position Scarcity Analysis

"""
    
    for position, count in position_counts.items():
        guide += f"- **{position}:** {count} players ({count/total_players*100:.1f}%)\n"
    
    guide += f"""
## 🏆 Best Keeper Values by Position

"""
    
    for position, player in best_by_position.items():
        guide += f"### {position}: {player['Player']} ({player['Team']})\n"
        guide += f"- **Round {player['Round']}** → **Rank #{player['FantasyPros Ranking']}** (Value: {player['Value Score']:.1f})\n\n"
    
    guide += f"""## 📈 Draft Strategy by Team Strength

### Elite Teams (Sam, Trevor)
**Strategy:** Build around strong keepers. Target BPA and fill gaps.
**Focus:** Depth and upside players in middle rounds.

### Strong Teams (Ean, Sawyer, Willis)
**Strategy:** Leverage keeper advantage. Target high-upside players.
**Focus:** Handcuffs and lottery tickets in late rounds.

### Average Teams (Majors, Hunter, Matt, Ross)
**Strategy:** Balanced approach. Target value and upside.
**Focus:** Rookies and breakout candidates.

### Weak Teams (Chaz, Jared, Basil)
**Strategy:** Aggressive early drafting. Target elite players.
**Focus:** High-floor players and safe picks.

---

## 🎲 Round-by-Round Strategy

### Rounds 1-3: Foundation
- Target elite players at positions of need
- Consider keeper impact on ADP
- Don't reach for positions you're keeping

### Rounds 4-6: Building Depth
- Target high-upside players
- Consider handcuffs for your RBs
- Look for breakout candidates

### Rounds 7-10: Upside Hunting
- Target rookies and sophomores
- Look for players in good situations
- Consider team changes and coaching

### Rounds 11-15: Lottery Tickets
- Target high-upside rookies
- Consider backup QBs and TEs
- Look for players in good offenses

---

## 💡 Key Insights

1. **Round 10+ is the sweet spot** for keeper value
2. **WRs dominate** the keeper landscape
3. **Waiver wire management** is crucial
4. **Rookie keepers** offer significant future value
5. **12-team format** makes late-round picks more valuable

---

*Strategy guide generated automatically*
"""
    
    return guide

def main():
    """Generate team-specific reports and draft strategy guide"""
    
    # Read the CSV file
    df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')
    
    # Clean up the data
    df = df.dropna(subset=['Player'])
    df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
    df['Round'] = pd.to_numeric(df['Round'], errors='coerce')
    
    # Filter eligible players (less than 3 years kept)
    eligible_players = df[df['Years Kept Already'] < 3].copy()
    eligible_players['Value Score'] = eligible_players['FantasyPros Ranking'] - (eligible_players['Round'] * 12)
    
    # Get unique teams
    teams = sorted(eligible_players['Team'].unique())
    
    print("🚀 Generating team-specific reports and draft strategy guide...")
    
    # Generate team reports
    for team in teams:
        print(f"Generating report for {team}...")
        team_report = generate_team_report(team, df, eligible_players)
        
        # Save team report
        filename = f"team_report_{team.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        with open(filename, 'w') as f:
            f.write(team_report)
        print(f"✅ Saved: {filename}")
    
    # Generate draft strategy guide
    print("Generating draft strategy guide...")
    strategy_guide = generate_draft_strategy_guide(df, eligible_players)
    
    # Save strategy guide
    strategy_filename = f"draft_strategy_guide_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(strategy_filename, 'w') as f:
        f.write(strategy_guide)
    print(f"✅ Saved: {strategy_filename}")
    
    print(f"\n🎉 Generated {len(teams)} team reports + 1 strategy guide!")
    print("📄 All reports saved with timestamps for easy identification.")

if __name__ == "__main__":
    main() 