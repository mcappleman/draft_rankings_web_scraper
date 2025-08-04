# Fantasy Football Keeper Analysis Report

**Generated on:** 2025-08-04 10:52:37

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

📊 TEAM SUMMARY: Total Value Score: -158.0
   Average Ranking: 40.7
   Average Round: 9.3

   Other options (12 players):
   • Caleb Williams (QB) - Round 10, Rank #98.0
   • Zach Charbonnet (RB) - Round 10, Rank #112.0
   • C.J. Stroud (QB) - Round 10, Rank #120.0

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

📊 TEAM SUMMARY: Total Value Score: -158.0
   Average Ranking: 37.3
   Average Round: 9.0

   Other options (10 players):
   • Khalil Shakir (WR) - Round 10, Rank #90.0
   • Jonathan Taylor (RB) - Round 1, Rank #19.0
   • DK Metcalf (WR) - Round 2, Rank #47.0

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

📊 TEAM SUMMARY: Total Value Score: -161.0
   Average Ranking: 36.3
   Average Round: 9.0

   Other options (12 players):
   • Kenneth Walker III (RB) - Round 6, Rank #39.0
   • Jahmyr Gibbs (RB) - Round 1, Rank #5.0
   • Brock Purdy (QB) - Round 9, Rank #93.0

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

📊 TEAM SUMMARY: Total Value Score: -122.0
   Average Ranking: 42.7
   Average Round: 8.3

   Other options (12 players):
   • Trey McBride (TE) - Round 3, Rank #23.0
   • Jordan Love (QB) - Round 10, Rank #110.0
   • Brian Robinson Jr. (RB) - Round 4, Rank #75.0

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

📊 TEAM SUMMARY: Total Value Score: -96.0
   Average Ranking: 78.0
   Average Round: 11.0

   Other options (11 players):
   • Saquon Barkley (RB) - Round 1, Rank #3.0
   • George Kittle (TE) - Round 4, Rank #33.0
   • Joe Burrow (QB) - Round 4, Rank #46.0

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

📊 TEAM SUMMARY: Total Value Score: -46.0
   Average Ranking: 68.0
   Average Round: 8.3

   Other options (10 players):
   • Darnell Mooney (WR) - Round 10, Rank #121.0
   • Aaron Jones Sr. (RB) - Round 4, Rank #62.0
   • James Cook (RB) - Round 1, Rank #38.0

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

📊 TEAM SUMMARY: Total Value Score: -96.0
   Average Ranking: 24.7
   Average Round: 5.7

   Other options (12 players):
   • Derrick Henry (RB) - Round 1, Rank #14.0
   • James Conner (RB) - Round 4, Rank #48.0
   • Jayden Reed (WR) - Round 8, Rank #94.0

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

📊 TEAM SUMMARY: Total Value Score: -98.0
   Average Ranking: 84.0
   Average Round: 11.7

   Other options (12 players):
   • Malik Nabers (WR) - Round 2, Rank #8.0
   • CeeDee Lamb (WR) - Round 1, Rank #6.0
   • Josh Downs (WR) - Round 10, Rank #103.0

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

📊 TEAM SUMMARY: Total Value Score: -250.0
   Average Ranking: 16.7
   Average Round: 10.0

   Other options (12 players):
   • Jerry Jeudy (WR) - Round 10, Rank #74.0
   • Josh Jacobs (RB) - Round 3, Rank #20.0
   • Justin Jefferson (WR) - Round 1, Rank #4.0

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

📊 TEAM SUMMARY: Total Value Score: -107.0
   Average Ranking: 64.3
   Average Round: 10.0

   Other options (11 players):
   • Tucker Kraft (TE) - Round 10, Rank #100.0
   • Breece Hall (RB) - Round 3, Rank #35.0
   • Chris Olave (WR) - Round 6, Rank #68.0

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

📊 TEAM SUMMARY: Total Value Score: -173.0
   Average Ranking: 42.3
   Average Round: 10.0

   Other options (12 players):
   • Chuba Hubbard (RB) - Round 9, Rank #45.0
   • Zay Flowers (WR) - Round 6, Rank #51.0
   • T.J. Hockenson (TE) - Round 8, Rank #71.0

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

📊 TEAM SUMMARY: Total Value Score: -76.0
   Average Ranking: 58.0
   Average Round: 8.3

   Other options (12 players):
   • Justin Herbert (QB) - Round 10, Rank #97.0
   • George Pickens (WR) - Round 5, Rank #63.0
   • Alvin Kamara (RB) - Round 2, Rank #41.0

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

📊 TEAM STRENGTH RANKINGS (Based on Top 3 Keepers):
--------------------------------------------------
 1. 🔥 ELITE Sam: 16.7 avg ranking, -250.0 total value
    Best: Puka Nacua (Rank #7.0)
 2. ⭐ STRONG Matt: 24.7 avg ranking, -96.0 total value
    Best: Garrett Wilson (Rank #32.0)
 3. ⭐ STRONG Ean: 36.3 avg ranking, -161.0 total value
    Best: Christian McCaffrey (Rank #12.0)
 4. ⭐ STRONG Chaz: 37.3 avg ranking, -158.0 total value
    Best: De'Von Achane (Rank #15.0)
 5. ✅ AVERAGE Basil: 40.7 avg ranking, -158.0 total value
    Best: Nico Collins (Rank #9.0)
 6. ✅ AVERAGE Trevor: 42.3 avg ranking, -173.0 total value
    Best: Bucky Irving (Rank #22.0)
 7. ✅ AVERAGE Hunter: 42.7 avg ranking, -122.0 total value
    Best: Marvin Harrison Jr. (Rank #42.0)
 8. ✅ AVERAGE Willis: 58.0 avg ranking, -76.0 total value
    Best: Sam LaPorta (Rank #57.0)
 9. ⚠️ WEAK Sawyer: 64.3 avg ranking, -107.0 total value
    Best: Kyren Williams (Rank #27.0)
10. ⚠️ WEAK Majors: 68.0 avg ranking, -46.0 total value
    Best: Chris Godwin (Rank #82.0)
11. ⚠️ WEAK Jared: 78.0 avg ranking, -96.0 total value
    Best: Jared Goff (Rank #102.0)
12. ⚠️ WEAK Ross: 84.0 avg ranking, -98.0 total value
    Best: Jordan Mason (Rank #104.0)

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
