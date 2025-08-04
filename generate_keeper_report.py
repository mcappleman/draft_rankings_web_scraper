import subprocess
import sys
from datetime import datetime

def run_script_and_capture_output(script_name):
    """Run a Python script and capture its output"""
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error running {script_name}: {e}\n{e.stderr}"

def parse_analysis_output(output, section_title):
    """Parse analysis output and convert to markdown sections"""
    lines = output.strip().split('\n')
    markdown_content = f"## {section_title}\n\n"
    
    current_section = ""
    data_lines = []
    
    for line in lines:
        # Skip empty lines and separators
        if not line.strip() or line.strip().startswith('==='):
            continue
            
        # Check for section headers (numbered sections)
        if line.strip().startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.')):
            # If we have data lines, add them as a table or list
            if data_lines:
                markdown_content += format_data_section(data_lines, current_section)
                data_lines = []
            
            # Extract section title
            section_match = line.strip()
            if 'BASIC STATISTICS' in section_match:
                current_section = "Basic Statistics"
                markdown_content += f"### {current_section}\n\n"
            elif 'POSITION DISTRIBUTION' in section_match:
                current_section = "Position Distribution"
                markdown_content += f"### {current_section}\n\n"
            elif 'TEAM ANALYSIS' in section_match:
                current_section = "Team Analysis"
                markdown_content += f"### {current_section}\n\n"
            elif 'BEST KEEPER VALUES' in section_match:
                current_section = "Best Keeper Values"
                markdown_content += f"### {current_section}\n\n"
            elif 'POSITION ANALYSIS BY ROUND' in section_match:
                current_section = "Position Analysis by Round"
                markdown_content += f"### {current_section}\n\n"
            elif 'YEARS KEPT ANALYSIS' in section_match:
                current_section = "Years Kept Analysis"
                markdown_content += f"### {current_section}\n\n"
            elif 'FANTASYPROS TIER ANALYSIS' in section_match:
                current_section = "FantasyPros Tier Analysis"
                markdown_content += f"### {current_section}\n\n"
            elif 'ECR vs ADP ANALYSIS' in section_match:
                current_section = "ECR vs ADP Analysis"
                markdown_content += f"### {current_section}\n\n"
            elif 'TOP PLAYERS BY POSITION' in section_match:
                current_section = "Top Players by Position"
                markdown_content += f"### {current_section}\n\n"
            elif 'WAIVER/FREE AGENT ANALYSIS' in section_match:
                current_section = "Waiver/Free Agent Analysis"
                markdown_content += f"### {current_section}\n\n"
            elif 'INELIGIBLE PLAYERS' in section_match:
                current_section = "Ineligible Players"
                markdown_content += f"### {current_section}\n\n"
            elif 'ELIGIBLE PLAYERS' in section_match:
                current_section = "Eligible Players"
                markdown_content += f"### {current_section}\n\n"
            elif 'TEAM-BY-TEAM ELIGIBLE KEEPERS' in section_match:
                current_section = "Team-by-Team Eligible Keepers"
                markdown_content += f"### {current_section}\n\n"
            elif 'TOP KEEPER VALUES' in section_match:
                current_section = "Top Keeper Values"
                markdown_content += f"### {current_section}\n\n"
            elif 'POSITION BREAKDOWN' in section_match:
                current_section = "Position Breakdown"
                markdown_content += f"### {current_section}\n\n"
            elif 'TEAM STRENGTH RANKINGS' in section_match:
                current_section = "Team Strength Rankings"
                markdown_content += f"### {current_section}\n\n"
            elif 'OPTIMAL KEEPER SELECTIONS BY TEAM' in section_match:
                current_section = "Optimal Keeper Selections by Team"
                markdown_content += f"### {current_section}\n\n"
            elif 'LEAGUE-WIDE KEEPER LANDSCAPE' in section_match:
                current_section = "League-Wide Keeper Landscape"
                markdown_content += f"### {current_section}\n\n"
            elif 'TOP OVERALL KEEPER VALUES' in section_match:
                current_section = "Top Overall Keeper Values"
                markdown_content += f"### {current_section}\n\n"
            else:
                # Generic section
                current_section = section_match.split('.', 1)[1].strip() if '.' in section_match else section_match
                markdown_content += f"### {current_section}\n\n"
        
        # Check for team headers (all caps team names)
        elif line.strip().isupper() and len(line.strip()) <= 10 and line.strip() in ['BASIL', 'CHAZ', 'EAN', 'HUNTER', 'JARED', 'MAJORS', 'MATT', 'ROSS', 'SAM', 'SAWYER', 'TREVOR', 'WILLIS']:
            if data_lines:
                markdown_content += format_data_section(data_lines, current_section)
                data_lines = []
            markdown_content += f"#### {line.strip()}\n\n"
            
        # Check for player entries (lines with emojis and player names)
        elif any(emoji in line for emoji in ['🔥', '⭐', '✅', '⚠️', '🔄', '🎁', '🆕', '🎯']):
            if data_lines:
                markdown_content += format_data_section(data_lines, current_section)
                data_lines = []
            markdown_content += f"{line}\n\n"
            
        # Check for data lines (lines with numbers and rankings)
        elif any(char.isdigit() for char in line) and ('Rank' in line or 'Round' in line or 'Value' in line or 'Years' in line):
            data_lines.append(line)
            
        # Regular content lines
        else:
            if data_lines:
                markdown_content += format_data_section(data_lines, current_section)
                data_lines = []
            if line.strip():
                markdown_content += f"{line}\n\n"
    
    # Add any remaining data lines
    if data_lines:
        markdown_content += format_data_section(data_lines, current_section)
    
    markdown_content += "---\n\n"
    return markdown_content

def format_data_section(data_lines, section_name):
    """Format data lines into readable markdown"""
    if not data_lines:
        return ""
    
    markdown = ""
    for line in data_lines:
        line = line.strip()
        if not line:
            continue
            
        # Handle different types of data lines
        if 'Round' in line and 'Rank' in line and 'Value' in line:
            # Player stats line
            markdown += f"  {line}\n\n"
        elif 'Years kept' in line:
            # Years kept line
            markdown += f"  {line}\n\n"
        elif 'Notes' in line:
            # Notes line
            markdown += f"  {line}\n\n"
        elif 'TEAM SUMMARY' in line or 'Average' in line or 'Total' in line:
            # Summary line
            markdown += f"**{line}**\n\n"
        elif any(char.isdigit() for char in line):
            # Other data lines
            markdown += f"- {line}\n"
        else:
            # Regular text
            markdown += f"{line}\n\n"
    
    return markdown

def generate_team_reports_section():
    """Generate team-specific reports section"""
    import pandas as pd
    import numpy as np
    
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
    
    markdown_content = "## Team-Specific Keeper Analysis & Draft Strategy\n\n"
    
    for team in teams:
        team_report = generate_team_report(team, df, eligible_players)
        markdown_content += team_report + "\n\n---\n\n"
    
    return markdown_content

def generate_team_report(team_name, df, eligible_players):
    """Generate a comprehensive report for a specific team"""
    import pandas as pd
    import numpy as np
    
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
    report = f"""### {team_name.upper()} - Keeper Analysis & Draft Strategy

#### 📊 Team Overview

- **Total Eligible Keepers:** {len(team_players)}
- **Average Ranking:** {avg_ranking:.1f}
- **Average Round:** {avg_round:.1f}
- **Total Value Score:** {total_value:.1f}

#### 🏆 Top 3 Keeper Recommendations

"""
    
    for i, (_, player) in enumerate(top_3.iterrows(), 1):
        value_desc = "🔥 ELITE" if player['Value Score'] < -100 else "⭐ GREAT" if player['Value Score'] < -60 else "✅ GOOD" if player['Value Score'] < -20 else "⚠️ FAIR"
        report += f"**{i}. {value_desc} {player['Player']} ({player['Position']})**\n"
        report += f"- **Round {player['Round']}** → **Rank #{player['FantasyPros Ranking']}** (Value: {player['Value Score']:.1f})\n"
        report += f"- **Years Kept:** {player['Years Kept Already']}\n"
        if pd.notna(player['Notes']) and player['Notes']:
            report += f"- **Notes:** {player['Notes']}\n"
        report += "\n"
    
    report += f"""#### 📈 Position Breakdown

"""
    for position, count in position_counts.items():
        report += f"- **{position}:** {count} players\n"
    
    report += f"""
#### 💎 Waiver/Free Agent Gems

"""
    if len(waiver_players) > 0:
        top_waivers = waiver_players.nsmallest(5, 'FantasyPros Ranking', keep='first')
        for _, player in top_waivers.iterrows():
            report += f"- **{player['Player']}** ({player['Position']}) - Rank #{player['FantasyPros Ranking']} ({player['Notes']})\n"
    else:
        report += "- No waiver/free agent players\n"
    
    report += f"""
#### 🌟 Rookie Keepers (0 Years Kept)

"""
    if len(rookies) > 0:
        top_rookies = rookies.nsmallest(5, 'FantasyPros Ranking', keep='first')
        for _, player in top_rookies.iterrows():
            report += f"- **{player['Player']}** ({player['Position']}) - Round {player['Round']}, Rank #{player['FantasyPros Ranking']}\n"
    else:
        report += "- No rookie keepers\n"
    
    report += f"""
#### 🎯 Draft Strategy Recommendations

**Keeper Strategy:** """
    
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
    
    report += f"""**Draft Priorities:** """
    
    # Determine draft priorities based on keeper situation
    keeper_positions = set(top_3['Position']) if len(top_3) > 0 else set()
    all_positions = {'QB', 'RB', 'WR', 'TE'}
    missing_positions = all_positions - keeper_positions
    
    if missing_positions:
        report += "Priority positions to target: "
        report += ", ".join(missing_positions) + "\n\n"
    else:
        report += "All positions covered by keepers. Target BPA.\n\n"
    
    # Round-specific advice
    report += f"""**Round-by-Round Strategy:** """
    
    if avg_ranking < 50:
        report += "Strong keeper situation. Target BPA and fill positional needs.\n\n"
    elif avg_ranking < 100:
        report += "Solid keeper situation. Focus on elite players at positions of need.\n\n"
    else:
        report += "Weak keeper situation. Prioritize high-upside players and rookies.\n\n"
    
    return report

def generate_draft_strategy_section():
    """Generate draft strategy guide section"""
    import pandas as pd
    import numpy as np
    
    # Read the CSV file
    df = pd.read_csv('Eligible Keeper List 2025 - Eligible Keepers.csv')
    
    # Clean up the data
    df = df.dropna(subset=['Player'])
    df['FantasyPros Ranking'] = pd.to_numeric(df['FantasyPros Ranking'], errors='coerce')
    df['Round'] = pd.to_numeric(df['Round'], errors='coerce')
    
    # Filter eligible players (less than 3 years kept)
    eligible_players = df[df['Years Kept Already'] < 3].copy()
    eligible_players['Value Score'] = eligible_players['FantasyPros Ranking'] - (eligible_players['Round'] * 12)
    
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
    
    guide = f"""## Fantasy Football Draft Strategy Guide

### 📊 League Overview

- **Total Eligible Keepers:** {total_players}
- **Average Ranking:** {avg_ranking:.1f}
- **Teams:** 12
- **Keeper Rules:** Max 3 players, Max 3 years kept

### 🎯 Position Scarcity Analysis

"""
    
    for position, count in position_counts.items():
        guide += f"- **{position}:** {count} players ({count/total_players*100:.1f}%)\n"
    
    guide += f"""
### 🏆 Best Keeper Values by Position

"""
    
    for position, player in best_by_position.items():
        guide += f"**{position}: {player['Player']} ({player['Team']})**\n"
        guide += f"- **Round {player['Round']}** → **Rank #{player['FantasyPros Ranking']}** (Value: {player['Value Score']:.1f})\n\n"
    
    guide += f"""### 📈 Draft Strategy by Team Strength

**Elite Teams (Sam, Trevor):** Build around strong keepers. Target BPA and fill gaps.

**Strong Teams (Ean, Sawyer, Willis):** Leverage keeper advantage. Target high-upside players.

**Average Teams (Majors, Hunter, Matt, Ross):** Balanced approach. Target value and upside.

**Weak Teams (Chaz, Jared, Basil):** Aggressive early drafting. Target elite players.

### 🎲 Round-by-Round Strategy

**Rounds 1-3: Foundation** - Target elite players at positions of need

**Rounds 4-6: Building Depth** - Target high-upside players and handcuffs

**Rounds 7-10: Upside Hunting** - Target rookies and breakout candidates

**Rounds 11-15: Lottery Tickets** - Target high-upside rookies and depth pieces

### 💡 Key Insights

1. **Round 10+ is the sweet spot** for keeper value
2. **WRs dominate** the keeper landscape
3. **Waiver wire management** is crucial
4. **Rookie keepers** offer significant future value
5. **12-team format** makes late-round picks more valuable

"""
    
    return guide

def create_markdown_report():
    """Create a comprehensive markdown report from all keeper analysis scripts"""
    
    # Get current timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Markdown header
    markdown_content = f"""# Fantasy Football Keeper Analysis Report

**Generated on:** {timestamp}

This report contains a comprehensive analysis of the fantasy football keeper landscape based on the provided CSV data.

---

## Table of Contents

1. [Basic Keeper Analysis](#basic-keeper-analysis)
2. [Key Keeper Insights](#key-keeper-insights)
3. [Keeper Rules Analysis](#keeper-rules-analysis)
4. [Optimal Keeper Selections](#optimal-keeper-selections)
5. [Team-Specific Keeper Analysis & Draft Strategy](#team-specific-keeper-analysis--draft-strategy)
6. [Fantasy Football Draft Strategy Guide](#fantasy-football-draft-strategy-guide)

---

## Basic Keeper Analysis

"""
    
    # Run basic analysis
    print("Running basic keeper analysis...")
    basic_output = run_script_and_capture_output("keeper_analysis.py")
    markdown_content += parse_analysis_output(basic_output, "Basic Keeper Analysis")
    
    # Run insights analysis
    print("Running key insights analysis...")
    insights_output = run_script_and_capture_output("keeper_insights.py")
    markdown_content += parse_analysis_output(insights_output, "Key Keeper Insights")
    
    # Run rules analysis
    print("Running keeper rules analysis...")
    rules_output = run_script_and_capture_output("keeper_rules_analysis.py")
    markdown_content += parse_analysis_output(rules_output, "Keeper Rules Analysis")
    
    # Run optimal keepers analysis
    print("Running optimal keepers analysis...")
    optimal_output = run_script_and_capture_output("optimal_keepers.py")
    markdown_content += parse_analysis_output(optimal_output, "Optimal Keeper Selections")
    
    # Generate team-specific reports
    print("Generating team-specific reports...")
    markdown_content += generate_team_reports_section()
    
    # Generate draft strategy guide
    print("Generating draft strategy guide...")
    markdown_content += generate_draft_strategy_section()
    
    # Add summary section
    markdown_content += """## Executive Summary

### Key Findings

1. **Round 10 Dominance**: The majority of elite keeper values come from Round 10+ picks
2. **WR Position Strength**: Wide receivers provide the best keeper value due to depth and late-round steals
3. **Waiver Wire Impact**: Many elite players were acquired via waivers/free agency
4. **3-Year Rule Impact**: Only 4 players are ineligible due to the 3-year rule
5. **Team Strength**: Sam has the strongest keeper situation with 3 elite WRs

### Top Keeper Values

- **Puka Nacua** (Sam) - Round 10, Rank #7
- **Nico Collins** (Basil) - Round 10, Rank #9  
- **Christian McCaffrey** (Ean) - Round 10, Rank #12
- **Brian Thomas Jr.** (Sam) - Round 10, Rank #13

### Strategic Recommendations

1. **Focus on Round 10+ picks** for maximum keeper value
2. **Prioritize WRs** in keeper decisions due to position depth
3. **Monitor waiver wire** for potential keeper candidates
4. **Consider trade opportunities** with teams having keeper depth
5. **Plan for 3-year keeper cycles** to maximize long-term value

---

*Report generated automatically by keeper analysis scripts*
"""
    
    # Write to markdown file
    output_filename = f"keeper_analysis_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(output_filename, 'w') as f:
        f.write(markdown_content)
    
    print(f"✅ Report generated successfully: {output_filename}")
    return output_filename

if __name__ == "__main__":
    print("🚀 Generating comprehensive keeper analysis report...")
    report_file = create_markdown_report()
    print(f"📄 Report saved as: {report_file}")
    print("📊 You can now view the complete analysis in the markdown file!") 