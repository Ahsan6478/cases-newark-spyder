# Cases Newark Spyder

A Python scraper for collecting property tax records from the [Newark NJ tax portal](https://taxes.ci.newark.nj.us). Paginates through listing pages, extracts property detail URLs, and scrapes individual property records.

## Features

- Paginated listing page scraper
- Property detail extraction via XPath
- Threaded scraping with configurable worker count
- Automatic separation of records with/without balance
- Resume support via scraped URL tracking
- CSV and JSON export

