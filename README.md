# Lokalni vs parlamentarni izbori 2026

A one-page site comparing SNS and the student list per municipality: local
election results (2025 and 2026) next to the 2026 parliamentary results.

Live page: https://nikola93.github.io/lokalni-vs-parlamentarni/

## Data

All numbers are in [`rezultati/podaci.py`](rezultati/podaci.py):

- local results come from shared Google Sheets; for local elections the
  student list value is the main list running against SNS,
- parliamentary results come from
  [RIK](https://www.rik.parlament.gov.rs/542645/rezultati/) (snapshot
  05.11.2026 12:45, all polling stations processed); RIK percentages are
  computed against everyone who voted, invalid ballots included.

## Running locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

Run the tests:

```bash
python manage.py test rezultati
```

Export the page as one self-contained HTML file (CSS and JS inlined):

```bash
python manage.py izvezi_html _site/index.html
```

## Deployment

Every push to `main` runs the tests, exports the page and publishes it to
GitHub Pages (see [`.github/workflows/pages.yml`](.github/workflows/pages.yml)).
