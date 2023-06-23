# Cases Newark Spyder

A Python scraper for collecting property tax records from the [Newark NJ tax portal](https://taxes.ci.newark.nj.us). Paginates through listing pages, extracts property detail URLs, and scrapes individual property records.

## Features

- Paginated listing page scraper
- Property detail extraction via XPath
- Threaded scraping with configurable worker count
- Automatic separation of records with/without balance
- Resume support via scraped URL tracking
- CSV and JSON export

## Installation

```bash
pip install -e .
```

For development:

```bash
pip install -e ".[dev]"
```

## Configuration

Set the following environment variable:

| Variable | Description |
|---|---|
| `NEWARK_COOKIE` | Session cookie for the tax portal |

## Usage

```bash
python -m newark_spyder --start 1 --end 6078 --threads 10 --output output/
```

## Testing

```bash
pytest
```

## Project Structure

```
newark_spyder/
├── __init__.py
├── __main__.py          # CLI entry point
├── config.py            # Constants and env config
├── runner.py            # Scraping pipeline orchestrator
├── utils.py             # List splitting, URL tracking, CSV merge
├── models/
│   └── property.py      # PropertyRecord dataclass
├── spiders/
│   ├── listing_spider.py  # Listing page URL collector
│   └── detail_spider.py   # Property detail extractor
└── exporters/
    ├── csv_exporter.py
    └── json_exporter.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Run `pytest` before submitting
