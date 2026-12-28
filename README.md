# GitHub Repository ETL Pipeline

A batch ETL pipeline that collects statistics about popular data tools from the GitHub API, adds a few metrics, and loads the result into a Databricks table.

## How it works

```mermaid
flowchart LR
    A[GitHub API] --> B[Extract] --> C[Transform] --> D[Load] --> E[(Databricks table)]
```

1. **Extract:** fetches repository details from the GitHub API
2. **Transform:** builds a pandas table and calculates new metrics
3. **Load:** writes the table to Databricks using Databricks Connect

## Data

Repositories collected: `apache/airflow`, `dbt-labs/dbt-core`, `apache/spark`, `apache/kafka`, `pandas-dev/pandas`

Output table: `workspace.default.git_repo_datasets` (one row per repository)

| Column | Meaning |
|---|---|
| `repo_id`, `name`, `full_name`, `owner` | Repository identity |
| `license`, `language` | Licence and main programming language |
| `stars`, `forks` | Popularity counts |
| `open_issues` | Open issues and pull requests |
| `created_at`, `updated_at` | Timestamps in UTC |
| `age_years` | Years since the repository was created |
| `stars_per_year` | `stars` divided by age |
| `forks_per_star` | `forks` divided by `stars` |

## Setup

You need Python 3.12, the Databricks CLI and a Databricks workspace (Free Edition was used here).

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install "databricks-connect==17.3.*"
```

Log in to Databricks once:

```bash
databricks auth login --host https://YOUR-WORKSPACE.cloud.databricks.com --profile DEFAULT
```

Put any settings the code reads in a `.env` file. Never commit this file.

## Run

```bash
python src/pipeline.py
```

Check the result in the Databricks SQL Editor:

```sql
SELECT name, stars, stars_per_year
FROM workspace.default.git_repo_datasets
ORDER BY stars DESC;
```

## Design choices

- **Overwrite on each run:** the table always holds the latest snapshot, so rerunning does not create duplicate rows.
- **UTC timestamps:** the Spark session time zone is set to UTC so times stay consistent.
- **Logging:** each fetch and its HTTP status are logged.

## Next improvements

- Append each run with a run date to track growth over time
- Add tests and error handling
- Schedule the pipeline
- Package it with Docker
