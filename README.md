# e2e-job-scraper

**End-to-end job scraping pipeline** — collect job postings from careers pages and ATS APIs, then feed the structured data into the [resume-agent](https://github.com/summersalt827/resume-agent) matching and scoring workflow.

The data-collection layer of an AI job-search agent: **scrape → filter → extract signals → match**.

## Use cases

- **Scan a company's careers page without clicking through every role** — load the jobs JSON/HTML, filter Singapore/Remote, group by department, get the roles that matter.
- **Extract structured signals from messy job posts** — years / salary / remote pulled by regex, not an LLM: deterministic, free, and auditable.
- **Feed a job-application pipeline** — structured results flow into resume-agent's application pool (`data/applications.json`) → six-dimension JD match scoring → tailored resume.

## What's inside

| File | Purpose |
|------|---------|
| `hud_scraper.py` | HUD careers pipeline: load jobs JSON → filter Singapore/Remote → group by department → extract years/salary/remote via regex |
| `demand_scraper.py` | Demand-side lead harvester: n8n community forum latest topics + GitHub issues filtered by help-intent keywords → `leads_YYYY-MM-DD.md` |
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

## Same pattern, your workflow

We build scrapers and agent pipelines for business workflows with an evaluation discipline — assertions on every extraction, a human approval gate on anything irreversible. **Free workflow audit**: describe the data task you want automated and get a written breakdown of how we'd structure it.

→ [github.com/summersalt827](https://github.com/summersalt827) · issues and DMs welcome

## License

MIT
