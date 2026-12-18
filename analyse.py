"""House prices in South London boroughs, 2015 to 2025.

Downloads the UK House Price Index full file from HM Land Registry
(cached in data/), works out yearly averages for each borough, and saves
summary.csv and a chart.
"""
import csv
import collections
import pathlib
import urllib.request

import matplotlib.pyplot as plt

URL = ("https://publicdata.landregistry.gov.uk/market-trend-data/"
       "house-price-index-data/UK-HPI-full-file-2026-10.csv")
DATA = pathlib.Path("data/UK-HPI-full-file-2026-10.csv")
OUT = pathlib.Path("charts")
BOROUGHS = ["Bexley", "Bromley", "Croydon", "Greenwich", "Kingston upon Thames",
            "Lambeth", "Lewisham", "Merton", "Southwark", "Sutton", "Wandsworth"]
FIRST, LAST = "2015", "2025"


def fetch():
    DATA.parent.mkdir(exist_ok=True)
    if not DATA.exists():
        urllib.request.urlretrieve(URL, DATA)
    return DATA


def yearly_averages(path):
    """Average AveragePrice and Index for each borough and year.

    Dates in the file are dd/mm/yyyy, so the year is the last four characters.
    """
    prices = collections.defaultdict(list)
    index = collections.defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            name = row["RegionName"]
            if name not in BOROUGHS or not row["AveragePrice"]:
                continue
            year = row["Date"][6:]
            prices[(name, year)].append(float(row["AveragePrice"]))
            index[(name, year)].append(float(row["Index"]))
    return prices, index


def main():
    OUT.mkdir(exist_ok=True)
    prices, index = yearly_averages(fetch())
    years = [str(y) for y in range(int(FIRST), int(LAST) + 1)]

    results = {}
    for b in BOROUGHS:
        avg_price = {y: sum(prices[(b, y)]) / len(prices[(b, y)]) for y in years}
        avg_index = {y: sum(index[(b, y)]) / len(index[(b, y)]) for y in years}
        results[b] = {
            "price_first": avg_price[FIRST],
            "price_last": avg_price[LAST],
            "price_change_pct": 100 * (avg_price[LAST] / avg_price[FIRST] - 1),
            "index_change_pct": 100 * (avg_index[LAST] / avg_index[FIRST] - 1),
        }

    with open("summary.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["borough", f"avg_price_{FIRST}", f"avg_price_{LAST}",
                    "price_change_pct", "index_change_pct"])
        for b in sorted(results, key=lambda k: results[k]["index_change_pct"], reverse=True):
            r = results[b]
            w.writerow([b, round(r["price_first"]), round(r["price_last"]),
                        f"{r['price_change_pct']:.1f}", f"{r['index_change_pct']:.1f}"])
    with open("summary.csv") as fh:
        print(fh.read())

    ordered = sorted(results, key=lambda k: results[k]["index_change_pct"])
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(ordered, [results[b]["index_change_pct"] for b in ordered], color="#2c3e50")
    ax.bar_label(bars, fmt="%.0f%%", padding=3)
    ax.set_xlabel(f"Change in house price index, {FIRST} to {LAST} (annual average)")
    ax.set_title("South London boroughs: house price growth, 2015 to 2025")
    fig.tight_layout()
    fig.savefig(OUT / "south_london_price_growth.png", dpi=150)


if __name__ == "__main__":
    main()
