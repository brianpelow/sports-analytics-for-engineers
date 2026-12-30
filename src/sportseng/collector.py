"""Illustrative team stats.

These numbers are made up to show the mapping from sport to DORA metrics. They are
not a season's real figures. An earlier version called a public sports API, but its
team list carries no turnover, possession or comeback figures, so every live report
was built mostly from zeros.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class TeamStats:
    """Raw stats for a sports team."""

    team: str
    sport: str
    wins: int = 0
    losses: int = 0
    points_per_game: float = 0.0
    points_allowed_per_game: float = 0.0
    turnover_rate: float = 0.0
    possession_seconds: float = 0.0
    comeback_wins: int = 0
    total_games: int = 0
    avg_margin: float = 0.0
    streak: str = ""


SAMPLE_TEAMS: dict[str, dict[str, Any]] = {
    "warriors": {
        "team": "Golden State Warriors",
        "sport": "nba",
        "wins": 45,
        "losses": 20,
        "points_per_game": 118.4,
        "points_allowed_per_game": 112.1,
        "turnover_rate": 13.2,
        "possession_seconds": 14.2,
        "comeback_wins": 8,
        "total_games": 65,
        "avg_margin": 6.3,
        "streak": "W3",
    },
    "lakers": {
        "team": "Los Angeles Lakers",
        "sport": "nba",
        "wins": 38,
        "losses": 27,
        "points_per_game": 114.2,
        "points_allowed_per_game": 115.8,
        "turnover_rate": 14.8,
        "possession_seconds": 15.1,
        "comeback_wins": 5,
        "total_games": 65,
        "avg_margin": -1.6,
        "streak": "L1",
    },
    "celtics": {
        "team": "Boston Celtics",
        "sport": "nba",
        "wins": 52,
        "losses": 13,
        "points_per_game": 120.6,
        "points_allowed_per_game": 108.3,
        "turnover_rate": 11.4,
        "possession_seconds": 13.8,
        "comeback_wins": 12,
        "total_games": 65,
        "avg_margin": 12.3,
        "streak": "W7",
    },
    "chiefs": {
        "team": "Kansas City Chiefs",
        "sport": "nfl",
        "wins": 14,
        "losses": 3,
        "points_per_game": 27.4,
        "points_allowed_per_game": 17.2,
        "turnover_rate": 8.2,
        "possession_seconds": 31.0,
        "comeback_wins": 4,
        "total_games": 17,
        "avg_margin": 10.2,
        "streak": "W2",
    },
    "manchester city": {
        "team": "Manchester City",
        "sport": "epl",
        "wins": 22,
        "losses": 4,
        "points_per_game": 2.8,
        "points_allowed_per_game": 0.9,
        "turnover_rate": 9.1,
        "possession_seconds": 0.0,
        "comeback_wins": 3,
        "total_games": 30,
        "avg_margin": 1.9,
        "streak": "W5",
    },
    "yankees": {
        "team": "New York Yankees",
        "sport": "mlb",
        "wins": 88,
        "losses": 54,
        "points_per_game": 4.8,
        "points_allowed_per_game": 3.9,
        "turnover_rate": 6.2,
        "possession_seconds": 0.0,
        "comeback_wins": 18,
        "total_games": 142,
        "avg_margin": 0.9,
        "streak": "W2",
    },
}


class UnknownTeam(ValueError):
    """The team is not in the sample data."""


def available_teams(sport: str | None = None) -> list[str]:
    """Full names of the teams in the sample data, optionally for one sport."""
    return sorted(
        str(v["team"]) for v in SAMPLE_TEAMS.values() if sport is None or v["sport"] == sport
    )


def get_team_stats(team: str, sport: str) -> TeamStats:
    """Return the sample stats for a team, or raise UnknownTeam."""
    wanted, sport = team.strip().lower(), sport.lower()
    for key, stats in SAMPLE_TEAMS.items():
        if stats["sport"] == sport and wanted and (key in wanted or wanted in stats["team"].lower()):
            return TeamStats(**stats)
    known = ", ".join(available_teams(sport)) or "none"
    raise UnknownTeam(f"no sample data for '{team}' in {sport}. Teams available: {known}")
