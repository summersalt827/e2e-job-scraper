# e2e-job-scraper

**End-to-end job scraping pipeline** — collect job postings from careers pages and ATS APIs, then feed the structured data into the [resume-agent](https://github.com/summersalt827/resume-agent) matching and scoring workflow.

The data-collection layer of an AI job-search agent: **scrape → filter → extract signals → match**.

## What's inside

| File | Purpose |
|------|---------|
| `hud_scraper.py` | HUD careers pipeline: load jobs JSON → filter Singapore/Remote → group by department → extract years/salary/remote via regex |
| `hud_jobs_api.json` | Sample HUD jobs payload |
| `hud_jobs_ashby.html` / `hud_careers.html` | Page snapshots for scraping experiments |

## Usage

```bash
pip install -r requirements.txt   # stdlib only for now
python hud_scraper.py
```

Output: total jobs → SG/Remote count → per-department breakdown → first 5 roles.

## Reusable extraction patterns

```python
years_pat   = r"(\d+)\+\s*years"          # "3+ years of experience" → 3
salary_pat  = r"\$\d{1,3}(?:,\d{3})+"     # "$120,000" (skips "$16M" funding)
remote_pat  = r"singapore|remote|hybrid"  # location signal
```

## Roadmap

- [ ] Generalize to any Ashby-hosted careers page
- [ ] Feed structured results into resume-agent's application pool (`data/applications.json`)
- [ ] MySQL migration for the applications ledger

## License

MIT
