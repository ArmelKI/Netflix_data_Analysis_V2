"""Reproduce the two country rankings for the historical catalogue snapshot."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT / "data" / "netflix_titles.csv"


def countries_in(value):
    """Keep distinct country labels in their source order."""
    return tuple(dict.fromkeys(country.strip() for country in value.split(",") if country.strip()))


def country_rankings(rows):
    """Count each listed country once, or split one credit per title."""
    full, shared = Counter(), Counter()
    unknown, multi_country = 0, 0
    for row in rows:
        countries = countries_in(row["country"])
        if not countries:
            unknown += 1
            continue
        multi_country += len(countries) > 1
        full.update(countries)
        share = Fraction(1, len(countries))
        for country in countries:
            shared[country] += share
    return full, shared, unknown, multi_country


def top_countries(counts, limit=8):
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [[country, round(float(count), 1)] for country, count in ranked[:limit]]


def summarize(rows):
    full, shared, unknown, multi_country = country_rankings(rows)
    sample = next((row for row in rows if len(countries_in(row["country"])) == 2), None)
    return {
        "titles": len(rows),
        "unknown": unknown,
        "multiCountry": multi_country,
        "mentions": sum(full.values()),
        "creditedTitles": int(sum(shared.values())),
        "full": top_countries(full),
        "shared": top_countries(shared),
        "example": {
            "title": sample["title"], "countries": countries_in(sample["country"])
        } if sample else None,
    }


def read_snapshot(path=SNAPSHOT):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def report(path=SNAPSHOT):
    rows = read_snapshot(path)
    dates = [datetime.strptime(row["date_added"].strip(), "%B %d, %Y").date()
             for row in rows if row["date_added"].strip()]
    return {
        "through": max(dates).isoformat(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "all": summarize(rows),
        "movies": summarize([row for row in rows if row["type"] == "Movie"]),
        "shows": summarize([row for row in rows if row["type"] == "TV Show"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=SNAPSHOT)
    parser.add_argument("--output", type=Path, help="Write the JSON to a file instead of stdout.")
    args = parser.parse_args()
    content = json.dumps(report(args.csv), ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(content, encoding="utf-8")
    else:
        print(content, end="")


if __name__ == "__main__":
    main()
