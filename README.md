# GitHub Analytics

Lightweight ETL and analytics for GitHub event data. This repository contains scripts to extract, transform, load, and analyze GitHub event JSON files into CSV results for further analysis.


**Architecture Diagram**
GitHub API
    ↓
extract.py
    ↓
raw/*.json
    ↓
transform.py
    ↓
clean/*.csv
    ↓
load.py
    ↓
SQLite
    ↓
analytics.py

**Features**
Incremental ingestion
Deduplication
Metadata tracking
SQLite analytics
Transactional loading

**Quick overview:**
- **Extract**: `src/extract.py` reads raw JSON event files from `data/raw/`.
- **Transform**: `src/transform.py` normalizes and cleans extracted records.
- **Load**: `src/load.py` writes CSV output to `data/clean/`.
- **Analytics**: `src/analytics.py` performs example analyses on cleaned CSVs.

Repository layout
- `data/raw/` — raw JSON event files (example: `events.json`).
- `data/clean/` — generated CSV outputs (example: `events_result_*.csv`).
- `src/` — extraction/transform/load/analysis scripts.
- `sample_payload.json` — example event payload for development/testing.

Requirements
- Python 3.11 (project was developed with 3.11).
- See `requirements.txt` for exact pins.

Setup
1. Create and activate the virtual environment (this repo includes a `gitan` venv):

```bash
python3 -m venv gitan
source gitan/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

Usage
- To extract events from JSON files in `data/raw/`:

```bash
python src/extract.py
```

- To transform extracted records and produce cleaned CSV(s):

```bash
python src/transform.py
```

- To load or post-process CSVs (if applicable):

```bash
python src/load.py
```

- To run the included analytics examples:

```bash
python src/analytics.py
```

Notes & tips
- Use `sample_payload.json` when testing individual record parsing.
- Large raw files may require streaming or chunked processing (consider increasing memory or batching).

Contributing
- Open issues or PRs with improvements to parsing, normalization, or new analyses.

Contact
- For questions, open an issue in this repository.

