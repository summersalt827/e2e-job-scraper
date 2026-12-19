# e2e-job-scraper

**Job postings scraper toolkit** — fetch a company's open roles, filter by location, and extract structured signals (years of experience, salary range, remote/hybrid) with regex patterns. Built as the data-collection layer for the [resume-agent](https://github.com/summersalt827/resume-agent) pipeline.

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

## The three regex patterns (reusable)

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
