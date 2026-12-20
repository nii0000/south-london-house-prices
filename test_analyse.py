import csv

import analyse

HEADER = ["Date", "RegionName", "AreaCode", "AveragePrice", "Index"]


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(HEADER)
        writer.writerows(rows)
    return path


def test_averages_each_borough_by_year(tmp_path):
    path = write_csv(tmp_path / "hpi.csv", [
        ["01/01/2015", "Lambeth", "E09000022", "500000", "100"],
        ["01/02/2015", "Lambeth", "E09000022", "600000", "101"],
        ["01/01/2016", "Lambeth", "E09000022", "550000", "110"],
    ])
    prices, index = analyse.yearly_averages(path)
    assert sum(prices[("Lambeth", "2015")]) / 2 == 550000
    assert prices[("Lambeth", "2016")] == [550000.0]
    assert index[("Lambeth", "2015")] == [100.0, 101.0]


def test_ignores_regions_that_are_not_boroughs(tmp_path):
    path = write_csv(tmp_path / "hpi.csv", [
        ["01/01/2015", "Lambeth", "E09000022", "500000", "100"],
        ["01/01/2015", "England", "E92000001", "250000", "100"],
    ])
    prices, _ = analyse.yearly_averages(path)
    assert ("England", "2015") not in prices
    assert ("Lambeth", "2015") in prices


def test_skips_rows_without_a_price(tmp_path):
    path = write_csv(tmp_path / "hpi.csv", [
        ["01/01/2015", "Croydon", "E09000008", "", "100"],
        ["01/02/2015", "Croydon", "E09000008", "300000", "101"],
    ])
    prices, _ = analyse.yearly_averages(path)
    assert prices[("Croydon", "2015")] == [300000.0]


def test_year_is_read_from_day_month_year_dates(tmp_path):
    path = write_csv(tmp_path / "hpi.csv", [
        ["15/03/2019", "Bexley", "E09000004", "400000", "120"],
    ])
    prices, _ = analyse.yearly_averages(path)
    assert ("Bexley", "2019") in prices
    assert ("Bexley", "2015") not in prices
