# Quotes Web Scraper

A personal learning and portfolio project by Hilal Eksi. This Python script collects quotes, authors, and tags from the [Quotes to Scrape](https://quotes.toscrape.com/) practice website and exports them to Excel and CSV.

## Features

- Visits pages 1 through 10 using numbered pagination.
- Extracts the quote, its author, and its topic tags.
- Removes leading and trailing whitespace from extracted text.
- Saves one combined Excel file and one UTF-8 CSV file.
- Prints the record count and duplicate quote count. Duplicates are reported, not removed.
- Checks HTTP error responses and rejects unexpectedly empty pages.
- Pauses for one second between pages.

## Technologies

Python, Requests, BeautifulSoup, Pandas, and OpenPyXL.

## Setup and run

Use Python 3.10 or newer. Open a terminal in this project folder.

### Windows / PowerShell

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

### macOS / Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

An internet connection is required. Close the output workbook in Excel before running the script again.

## Output

Both files are written next to `main.py`, regardless of the terminal's current directory:

- `all_quotes.xlsx`
- `all_quotes.csv`

| Column | Description |
| --- | --- |
| Author | Name of the quote's author |
| Quote | Quote text |
| Tags | Comma-separated topic tags |

Running the script again replaces these output files. The exact row count depends on the website's contents at the time of the run.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Complete scraper and export script |
| `requirements.txt` | Python dependencies |
| `docs/LEARNING_TR.md` | Turkish notes covering the learning steps |
| `docs/PORTFOLIO.md` | English portfolio description |
| `.gitignore` | Excludes local environments, credentials, and temporary files |

## Scope

This is a practice project, not a completed client engagement. It is written for this website's HTML structure and its current ten-page layout. Adapting it to another website requires inspecting that site's HTML and changing the selectors and pagination. It does not implement JavaScript browser automation, login flows, or automatic retry/resume.

The scraped text remains attributed to its authors and source. This repository's project files do not grant rights to third-party content.

## Validation

On December 16, 2026, the script completed a live run across all 10 pages and exported 100 records with zero duplicate quotes. The included Excel and CSV files are generated outputs from that run. Future runs may differ if the website changes.
