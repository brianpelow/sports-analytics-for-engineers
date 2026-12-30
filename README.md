# sports-analytics-for-engineers

> DORA metrics for sports teams — because your favorite team has a deployment problem.

![CI](https://github.com/brianpelow/sports-analytics-for-engineers/actions/workflows/ci.yml/badge.svg)

## The concept

DORA metrics measure software delivery performance. But what if we applied them to sports?

| DORA Metric | Software meaning | Sports meaning |
|-------------|-----------------|----------------|
| Deployment Frequency | How often you ship | How often you score |
| Lead Time for Changes | PR to production | Play call to execution |
| Change Failure Rate | Bad deploys / total deploys | Turnovers / total possessions |
| Failed Deployment Recovery Time | Time to restore after a failed change | How often a deficit becomes a win |

## Usage

```bash
pip install git+https://github.com/brianpelow/sports-analytics-for-engineers

sports-eng report --team "Golden State Warriors" --sport nba
sports-eng report --team "Manchester City" --sport epl
sports-eng compare --team1 "Lakers" --team2 "Celtics" --sport nba
sports-eng elite-check --team "Chiefs" --sport nfl
```

## Example output

```
Overall DORA band: HIGH
Win rate: 69.2%

Deployment Frequency        Points/game (scoring rate)       118.4   HIGH
Lead Time                   Avg possession length (seconds)  14.2s   HIGH
Change Failure Rate         Turnover rate (%)                13.2%   MEDIUM
Failed Deployment Recovery  Comeback win rate (%)            12.3%   HIGH

Illustrative sample figures, not real season statistics.
```

## Where the numbers come from

The tool ships with made-up sample figures for six teams: the Warriors, Lakers and Celtics (NBA), the Chiefs (NFL), Manchester City (EPL) and the Yankees (MLB). They show the mapping and are not a season's real statistics. Any other team is an error that lists the teams available.

DORA now defines a fifth metric, deployment rework rate. It has no sports equivalent here yet.

## License

Apache 2.0
