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

---

## Basic Keeper Analysis

"""
    
    # Run basic analysis
    print("Running basic keeper analysis...")
    basic_output = run_script_and_capture_output("keeper_analysis.py")
    markdown_content += f"```\n{basic_output}\n```\n\n---\n\n"
    
    # Run insights analysis
    print("Running key insights analysis...")
    insights_output = run_script_and_capture_output("keeper_insights.py")
    markdown_content += f"## Key Keeper Insights\n\n```\n{insights_output}\n```\n\n---\n\n"
    
    # Run rules analysis
    print("Running keeper rules analysis...")
    rules_output = run_script_and_capture_output("keeper_rules_analysis.py")
    markdown_content += f"## Keeper Rules Analysis\n\n```\n{rules_output}\n```\n\n---\n\n"
    
    # Run optimal keepers analysis
    print("Running optimal keepers analysis...")
    optimal_output = run_script_and_capture_output("optimal_keepers.py")
    markdown_content += f"## Optimal Keeper Selections\n\n```\n{optimal_output}\n```\n\n---\n\n"
    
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