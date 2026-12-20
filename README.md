# South London house prices (2015 to 2025)

How much have house prices risen in South London boroughs over ten years?

## Findings

- Every borough in the analysis rose between 2015 and 2025. Growth ranged from 8.0% (Southwark) to 48.2% (Bexley).
- Bexley, Sutton and Greenwich rose the most. Lambeth, Wandsworth and Southwark rose the least.
- Average prices in the boroughs with the smallest rises were already high in 2015, so a smaller percentage rise is not necessarily a smaller cash gain.
- The price index and the average price give almost the same percentage changes here, so the result does not depend on the mix of homes sold.

![Price growth by borough](charts/south_london_price_growth.png)

## Data

Source: [UK House Price Index](https://www.gov.uk/government/statistical-data-sets/uk-house-price-index-data-downloads-october-2026), HM Land Registry, full file, October 2026 release (`UK-HPI-full-file-2026-10.csv`). This is published under the Open Government Licence. The CSV is not stored in this repository; `analyse.py` downloads it into `data/` on first run.

## Running it

```bash
python3 -m pip install -r requirements.txt
python3 analyse.py
```

This prints the borough table, writes `summary.csv`, and saves `charts/south_london_price_growth.png`.

## Running the tests

```bash
python3 -m pytest
```

The tests use small sample files, so they don't need the full data download.

## Method

- Yearly figures are the average of the monthly figures for each calendar year.
- `avg_price_*` is the average monthly price (`AveragePrice`).
- Growth is measured between the 2015 and 2025 annual averages.
- `index_change_pct` uses the price index (`Index`), which tracks like-for-like price changes and is not affected by the mix of homes sold.
- Boroughs: Bexley, Bromley, Croydon, Greenwich, Kingston upon Thames, Lambeth, Lewisham, Merton, Southwark, Sutton, Wandsworth.
