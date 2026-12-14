# Toronto labour market analysis

**Marcelo Farez · Toronto Metropolitan University · Applied economics**

Among hourly Job Bank postings in the City of Toronto, the share listing a minimum of **$17.95** rose from **2.2% in September to 8.3% in October 2026**. The share at the previous minimum of $17.60 fell from 8.7% to 2.6%.

[Portfolio](https://github.com/MarceloF21) · [Research brief](docs/data/job_search_quant_2026-10.md) · [Results in JSON](docs/data/job_search_quant_2026-10.json) · [Wage calculations](job_search_quant/labour.py)

## Wage clustering around Ontario’s October 1 increase

| Postings first published in | Hourly-quoted | At $17.60 (old minimum) | At $17.95 (new minimum) | Below $17.95 |
|---|---:|---:|---:|---:|
| September 2026 | 2,378 | 207 (8.7%) | 53 (2.2%) | 252 (10.6%) |
| October 2026 | 2,396 | 62 (2.6%) | 200 (8.3%) | 86 (3.6%) |

The two monthly samples contain different jobs. This comparison cannot isolate the policy’s effect, establish compliance or tell us what workers earned.

![Toronto labour market dashboard](docs/images/labour_dashboard.png)

## October wage distribution

Job Bank recorded 3,168 postings for 3,894 vacancies in the City of Toronto. Of these, 3,141 had usable pay data. The tables below use hourly equivalents, while the comparison above uses only hourly quotes.

| October 2026, City of Toronto | Value |
|---|---|
| Median posted pay (IQR) | **$26.95**/hour ($20.85–$38.00) |
| At or above the Ontario minimum wage ($17.95) | 96% |
| At or above the GTA living wage ($27.20) | 49% |
| Part-time vs full-time median | $22.19 (n = 557) vs $28.56 (n = 2,531) (22% lower part-time median) |
| Entry-level median (high school or less, under a year of experience) | $21.00 (n = 322) |

| Skill level (NOC 2021 TEER) | Median pay | Postings |
|---|---:|---:|
| TEER 5: no formal education | $20.00 | 366 |
| TEER 4: high school | $21.00 | 731 |
| TEER 3: under 2 years of college or training | $26.50 | 474 |
| TEER 2: college or apprenticeship of 2 years or more | $36.00 | 703 |
| TEER 1: university degree | $45.01 | 590 |
| TEER 0: management | $37.75 | 262 |

## Coverage and limitations

Job Bank can overrepresent employers recruiting temporary foreign workers and occupations such as home child care. External postings contain fewer details, so the entry-level sample uses only Job Bank’s own postings. Differences across occupations and schedules may reflect the mix of advertised roles.

[Data sources, licences and conversion rules](DATA.md)

## Reproduce the study

Run from the repository root with Python 3.10 or newer. The tests use local fixtures. The last command downloads the two monthly Job Bank files and writes the report to `output/`.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests/test_labour.py
python -m job_search_quant labour --months 2026-09 2026-10
```
