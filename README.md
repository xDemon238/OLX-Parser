# OLX Parser

A parser that tracks OLX listings in a chosen category and keeps them in a SQLite database: new listings are added, the ones that disappeared are removed.

## Features

- Parses a listing page set in `settings.json`, up to a set number of listings.
- Opens each new listing for details: title, price, condition, location, date, photo, seller and description.
- Stores listings in SQLite and skips the ones that are already saved.
- Removes listings from the database once they are no longer on the page.
- Turns "today" in listing dates into a full date.

## Tech stack

- Python 3.10+
- requests: page downloads
- beautifulsoup4: HTML parsing
- SQLite3: database

## Project structure

```text
OLX-Parser/
├── main.py              Page parsing and database updates
├── modules/
│   ├── DB.py            SQLite: add, read and delete listings
│   ├── date.py          Today's date in the OLX format
│   └── soup.py          Page download with headers
└── requirements.txt
```

## How it was made

I wrote it myself. AI only helped with small things.
