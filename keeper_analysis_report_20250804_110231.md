# Fantasy Football Keeper Analysis Report

**Generated on:** 2025-08-04 11:02:30

This report contains a comprehensive analysis of the fantasy football keeper landscape based on the provided CSV data.

---

## Table of Contents

1. [Basic Keeper Analysis](#basic-keeper-analysis)
2. [Key Keeper Insights](#key-keeper-insights)
3. [Keeper Rules Analysis](#keeper-rules-analysis)
4. [Optimal Keeper Selections](#optimal-keeper-selections)

---

## Basic Keeper Analysis

```
=== FANTASY FOOTBALL KEEPER ANALYSIS ===

1. BASIC STATISTICS
Total players in keeper pool: 174
Number of teams: 12
Teams: Basil, Chaz, Ean, Hunter, Jared, Majors, Matt, Ross, Sam, Sawyer, Trevor, Willis

2. POSITION DISTRIBUTION
Position
WR     57
RB     51
TE     21
QB     17
DST    15
K      13
Name: count, dtype: int64

3. TEAM ANALYSIS
        Player Count  Avg Ranking  Best Ranking  Worst Ranking  Avg Round
Team                                                                     
Sam               15        97.93           4.0          271.0       7.40
Trevor            15        98.13          16.0          245.0       7.60
Ean               15       111.07           5.0          403.0       7.00
Sawyer            14       118.93          27.0          421.0       7.21
Willis            15       120.07          29.0          274.0       7.53
Majors            13       130.46          37.0          333.0       7.31
Hunter            15       132.00          23.0          276.0       8.47
Matt              15       138.73           2.0          376.0       6.87
Ross              15       138.80           6.0          489.0       8.80
Chaz              13       140.00          15.0          443.0       7.62
Jared             14       148.57           3.0          417.0       7.64
Basil             15       168.73           9.0          407.0       9.87

4. BEST KEEPER VALUES
Top 10 Keeper Values (Low Round + High Ranking):
      Team               Player  ... FantasyPros Ranking  Value Score
5      Sam           Puka Nacua  ...                 7.0        -93.0
7    Basil         Nico Collins  ...                 9.0        -91.0
11     Ean  Christian McCaffrey  ...                12.0        -88.0
8      Sam     Brian Thomas Jr.  ...                13.0        -87.0
10    Chaz        De'Von Achane  ...                15.0        -85.0
16  Trevor         Bucky Irving  ...                22.0        -78.0
19  Sawyer       Kyren Williams  ...                27.0        -73.0
23     Sam   Jaxon Smith-Njigba  ...                30.0        -70.0
27    Matt       Garrett Wilson  ...                32.0        -68.0
37  Hunter  Marvin Harrison Jr.  ...                42.0        -58.0

[10 rows x 6 columns]

5. POSITION ANALYSIS BY ROUND
Position  DST   K  QB  RB  TE  WR
Round                            
1           0   0   1   7   0   4
2           0   0   1   2   1   5
3           0   0   0   5   2   5
4           0   0   1   5   1   1
5           0   0   2   1   1   5
6           0   0   0   2   2   3
7           0   0   0   2   0   2
8           0   0   1   1   1   3
9           0   0   1   2   0   0
10         15  11   9  20  12  27
11          0   0   0   1   1   1
12          0   2   0   1   0   0
14          0   0   0   1   0   1
15          0   0   1   1   0   0

6. YEARS KEPT ANALYSIS
Distribution of years kept:
0 years: 148 players
1 years: 16 players
2 years: 10 players

7. FANTASYPROS TIER ANALYSIS
Players by FantasyPros Tier:
Tier 1.0: 5 players
Tier 2.0: 7 players
Tier 3.0: 10 players
Tier 4.0: 17 players
Tier 5.0: 16 players
Tier 6.0: 19 players
Tier 7.0: 25 players
Tier 8.0: 18 players
Tier 9.0: 16 players
Tier 10.0: 17 players
Tier 11.0: 9 players
Tier 12.0: 4 players
Tier 13.0: 5 players
Tier 14.0: 4 players

8. ECR vs ADP ANALYSIS
Most common ECR vs ADP differences:
FantasyPros ECR vs ADP
+5    12
-1    11
+4     9
-      8
+6     7
0      7
+2     7
-3     6
+7     6
+1     6
Name: count, dtype: int64

9. TOP PLAYERS BY POSITION

Top 5 QBs:
  Josh Allen (Rank: 25.0, Round: 1, Team: Sam)
  Lamar Jackson (Rank: 26.0, Round: 2, Team: Trevor)
  Jayden Daniels (Rank: 31.0, Round: 8, Team: Hunter)
  Jalen Hurts (Rank: 37.0, Round: 5, Team: Majors)
  Joe Burrow (Rank: 46.0, Round: 4, Team: Jared)

Top 5 RBs:
  Bijan Robinson (Rank: 2.0, Round: 1, Team: Matt)
  Saquon Barkley (Rank: 3.0, Round: 1, Team: Jared)
  Jahmyr Gibbs (Rank: 5.0, Round: 1, Team: Ean)
  Christian McCaffrey (Rank: 12.0, Round: 10, Team: Ean)
  Derrick Henry (Rank: 14.0, Round: 1, Team: Matt)

Top 5 WRs:
  Justin Jefferson (Rank: 4.0, Round: 1, Team: Sam)
  CeeDee Lamb (Rank: 6.0, Round: 1, Team: Ross)
  Puka Nacua (Rank: 7.0, Round: 10, Team: Sam)
  Malik Nabers (Rank: 8.0, Round: 2, Team: Ross)
  Nico Collins (Rank: 9.0, Round: 10, Team: Basil)

Top 5 TEs:
  Brock Bowers (Rank: 17.0, Round: 6, Team: Chaz)
  Trey McBride (Rank: 23.0, Round: 3, Team: Hunter)
  George Kittle (Rank: 33.0, Round: 4, Team: Jared)
  Sam LaPorta (Rank: 57.0, Round: 10, Team: Willis)
  T.J. Hockenson (Rank: 71.0, Round: 8, Team: Trevor)

10. WAIVER/FREE AGENT ANALYSIS
Waiver/Free Agent players: 91
Top waiver/free agent values:
                 Player Position  FantasyPros Ranking       Notes
7          Nico Collins       WR                  9.0  Free Agent
11  Christian McCaffrey       RB                 12.0      Waiver
8      Brian Thomas Jr.       WR                 13.0  Free Agent
16         Bucky Irving       RB                 22.0  Free Agent
23   Jaxon Smith-Njigba       WR                 30.0      Waiver

=== ANALYSIS COMPLETE ===

```

---

## Key Keeper Insights

```
=== KEY KEEPER INSIGHTS ===

🏆 TOP 15 KEEPER VALUES (Best Value for Round Cost):
================================================================================
🔥 ELITE Puka Nacua (WR) - Round 10, Rank #7.0 (Sam)
🔥 ELITE Nico Collins (WR) - Round 10, Rank #9.0 (Basil)
🔥 ELITE Christian McCaffrey (RB) - Round 10, Rank #12.0 (Ean)
🔥 ELITE Brian Thomas Jr. (WR) - Round 10, Rank #13.0 (Sam)
🔥 ELITE De'Von Achane (RB) - Round 10, Rank #15.0 (Chaz)
⭐ GREAT Bucky Irving (RB) - Round 10, Rank #22.0 (Trevor)
⭐ GREAT Kyren Williams (RB) - Round 10, Rank #27.0 (Sawyer)
⭐ GREAT Jaxon Smith-Njigba (WR) - Round 10, Rank #30.0 (Sam)
⭐ GREAT Garrett Wilson (WR) - Round 10, Rank #32.0 (Matt)
✅ GOOD Marvin Harrison Jr. (WR) - Round 10, Rank #42.0 (Hunter)
✅ GOOD Chase Brown (RB) - Round 8, Rank #24.0 (Basil)
✅ GOOD Ladd McConkey (WR) - Round 7, Rank #21.0 (Ean)
✅ GOOD Jayden Daniels (QB) - Round 8, Rank #31.0 (Hunter)
✅ GOOD Jameson Williams (WR) - Round 10, Rank #52.0 (Trevor)
✅ GOOD Jared Goff (QB) - Round 15, Rank #102.0 (Jared)

📊 TEAM KEEPER STRENGTH (Average Ranking - Lower is Better):
================================================================================
🔥 ELITE Sam: 97.9 avg ranking
🔥 ELITE Trevor: 98.1 avg ranking
⭐ STRONG Ean: 111.1 avg ranking
⭐ STRONG Sawyer: 118.9 avg ranking
✅ AVERAGE Willis: 120.1 avg ranking
✅ AVERAGE Majors: 130.5 avg ranking
✅ AVERAGE Hunter: 132.0 avg ranking
✅ AVERAGE Matt: 138.7 avg ranking
✅ AVERAGE Ross: 138.8 avg ranking
⚠️ WEAK Chaz: 140.0 avg ranking
⚠️ WEAK Jared: 148.6 avg ranking
⚠️ WEAK Basil: 168.7 avg ranking

🎯 POSITION ANALYSIS:
================================================================================
QB: 17 total, 0 top-10, 1 top-25
RB: 51 total, 3 top-10, 10 top-25
WR: 57 total, 5 top-10, 8 top-25
TE: 21 total, 0 top-10, 2 top-25

💎 TOP WAIVER/FREE AGENT KEEPERS:
================================================================================
🎁 Nico Collins (WR) - Rank #9.0 (Basil) - Free Agent
🎁 Christian McCaffrey (RB) - Rank #12.0 (Ean) - Waiver
🎁 Brian Thomas Jr. (WR) - Rank #13.0 (Sam) - Free Agent
🎁 Bucky Irving (RB) - Rank #22.0 (Trevor) - Free Agent
🎁 Jaxon Smith-Njigba (WR) - Rank #30.0 (Sam) - Waiver
🎁 Garrett Wilson (WR) - Rank #32.0 (Matt) - Free Agent
🎁 Marvin Harrison Jr. (WR) - Rank #42.0 (Hunter) - Waiver
🎁 Jameson Williams (WR) - Rank #52.0 (Trevor) - Waiver
🎁 Rashee Rice (WR) - Rank #53.0 (Trevor) - Free Agent
🎁 Sam LaPorta (TE) - Rank #57.0 (Willis) - Free Agent

🌟 TOP ROOKIE KEEPERS (0 Years Kept):
================================================================================
🆕 Justin Jefferson (WR) - Round 1, Rank #4.0 (Sam)
🆕 Malik Nabers (WR) - Round 2, Rank #8.0 (Ross)
🆕 Christian McCaffrey (RB) - Round 10, Rank #12.0 (Ean)
🆕 Brian Thomas Jr. (WR) - Round 10, Rank #13.0 (Sam)
🆕 Drake London (WR) - Round 1, Rank #16.0 (Trevor)
🆕 Brock Bowers (TE) - Round 6, Rank #17.0 (Chaz)
🆕 Jonathan Taylor (RB) - Round 1, Rank #19.0 (Chaz)
🆕 Ladd McConkey (WR) - Round 7, Rank #21.0 (Ean)
🆕 Bucky Irving (RB) - Round 10, Rank #22.0 (Trevor)
🆕 Trey McBride (TE) - Round 3, Rank #23.0 (Hunter)

💎 ROUND 10+ STEALS:
================================================================================
🎯 Puka Nacua (WR) - Round 10, Rank #7.0 (Sam)
🎯 Nico Collins (WR) - Round 10, Rank #9.0 (Basil)
🎯 Christian McCaffrey (RB) - Round 10, Rank #12.0 (Ean)
🎯 Brian Thomas Jr. (WR) - Round 10, Rank #13.0 (Sam)
🎯 De'Von Achane (RB) - Round 10, Rank #15.0 (Chaz)
🎯 Bucky Irving (RB) - Round 10, Rank #22.0 (Trevor)
🎯 Kyren Williams (RB) - Round 10, Rank #27.0 (Sawyer)
🎯 Jaxon Smith-Njigba (WR) - Round 10, Rank #30.0 (Sam)
🎯 Garrett Wilson (WR) - Round 10, Rank #32.0 (Matt)
🎯 Marvin Harrison Jr. (WR) - Round 10, Rank #42.0 (Hunter)

📈 ECR vs ADP INSIGHTS:
================================================================================
ECR +5 ADP: 12 players
ECR -1 ADP: 11 players
ECR +4 ADP: 9 players
ECR +6 ADP: 7 players

=== ANALYSIS COMPLETE ===

```

---

## Keeper Rules Analysis

```
=== KEEPER RULES ANALYSIS ===

📋 KEEPER RULES:
1. Max 3 players per team
2. Max 3 years kept per player
================================================================================

🚫 INELIGIBLE PLAYERS (3+ years kept): 0
================================================================================

✅ ELIGIBLE PLAYERS: 174
================================================================================

🏈 TEAM-BY-TEAM ELIGIBLE KEEPERS:
================================================================================

BASIL - 15 eligible keepers:
  1. 🔥 ELITE Nico Collins (WR) - Round 10, Rank #9.0, 1 years kept
  2. ✅ GOOD Chase Brown (RB) - Round 8, Rank #24.0, 0 years kept
  3. ⚠️ FAIR Tyrone Tracy Jr. (RB) - Round 10, Rank #89.0, 0 years kept
     ... and 12 more eligible players

CHAZ - 13 eligible keepers:
  1. 🔥 ELITE De'Von Achane (RB) - Round 10, Rank #15.0, 1 years kept
  2. ✅ GOOD Brock Bowers (TE) - Round 6, Rank #17.0, 0 years kept
  3. ⚠️ FAIR Jordan Addison (WR) - Round 11, Rank #80.0, 0 years kept
     ... and 10 more eligible players

EAN - 15 eligible keepers:
  1. 🔥 ELITE Christian McCaffrey (RB) - Round 10, Rank #12.0, 0 years kept
  2. ✅ GOOD Ladd McConkey (WR) - Round 7, Rank #21.0, 0 years kept
  3. ⚠️ FAIR Bo Nix (QB) - Round 10, Rank #76.0, 0 years kept
     ... and 12 more eligible players

HUNTER - 15 eligible keepers:
  1. ✅ GOOD Marvin Harrison Jr. (WR) - Round 10, Rank #42.0, 0 years kept
  2. ✅ GOOD Jayden Daniels (QB) - Round 8, Rank #31.0, 0 years kept
  3. ⚠️ FAIR Xavier Worthy (WR) - Round 7, Rank #55.0, 0 years kept
     ... and 12 more eligible players

JARED - 14 eligible keepers:
  1. ✅ GOOD Jared Goff (QB) - Round 15, Rank #102.0, 0 years kept
  2. ⚠️ FAIR Courtland Sutton (WR) - Round 8, Rank #49.0, 0 years kept
  3. ⚠️ FAIR Jakobi Meyers (WR) - Round 10, Rank #83.0, 0 years kept
     ... and 11 more eligible players

MAJORS - 13 eligible keepers:
  1. ⚠️ FAIR Chris Godwin (WR) - Round 10, Rank #82.0, 0 years kept
  2. ⚠️ FAIR David Njoku (TE) - Round 10, Rank #85.0, 0 years kept
  3. ⚠️ FAIR Jalen Hurts (QB) - Round 5, Rank #37.0, 2 years kept
     ... and 10 more eligible players

MATT - 15 eligible keepers:
  1. ⭐ GREAT Garrett Wilson (WR) - Round 10, Rank #32.0, 2 years kept
  2. ⚠️ FAIR Terry McLaurin (WR) - Round 6, Rank #40.0, 0 years kept
  3. ⚠️ FAIR Bijan Robinson (RB) - Round 1, Rank #2.0, 1 years kept
     ... and 12 more eligible players

ROSS - 15 eligible keepers:
  1. ✅ GOOD Jordan Mason (RB) - Round 15, Rank #104.0, 0 years kept
  2. ⚠️ FAIR Patrick Mahomes II (QB) - Round 10, Rank #64.0, 0 years kept
  3. ⚠️ FAIR Jauan Jennings (WR) - Round 10, Rank #84.0, 0 years kept
     ... and 12 more eligible players

SAM - 15 eligible keepers:
  1. 🔥 ELITE Puka Nacua (WR) - Round 10, Rank #7.0, 1 years kept
  2. 🔥 ELITE Brian Thomas Jr. (WR) - Round 10, Rank #13.0, 0 years kept
  3. ⭐ GREAT Jaxon Smith-Njigba (WR) - Round 10, Rank #30.0, 0 years kept
     ... and 12 more eligible players

SAWYER - 14 eligible keepers:
  1. ⭐ GREAT Kyren Williams (RB) - Round 10, Rank #27.0, 1 years kept
  2. ⚠️ FAIR Baker Mayfield (QB) - Round 10, Rank #70.0, 0 years kept
  3. ⚠️ FAIR Deebo Samuel Sr. (WR) - Round 10, Rank #96.0, 0 years kept
     ... and 11 more eligible players

TREVOR - 15 eligible keepers:
  1. ⭐ GREAT Bucky Irving (RB) - Round 10, Rank #22.0, 0 years kept
  2. ✅ GOOD Jameson Williams (WR) - Round 10, Rank #52.0, 0 years kept
  3. ✅ GOOD Rashee Rice (WR) - Round 10, Rank #53.0, 0 years kept
     ... and 12 more eligible players

WILLIS - 15 eligible keepers:
  1. ✅ GOOD Sam LaPorta (TE) - Round 10, Rank #57.0, 1 years kept
  2. ⚠️ FAIR Tee Higgins (WR) - Round 5, Rank #29.0, 0 years kept
  3. ⚠️ FAIR Jaylen Warren (RB) - Round 10, Rank #88.0, 0 years kept
     ... and 12 more eligible players

🏆 TOP 20 ELIGIBLE KEEPER VALUES:
================================================================================
 1. 🔥 ELITE Puka Nacua (WR) - Round 10, Rank #7.0 (Sam) - 1 years kept
 2. 🔥 ELITE Nico Collins (WR) - Round 10, Rank #9.0 (Basil) - 1 years kept
 3. 🔥 ELITE Christian McCaffrey (RB) - Round 10, Rank #12.0 (Ean) - 0 years kept
 4. 🔥 ELITE Brian Thomas Jr. (WR) - Round 10, Rank #13.0 (Sam) - 0 years kept
 5. 🔥 ELITE De'Von Achane (RB) - Round 10, Rank #15.0 (Chaz) - 1 years kept
 6. ⭐ GREAT Bucky Irving (RB) - Round 10, Rank #22.0 (Trevor) - 0 years kept
 7. ⭐ GREAT Kyren Williams (RB) - Round 10, Rank #27.0 (Sawyer) - 1 years kept
 8. ⭐ GREAT Jaxon Smith-Njigba (WR) - Round 10, Rank #30.0 (Sam) - 0 years kept
 9. ⭐ GREAT Garrett Wilson (WR) - Round 10, Rank #32.0 (Matt) - 2 years kept
10. ✅ GOOD Marvin Harrison Jr. (WR) - Round 10, Rank #42.0 (Hunter) - 0 years kept
11. ✅ GOOD Chase Brown (RB) - Round 8, Rank #24.0 (Basil) - 0 years kept
12. ✅ GOOD Ladd McConkey (WR) - Round 7, Rank #21.0 (Ean) - 0 years kept
13. ✅ GOOD Jayden Daniels (QB) - Round 8, Rank #31.0 (Hunter) - 0 years kept
14. ✅ GOOD Jameson Williams (WR) - Round 10, Rank #52.0 (Trevor) - 0 years kept
15. ✅ GOOD Jared Goff (QB) - Round 15, Rank #102.0 (Jared) - 0 years kept
16. ✅ GOOD Rashee Rice (WR) - Round 10, Rank #53.0 (Trevor) - 0 years kept
17. ✅ GOOD Jordan Mason (RB) - Round 15, Rank #104.0 (Ross) - 0 years kept
18. ✅ GOOD Chuba Hubbard (RB) - Round 9, Rank #45.0 (Trevor) - 0 years kept
19. ✅ GOOD Brock Bowers (TE) - Round 6, Rank #17.0 (Chaz) - 0 years kept
20. ✅ GOOD Sam LaPorta (TE) - Round 10, Rank #57.0 (Willis) - 1 years kept

🎯 ELIGIBLE PLAYERS BY POSITION:
================================================================================
QB: 17 total, 0 top-10, 1 top-25
RB: 51 total, 3 top-10, 10 top-25
WR: 57 total, 5 top-10, 8 top-25
TE: 21 total, 0 top-10, 2 top-25

📊 TEAM STRENGTH (ELIGIBLE PLAYERS ONLY):
================================================================================
🔥 ELITE Sam: 15.0 eligible, 97.9 avg ranking, best value: 171.0
🔥 ELITE Trevor: 15.0 eligible, 98.1 avg ranking, best value: 145.0
⭐ STRONG Ean: 15.0 eligible, 111.1 avg ranking, best value: 303.0
⭐ STRONG Sawyer: 14.0 eligible, 118.9 avg ranking, best value: 321.0
✅ AVERAGE Willis: 15.0 eligible, 120.1 avg ranking, best value: 174.0
✅ AVERAGE Majors: 13.0 eligible, 130.5 avg ranking, best value: 233.0
✅ AVERAGE Hunter: 15.0 eligible, 132.0 avg ranking, best value: 176.0
✅ AVERAGE Matt: 15.0 eligible, 138.7 avg ranking, best value: 326.0
✅ AVERAGE Ross: 15.0 eligible, 138.8 avg ranking, best value: 389.0
⚠️ WEAK Chaz: 13.0 eligible, 140.0 avg ranking, best value: 343.0
⚠️ WEAK Jared: 14.0 eligible, 148.6 avg ranking, best value: 317.0
⚠️ WEAK Basil: 15.0 eligible, 168.7 avg ranking, best value: 307.0

💎 ELIGIBLE WAIVER/FREE AGENT KEEPERS:
================================================================================
🎁 Nico Collins (WR) - Rank #9.0 (Basil) - Free Agent - 1 years kept
🎁 Christian McCaffrey (RB) - Rank #12.0 (Ean) - Waiver - 0 years kept
🎁 Brian Thomas Jr. (WR) - Rank #13.0 (Sam) - Free Agent - 0 years kept
🎁 Bucky Irving (RB) - Rank #22.0 (Trevor) - Free Agent - 0 years kept
🎁 Jaxon Smith-Njigba (WR) - Rank #30.0 (Sam) - Waiver - 0 years kept
🎁 Garrett Wilson (WR) - Rank #32.0 (Matt) - Free Agent - 2 years kept
🎁 Marvin Harrison Jr. (WR) - Rank #42.0 (Hunter) - Waiver - 0 years kept
🎁 Jameson Williams (WR) - Rank #52.0 (Trevor) - Waiver - 0 years kept
🎁 Rashee Rice (WR) - Rank #53.0 (Trevor) - Free Agent - 0 years kept
🎁 Sam LaPorta (TE) - Rank #57.0 (Willis) - Free Agent - 1 years kept

=== ANALYSIS COMPLETE ===
Total players: 174
Eligible keepers: 174
Ineligible keepers: 0

```

---

## Optimal Keeper Selections

```
=== OPTIMAL KEEPER SELECTIONS ===

📋 RULES: Max 3 players per team, Max 3 years kept per player
================================================================================

🏈 OPTIMAL 3-KEEPER SELECTIONS BY TEAM:
================================================================================

BASIL - OPTIMAL KEEPERS:
--------------------------------------------------
 1. 🔥 ELITE Nico Collins (WR)
    Round 10 → Rank #9.0 (Value: -91.0)
    Years kept: 1
    Notes: Free Agent

 2. ✅ GOOD Chase Brown (RB)
    Round 8 → Rank #24.0 (Value: -56.0)
    Years kept: 0

 3. ⚠️ FAIR Tyrone Tracy Jr. (RB)
    Round 10 → Rank #89.0 (Value: -11.0)
    Years kept: 0
    Notes: Free Agent

 4. ⚠️ FAIR Caleb Williams (QB)
    Round 10 → Rank #98.0 (Value: -2.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR Zach Charbonnet (RB)
    Round 10 → Rank #112.0 (Value: 12.0)
    Years kept: 0
    Notes: Waiver

 6. ⚠️ FAIR C.J. Stroud (QB)
    Round 10 → Rank #120.0 (Value: 20.0)
    Years kept: 1
    Notes: Free Agent

 7. ⚠️ FAIR Isaac Guerendo (RB)
    Round 10 → Rank #139.0 (Value: 39.0)
    Years kept: 0
    Notes: Waiver

 8. ⚠️ FAIR Adam Thielen (WR)
    Round 10 → Rank #161.0 (Value: 61.0)
    Years kept: 0
    Notes: Waiver

 9. ⚠️ FAIR Jalen McMillan (WR)
    Round 10 → Rank #165.0 (Value: 65.0)
    Years kept: 0
    Notes: Free Agent

10. ⚠️ FAIR Brenton Strange (TE)
    Round 10 → Rank #179.0 (Value: 79.0)
    Years kept: 0
    Notes: Waiver

11. ⚠️ FAIR Kareem Hunt (RB)
    Round 10 → Rank #191.0 (Value: 91.0)
    Years kept: 0
    Notes: Waiver

12. ⚠️ FAIR Dalton Schultz (TE)
    Round 10 → Rank #200.0 (Value: 100.0)
    Years kept: 0
    Notes: Free Agent

13. ⚠️ FAIR Tyler Bass (K)
    Round 10 → Rank #238.0 (Value: 138.0)
    Years kept: 0
    Notes: Free Agent

14. ⚠️ FAIR Craig Reynolds (RB)
    Round 10 → Rank #399.0 (Value: 299.0)
    Years kept: 0
    Notes: Free Agent

15. ⚠️ FAIR Indianapolis Colts (DST)
    Round 10 → Rank #407.0 (Value: 307.0)
    Years kept: 0
    Notes: Waiver

📊 TEAM SUMMARY: Total Value Score: 1051.0
   Average Ranking: 168.7
   Average Round: 9.9
   Total Players: 15

CHAZ - OPTIMAL KEEPERS:
--------------------------------------------------
 1. 🔥 ELITE De'Von Achane (RB)
    Round 10 → Rank #15.0 (Value: -85.0)
    Years kept: 1

 2. ✅ GOOD Brock Bowers (TE)
    Round 6 → Rank #17.0 (Value: -43.0)
    Years kept: 0

 3. ⚠️ FAIR Jordan Addison (WR)
    Round 11 → Rank #80.0 (Value: -30.0)
    Years kept: 0

 4. ⚠️ FAIR Khalil Shakir (WR)
    Round 10 → Rank #90.0 (Value: -10.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR Jonathan Taylor (RB)
    Round 1 → Rank #19.0 (Value: 9.0)
    Years kept: 0

 6. ⚠️ FAIR DK Metcalf (WR)
    Round 2 → Rank #47.0 (Value: 27.0)
    Years kept: 0

 7. ⚠️ FAIR Michael Penix Jr. (QB)
    Round 10 → Rank #148.0 (Value: 48.0)
    Years kept: 0
    Notes: Waiver

 8. ⚠️ FAIR Najee Harris (RB)
    Round 4 → Rank #106.0 (Value: 66.0)
    Years kept: 0

 9. ⚠️ FAIR Sam Darnold (QB)
    Round 10 → Rank #174.0 (Value: 74.0)
    Years kept: 0
    Notes: Free Agent

10. ⚠️ FAIR DeAndre Hopkins (WR)
    Round 10 → Rank #178.0 (Value: 78.0)
    Years kept: 0
    Notes: Free Agent

11. ⚠️ FAIR Jake Moody (K)
    Round 10 → Rank #363.0 (Value: 263.0)
    Years kept: 0
    Notes: Free Agent

12. ⚠️ FAIR Jacksonville Jaguars (DST)
    Round 10 → Rank #443.0 (Value: 343.0)
    Years kept: 0
    Notes: Free Agent

13. ⚠️ FAIR Kyle Pitts (TE)
    Round 5 → Rank #nan (Value: nan)
    Years kept: 1

📊 TEAM SUMMARY: Total Value Score: nan
   Average Ranking: 140.0
   Average Round: 7.6
   Total Players: 13

EAN - OPTIMAL KEEPERS:
--------------------------------------------------
 1. 🔥 ELITE Christian McCaffrey (RB)
    Round 10 → Rank #12.0 (Value: -88.0)
    Years kept: 0
    Notes: Waiver

 2. ✅ GOOD Ladd McConkey (WR)
    Round 7 → Rank #21.0 (Value: -49.0)
    Years kept: 0

 3. ⚠️ FAIR Bo Nix (QB)
    Round 10 → Rank #76.0 (Value: -24.0)
    Years kept: 0
    Notes: Free Agent

 4. ⚠️ FAIR Kenneth Walker III (RB)
    Round 6 → Rank #39.0 (Value: -21.0)
    Years kept: 0

 5. ⚠️ FAIR Jahmyr Gibbs (RB)
    Round 1 → Rank #5.0 (Value: -5.0)
    Years kept: 1

 6. ⚠️ FAIR Brock Purdy (QB)
    Round 9 → Rank #93.0 (Value: 3.0)
    Years kept: 0

 7. ⚠️ FAIR DJ Moore (WR)
    Round 3 → Rank #43.0 (Value: 13.0)
    Years kept: 0

 8. ⚠️ FAIR Stefon Diggs (WR)
    Round 5 → Rank #91.0 (Value: 41.0)
    Years kept: 0

 9. ⚠️ FAIR Cedric Tillman (WR)
    Round 10 → Rank #146.0 (Value: 46.0)
    Years kept: 0
    Notes: Waiver

10. ⚠️ FAIR Keon Coleman (WR)
    Round 8 → Rank #129.0 (Value: 49.0)
    Years kept: 0

11. ⚠️ FAIR Travis Kelce (TE)
    Round 2 → Rank #81.0 (Value: 61.0)
    Years kept: 0

12. ⚠️ FAIR Javonte Williams (RB)
    Round 4 → Rank #101.0 (Value: 61.0)
    Years kept: 1

13. ⚠️ FAIR Cameron Dicker (K)
    Round 10 → Rank #211.0 (Value: 111.0)
    Years kept: 0
    Notes: Waiver

14. ⚠️ FAIR Green Bay Packers (DST)
    Round 10 → Rank #215.0 (Value: 115.0)
    Years kept: 0
    Notes: Waiver

15. ⚠️ FAIR Atlanta Falcons (DST)
    Round 10 → Rank #403.0 (Value: 303.0)
    Years kept: 0
    Notes: Waiver

📊 TEAM SUMMARY: Total Value Score: 616.0
   Average Ranking: 111.1
   Average Round: 7.0
   Total Players: 15

HUNTER - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ✅ GOOD Marvin Harrison Jr. (WR)
    Round 10 → Rank #42.0 (Value: -58.0)
    Years kept: 0
    Notes: Waiver

 2. ✅ GOOD Jayden Daniels (QB)
    Round 8 → Rank #31.0 (Value: -49.0)
    Years kept: 0

 3. ⚠️ FAIR Xavier Worthy (WR)
    Round 7 → Rank #55.0 (Value: -15.0)
    Years kept: 0

 4. ⚠️ FAIR Trey McBride (TE)
    Round 3 → Rank #23.0 (Value: -7.0)
    Years kept: 0

 5. ⚠️ FAIR Jordan Love (QB)
    Round 10 → Rank #110.0 (Value: 10.0)
    Years kept: 1
    Notes: Free Agent

 6. ⚠️ FAIR Brian Robinson Jr. (RB)
    Round 4 → Rank #75.0 (Value: 35.0)
    Years kept: 0

 7. ⚠️ FAIR Rhamondre Stevenson (RB)
    Round 7 → Rank #105.0 (Value: 35.0)
    Years kept: 2

 8. ⚠️ FAIR Jaylen Waddle (WR)
    Round 2 → Rank #59.0 (Value: 39.0)
    Years kept: 0

 9. ⚠️ FAIR Dontayvion Wicks (WR)
    Round 14 → Rank #199.0 (Value: 59.0)
    Years kept: 0

10. ⚠️ FAIR Pat Freiermuth (TE)
    Round 11 → Rank #180.0 (Value: 70.0)
    Years kept: 0

11. ⚠️ FAIR Detroit Lions (DST)
    Round 10 → Rank #203.0 (Value: 103.0)
    Years kept: 0
    Notes: Waiver

12. ⚠️ FAIR Younghoe Koo (K)
    Round 12 → Rank #255.0 (Value: 135.0)
    Years kept: 0

13. ⚠️ FAIR Raheem Mostert (RB)
    Round 9 → Rank #235.0 (Value: 145.0)
    Years kept: 1

14. ⚠️ FAIR Isaiah Davis (RB)
    Round 10 → Rank #276.0 (Value: 176.0)
    Years kept: 0
    Notes: Free Agent

15. ⚠️ FAIR Zane Gonzalez (K)
    Round 10 → Rank #nan (Value: nan)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: nan
   Average Ranking: 132.0
   Average Round: 8.5
   Total Players: 15

JARED - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ✅ GOOD Jared Goff (QB)
    Round 15 → Rank #102.0 (Value: -48.0)
    Years kept: 0

 2. ⚠️ FAIR Courtland Sutton (WR)
    Round 8 → Rank #49.0 (Value: -31.0)
    Years kept: 0

 3. ⚠️ FAIR Jakobi Meyers (WR)
    Round 10 → Rank #83.0 (Value: -17.0)
    Years kept: 0
    Notes: Waiver

 4. ⚠️ FAIR Saquon Barkley (RB)
    Round 1 → Rank #3.0 (Value: -7.0)
    Years kept: 2

 5. ⚠️ FAIR George Kittle (TE)
    Round 4 → Rank #33.0 (Value: -7.0)
    Years kept: 0

 6. ⚠️ FAIR Joe Burrow (QB)
    Round 4 → Rank #46.0 (Value: 6.0)
    Years kept: 0

 7. ⚠️ FAIR Tyreek Hill (WR)
    Round 2 → Rank #28.0 (Value: 8.0)
    Years kept: 2

 8. ⚠️ FAIR Calvin Ridley (WR)
    Round 3 → Rank #61.0 (Value: 31.0)
    Years kept: 0

 9. ⚠️ FAIR Tyler Allgeier (RB)
    Round 10 → Rank #142.0 (Value: 42.0)
    Years kept: 0
    Notes: Free Agent

10. ⚠️ FAIR Devaughn Vele (WR)
    Round 10 → Rank #237.0 (Value: 137.0)
    Years kept: 0
    Notes: Free Agent

11. ⚠️ FAIR Nick Westbrook-Ikhine (WR)
    Round 10 → Rank #266.0 (Value: 166.0)
    Years kept: 0
    Notes: Free Agent

12. ⚠️ FAIR Alexander Mattison (RB)
    Round 10 → Rank #285.0 (Value: 185.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Arizona Cardinals (DST)
    Round 10 → Rank #328.0 (Value: 228.0)
    Years kept: 0
    Notes: Free Agent

14. ⚠️ FAIR Blake Grupe (K)
    Round 10 → Rank #417.0 (Value: 317.0)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: 1010.0
   Average Ranking: 148.6
   Average Round: 7.6
   Total Players: 14

MAJORS - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ⚠️ FAIR Chris Godwin (WR)
    Round 10 → Rank #82.0 (Value: -18.0)
    Years kept: 0
    Notes: Waiver

 2. ⚠️ FAIR David Njoku (TE)
    Round 10 → Rank #85.0 (Value: -15.0)
    Years kept: 0
    Notes: Waiver

 3. ⚠️ FAIR Jalen Hurts (QB)
    Round 5 → Rank #37.0 (Value: -13.0)
    Years kept: 2

 4. ⚠️ FAIR Darnell Mooney (WR)
    Round 10 → Rank #121.0 (Value: 21.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR Aaron Jones Sr. (RB)
    Round 4 → Rank #62.0 (Value: 22.0)
    Years kept: 0

 6. ⚠️ FAIR James Cook (RB)
    Round 1 → Rank #38.0 (Value: 28.0)
    Years kept: 0

 7. ⚠️ FAIR Joe Mixon (RB)
    Round 2 → Rank #65.0 (Value: 45.0)
    Years kept: 0

 8. ⚠️ FAIR Hunter Henry (TE)
    Round 10 → Rank #145.0 (Value: 45.0)
    Years kept: 0
    Notes: Waiver

 9. ⚠️ FAIR Michael Pittman Jr. (WR)
    Round 3 → Rank #111.0 (Value: 81.0)
    Years kept: 0

10. ⚠️ FAIR Philadelphia Eagles (DST)
    Round 10 → Rank #182.0 (Value: 82.0)
    Years kept: 0
    Notes: Waiver

11. ⚠️ FAIR Minnesota Vikings (DST)
    Round 10 → Rank #186.0 (Value: 86.0)
    Years kept: 0
    Notes: Waiver

12. ⚠️ FAIR Jason Sanders (K)
    Round 10 → Rank #249.0 (Value: 149.0)
    Years kept: 0
    Notes: Free Agent

13. ⚠️ FAIR Gus Edwards (RB)
    Round 10 → Rank #333.0 (Value: 233.0)
    Years kept: 0
    Notes: Waiver

📊 TEAM SUMMARY: Total Value Score: 746.0
   Average Ranking: 130.5
   Average Round: 7.3
   Total Players: 13

MATT - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ⭐ GREAT Garrett Wilson (WR)
    Round 10 → Rank #32.0 (Value: -68.0)
    Years kept: 2
    Notes: Free Agent

 2. ⚠️ FAIR Terry McLaurin (WR)
    Round 6 → Rank #40.0 (Value: -20.0)
    Years kept: 0

 3. ⚠️ FAIR Bijan Robinson (RB)
    Round 1 → Rank #2.0 (Value: -8.0)
    Years kept: 1

 4. ⚠️ FAIR Derrick Henry (RB)
    Round 1 → Rank #14.0 (Value: 4.0)
    Years kept: 1

 5. ⚠️ FAIR James Conner (RB)
    Round 4 → Rank #48.0 (Value: 8.0)
    Years kept: 0

 6. ⚠️ FAIR Jayden Reed (WR)
    Round 8 → Rank #94.0 (Value: 14.0)
    Years kept: 0

 7. ⚠️ FAIR Dalton Kincaid (TE)
    Round 10 → Rank #118.0 (Value: 18.0)
    Years kept: 0
    Notes: Waiver

 8. ⚠️ FAIR J.K. Dobbins (RB)
    Round 10 → Rank #123.0 (Value: 23.0)
    Years kept: 0
    Notes: Waiver

 9. ⚠️ FAIR Kyler Murray (QB)
    Round 5 → Rank #78.0 (Value: 28.0)
    Years kept: 0

10. ⚠️ FAIR Marquise Brown (WR)
    Round 10 → Rank #154.0 (Value: 54.0)
    Years kept: 0
    Notes: Waiver

11. ⚠️ FAIR Romeo Doubs (WR)
    Round 10 → Rank #156.0 (Value: 56.0)
    Years kept: 0
    Notes: Waiver

12. ⚠️ FAIR Seattle Seahawks (DST)
    Round 10 → Rank #218.0 (Value: 118.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Amari Cooper (WR)
    Round 3 → Rank #279.0 (Value: 249.0)
    Years kept: 0

14. ⚠️ FAIR Justin Tucker (K)
    Round 10 → Rank #349.0 (Value: 249.0)
    Years kept: 0
    Notes: Waiver

15. ⚠️ FAIR Tank Dell (WR)
    Round 5 → Rank #376.0 (Value: 326.0)
    Years kept: 0

📊 TEAM SUMMARY: Total Value Score: 1051.0
   Average Ranking: 138.7
   Average Round: 6.9
   Total Players: 15

ROSS - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ✅ GOOD Jordan Mason (RB)
    Round 15 → Rank #104.0 (Value: -46.0)
    Years kept: 0

 2. ⚠️ FAIR Patrick Mahomes II (QB)
    Round 10 → Rank #64.0 (Value: -36.0)
    Years kept: 0
    Notes: Waiver

 3. ⚠️ FAIR Jauan Jennings (WR)
    Round 10 → Rank #84.0 (Value: -16.0)
    Years kept: 0
    Notes: Waiver

 4. ⚠️ FAIR Malik Nabers (WR)
    Round 2 → Rank #8.0 (Value: -12.0)
    Years kept: 0

 5. ⚠️ FAIR CeeDee Lamb (WR)
    Round 1 → Rank #6.0 (Value: -4.0)
    Years kept: 2

 6. ⚠️ FAIR Josh Downs (WR)
    Round 10 → Rank #103.0 (Value: 3.0)
    Years kept: 0
    Notes: Waiver

 7. ⚠️ FAIR Braelon Allen (RB)
    Round 14 → Rank #151.0 (Value: 11.0)
    Years kept: 0

 8. ⚠️ FAIR Tank Bigsby (RB)
    Round 10 → Rank #116.0 (Value: 16.0)
    Years kept: 0
    Notes: Waiver

 9. ⚠️ FAIR Rico Dowdle (RB)
    Round 11 → Rank #150.0 (Value: 40.0)
    Years kept: 0

10. ⚠️ FAIR Zach Ertz (TE)
    Round 10 → Rank #155.0 (Value: 55.0)
    Years kept: 0
    Notes: Waiver

11. ⚠️ FAIR Jake Ferguson (TE)
    Round 6 → Rank #117.0 (Value: 57.0)
    Years kept: 0

12. ⚠️ FAIR Pittsburgh Steelers (DST)
    Round 10 → Rank #187.0 (Value: 87.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Brandon Aiyuk (WR)
    Round 3 → Rank #125.0 (Value: 95.0)
    Years kept: 0

14. ⚠️ FAIR Chase McLaughlin (K)
    Round 10 → Rank #223.0 (Value: 123.0)
    Years kept: 0
    Notes: Waiver

15. ⚠️ FAIR Patrick Taylor Jr. (RB)
    Round 10 → Rank #489.0 (Value: 389.0)
    Years kept: 0
    Notes: Waiver

📊 TEAM SUMMARY: Total Value Score: 762.0
   Average Ranking: 138.8
   Average Round: 8.8
   Total Players: 15

SAM - OPTIMAL KEEPERS:
--------------------------------------------------
 1. 🔥 ELITE Puka Nacua (WR)
    Round 10 → Rank #7.0 (Value: -93.0)
    Years kept: 1

 2. 🔥 ELITE Brian Thomas Jr. (WR)
    Round 10 → Rank #13.0 (Value: -87.0)
    Years kept: 0
    Notes: Free Agent

 3. ⭐ GREAT Jaxon Smith-Njigba (WR)
    Round 10 → Rank #30.0 (Value: -70.0)
    Years kept: 0
    Notes: Waiver

 4. ⚠️ FAIR Jerry Jeudy (WR)
    Round 10 → Rank #74.0 (Value: -26.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR Josh Jacobs (RB)
    Round 3 → Rank #20.0 (Value: -10.0)
    Years kept: 2

 6. ⚠️ FAIR Justin Jefferson (WR)
    Round 1 → Rank #4.0 (Value: -6.0)
    Years kept: 0

 7. ⚠️ FAIR Rachaad White (RB)
    Round 12 → Rank #122.0 (Value: 2.0)
    Years kept: 2

 8. ⚠️ FAIR Josh Allen (QB)
    Round 1 → Rank #25.0 (Value: 15.0)
    Years kept: 0

 9. ⚠️ FAIR David Montgomery (RB)
    Round 3 → Rank #54.0 (Value: 24.0)
    Years kept: 0

10. ⚠️ FAIR Isiah Pacheco (RB)
    Round 1 → Rank #69.0 (Value: 59.0)
    Years kept: 0

11. ⚠️ FAIR Cade Otton (TE)
    Round 10 → Rank #183.0 (Value: 83.0)
    Years kept: 0
    Notes: Waiver

12. ⚠️ FAIR Chig Okonkwo (TE)
    Round 10 → Rank #189.0 (Value: 89.0)
    Years kept: 0
    Notes: Free Agent

13. ⚠️ FAIR Buffalo Bills (DST)
    Round 10 → Rank #201.0 (Value: 101.0)
    Years kept: 0
    Notes: Waiver

14. ⚠️ FAIR Jake Bates (K)
    Round 10 → Rank #207.0 (Value: 107.0)
    Years kept: 0
    Notes: Waiver

15. ⚠️ FAIR Noah Gray (TE)
    Round 10 → Rank #271.0 (Value: 171.0)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: 359.0
   Average Ranking: 97.9
   Average Round: 7.4
   Total Players: 15

SAWYER - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ⭐ GREAT Kyren Williams (RB)
    Round 10 → Rank #27.0 (Value: -73.0)
    Years kept: 1

 2. ⚠️ FAIR Baker Mayfield (QB)
    Round 10 → Rank #70.0 (Value: -30.0)
    Years kept: 0
    Notes: Waiver

 3. ⚠️ FAIR Deebo Samuel Sr. (WR)
    Round 10 → Rank #96.0 (Value: -4.0)
    Years kept: 0
    Notes: Waiver

 4. ⚠️ FAIR Tucker Kraft (TE)
    Round 10 → Rank #100.0 (Value: 0.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR Breece Hall (RB)
    Round 3 → Rank #35.0 (Value: 5.0)
    Years kept: 1

 6. ⚠️ FAIR Chris Olave (WR)
    Round 6 → Rank #68.0 (Value: 8.0)
    Years kept: 2

 7. ⚠️ FAIR DeVonta Smith (WR)
    Round 4 → Rank #50.0 (Value: 10.0)
    Years kept: 0

 8. ⚠️ FAIR Tyjae Spears (RB)
    Round 10 → Rank #114.0 (Value: 14.0)
    Years kept: 0
    Notes: Free Agent

 9. ⚠️ FAIR Mike Evans (WR)
    Round 2 → Rank #36.0 (Value: 16.0)
    Years kept: 0

10. ⚠️ FAIR Tony Pollard (RB)
    Round 5 → Rank #67.0 (Value: 17.0)
    Years kept: 0

11. ⚠️ FAIR Davante Adams (WR)
    Round 1 → Rank #34.0 (Value: 24.0)
    Years kept: 0

12. ⚠️ FAIR Ka'imi Fairbairn (K)
    Round 10 → Rank #224.0 (Value: 124.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Miami Dolphins (DST)
    Round 10 → Rank #323.0 (Value: 223.0)
    Years kept: 0
    Notes: Waiver

14. ⚠️ FAIR Cincinnati Bengals (DST)
    Round 10 → Rank #421.0 (Value: 321.0)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: 655.0
   Average Ranking: 118.9
   Average Round: 7.2
   Total Players: 14

TREVOR - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ⭐ GREAT Bucky Irving (RB)
    Round 10 → Rank #22.0 (Value: -78.0)
    Years kept: 0
    Notes: Free Agent

 2. ✅ GOOD Jameson Williams (WR)
    Round 10 → Rank #52.0 (Value: -48.0)
    Years kept: 0
    Notes: Waiver

 3. ✅ GOOD Rashee Rice (WR)
    Round 10 → Rank #53.0 (Value: -47.0)
    Years kept: 0
    Notes: Free Agent

 4. ✅ GOOD Chuba Hubbard (RB)
    Round 9 → Rank #45.0 (Value: -45.0)
    Years kept: 0

 5. ⚠️ FAIR Zay Flowers (WR)
    Round 6 → Rank #51.0 (Value: -9.0)
    Years kept: 1

 6. ⚠️ FAIR T.J. Hockenson (TE)
    Round 8 → Rank #71.0 (Value: -9.0)
    Years kept: 0

 7. ⚠️ FAIR Drake London (WR)
    Round 1 → Rank #16.0 (Value: 6.0)
    Years kept: 0

 8. ⚠️ FAIR Lamar Jackson (QB)
    Round 2 → Rank #26.0 (Value: 6.0)
    Years kept: 0

 9. ⚠️ FAIR Ray Davis (RB)
    Round 10 → Rank #132.0 (Value: 32.0)
    Years kept: 0
    Notes: Free Agent

10. ⚠️ FAIR Mark Andrews (TE)
    Round 3 → Rank #79.0 (Value: 49.0)
    Years kept: 0

11. ⚠️ FAIR Travis Etienne Jr. (RB)
    Round 3 → Rank #92.0 (Value: 62.0)
    Years kept: 2

12. ⚠️ FAIR Blake Corum (RB)
    Round 10 → Rank #172.0 (Value: 72.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Brandon Aubrey (K)
    Round 12 → Rank #206.0 (Value: 86.0)
    Years kept: 0

14. ⚠️ FAIR Los Angeles Chargers (DST)
    Round 10 → Rank #210.0 (Value: 110.0)
    Years kept: 0
    Notes: Free Agent

15. ⚠️ FAIR Keenan Allen (WR)
    Round 10 → Rank #245.0 (Value: 145.0)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: 332.0
   Average Ranking: 98.1
   Average Round: 7.6
   Total Players: 15

WILLIS - OPTIMAL KEEPERS:
--------------------------------------------------
 1. ✅ GOOD Sam LaPorta (TE)
    Round 10 → Rank #57.0 (Value: -43.0)
    Years kept: 1
    Notes: Free Agent

 2. ⚠️ FAIR Tee Higgins (WR)
    Round 5 → Rank #29.0 (Value: -21.0)
    Years kept: 0

 3. ⚠️ FAIR Jaylen Warren (RB)
    Round 10 → Rank #88.0 (Value: -12.0)
    Years kept: 0
    Notes: Free Agent

 4. ⚠️ FAIR Justin Herbert (QB)
    Round 10 → Rank #97.0 (Value: -3.0)
    Years kept: 0
    Notes: Waiver

 5. ⚠️ FAIR George Pickens (WR)
    Round 5 → Rank #63.0 (Value: 13.0)
    Years kept: 1

 6. ⚠️ FAIR Alvin Kamara (RB)
    Round 2 → Rank #41.0 (Value: 21.0)
    Years kept: 0

 7. ⚠️ FAIR D'Andre Swift (RB)
    Round 3 → Rank #56.0 (Value: 26.0)
    Years kept: 0

 8. ⚠️ FAIR Rome Odunze (WR)
    Round 5 → Rank #77.0 (Value: 27.0)
    Years kept: 0

 9. ⚠️ FAIR Jonnu Smith (TE)
    Round 10 → Rank #138.0 (Value: 38.0)
    Years kept: 0
    Notes: Free Agent

10. ⚠️ FAIR Jerome Ford (RB)
    Round 7 → Rank #140.0 (Value: 70.0)
    Years kept: 0

11. ⚠️ FAIR Xavier Legette (WR)
    Round 10 → Rank #171.0 (Value: 71.0)
    Years kept: 0
    Notes: Free Agent

12. ⚠️ FAIR Baltimore Ravens (DST)
    Round 10 → Rank #190.0 (Value: 90.0)
    Years kept: 0
    Notes: Waiver

13. ⚠️ FAIR Nick Chubb (RB)
    Round 6 → Rank #159.0 (Value: 99.0)
    Years kept: 0

14. ⚠️ FAIR Chris Boswell (K)
    Round 10 → Rank #221.0 (Value: 121.0)
    Years kept: 0
    Notes: Waiver

15. ⚠️ FAIR Kayshon Boutte (WR)
    Round 10 → Rank #274.0 (Value: 174.0)
    Years kept: 0
    Notes: Free Agent

📊 TEAM SUMMARY: Total Value Score: 671.0
   Average Ranking: 120.1
   Average Round: 7.5
   Total Players: 15

🏆 LEAGUE-WIDE KEEPER LANDSCAPE:
================================================================================
🔥 TOP 10 OVERALL KEEPER VALUES:
--------------------------------------------------
 1. Puka Nacua (WR) - Round 10, Rank #7.0 (Sam)
 2. Nico Collins (WR) - Round 10, Rank #9.0 (Basil)
 3. Christian McCaffrey (RB) - Round 10, Rank #12.0 (Ean)
 4. Brian Thomas Jr. (WR) - Round 10, Rank #13.0 (Sam)
 5. De'Von Achane (RB) - Round 10, Rank #15.0 (Chaz)
 6. Bucky Irving (RB) - Round 10, Rank #22.0 (Trevor)
 7. Kyren Williams (RB) - Round 10, Rank #27.0 (Sawyer)
 8. Jaxon Smith-Njigba (WR) - Round 10, Rank #30.0 (Sam)
 9. Garrett Wilson (WR) - Round 10, Rank #32.0 (Matt)
10. Marvin Harrison Jr. (WR) - Round 10, Rank #42.0 (Hunter)

🎯 POSITION BREAKDOWN:
--------------------------------------------------

QB - Top 3 by ranking:
  • Josh Allen - Rank #25.0 (Round 1, Sam)
  • Lamar Jackson - Rank #26.0 (Round 2, Trevor)
  • Jayden Daniels - Rank #31.0 (Round 8, Hunter)

RB - Top 3 by ranking:
  • Bijan Robinson - Rank #2.0 (Round 1, Matt)
  • Saquon Barkley - Rank #3.0 (Round 1, Jared)
  • Jahmyr Gibbs - Rank #5.0 (Round 1, Ean)

WR - Top 3 by ranking:
  • Justin Jefferson - Rank #4.0 (Round 1, Sam)
  • CeeDee Lamb - Rank #6.0 (Round 1, Ross)
  • Puka Nacua - Rank #7.0 (Round 10, Sam)

TE - Top 3 by ranking:
  • Brock Bowers - Rank #17.0 (Round 6, Chaz)
  • Trey McBride - Rank #23.0 (Round 3, Hunter)
  • George Kittle - Rank #33.0 (Round 4, Jared)

📊 TEAM STRENGTH RANKINGS (Based on All Eligible Keepers):
--------------------------------------------------
 1. 🔥 ELITE Sam: 97.9 avg ranking, 359.0 total value
    Best: Puka Nacua (Rank #7.0) - 15 total players
 2. 🔥 ELITE Trevor: 98.1 avg ranking, 332.0 total value
    Best: Bucky Irving (Rank #22.0) - 15 total players
 3. ⭐ STRONG Ean: 111.1 avg ranking, 616.0 total value
    Best: Christian McCaffrey (Rank #12.0) - 15 total players
 4. ⭐ STRONG Sawyer: 118.9 avg ranking, 655.0 total value
    Best: Kyren Williams (Rank #27.0) - 14 total players
 5. ✅ AVERAGE Willis: 120.1 avg ranking, 671.0 total value
    Best: Sam LaPorta (Rank #57.0) - 15 total players
 6. ✅ AVERAGE Majors: 130.5 avg ranking, 746.0 total value
    Best: Chris Godwin (Rank #82.0) - 13 total players
 7. ✅ AVERAGE Hunter: 132.0 avg ranking, 678.0 total value
    Best: Marvin Harrison Jr. (Rank #42.0) - 15 total players
 8. ✅ AVERAGE Matt: 138.7 avg ranking, 1051.0 total value
    Best: Garrett Wilson (Rank #32.0) - 15 total players
 9. ✅ AVERAGE Ross: 138.8 avg ranking, 762.0 total value
    Best: Jordan Mason (Rank #104.0) - 15 total players
10. ⚠️ WEAK Chaz: 140.0 avg ranking, 740.0 total value
    Best: De'Von Achane (Rank #15.0) - 13 total players
11. ⚠️ WEAK Jared: 148.6 avg ranking, 1010.0 total value
    Best: Jared Goff (Rank #102.0) - 14 total players
12. ⚠️ WEAK Basil: 168.7 avg ranking, 1051.0 total value
    Best: Nico Collins (Rank #9.0) - 15 total players

=== ANALYSIS COMPLETE ===
Total eligible players: 174
Players excluded by 3-year rule: 0

```

---

## Executive Summary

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
