#extract 
import os
import requests 
from dotenv import load_dotenv
import logging
import pandas as pd 
import json

# preparing for logging 
logger = logging.getLogger(__name__)
# load the .env files for python, geting token from the api key
load_dotenv()
token = os.getenv("github_api_key")
headers = {"Authorization": f"Bearer {token}"}
REPOS=[
    "apache/airflow",
    "dbt-labs/dbt-core", 
    "apache/spark",
    "apache/kafka",
    "pandas-dev/pandas"
    ]


def extract():
    
    """Call the API for one repo and return the raw JSON. """
    rows=[]
    for repo in REPOS:

            url = f"https://api.github.com/repos/{repo}"
            logger.info(f"fetching {repo}...")
                
            try:
                    response = requests.get(url, headers=headers, timeout=30)
                    logger.info("")
                    response.raise_for_status()
            except:
                    logger.exception(f"failed to fetch {repo}")
                    raise
            
            logger.info(f"fetched {repo} with the status {response.status_code}")
            rows.append(response.json()) 
        
    return rows

'''

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler("pipeline.log"),   # saves to file
            logging.StreamHandler(),               # shows on screen
        ],
    )
    rows=[]
    for repo in REPOS:
        rows.append(extract(repo))
        

    

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    # 1. Collect
    rows = [extract(repo) for repo in REPOS]

    # 2. Save raw data untouched
    with open("raw_repos.json", "w") as f:
        json.dump(rows, f, indent=2)

    # 3. Peek at one record
    print(json.dumps(rows[0], indent=2))

    # 4. Flatten into a table
    df = pd.json_normalize(rows)
    cols = ["id", "full_name", "owner.login", "license.name", "language",
            "stargazers_count", "forks_count", "open_issues_count",
            "created_at", "updated_at"]
    df = df[cols]

    # 5. Profile
    print(df.to_string(index=False))
    df.info()                                  # types and blanks
    print(df.isnull().sum())                   # missing per column
    print("Duplicate ids:", df["id"].duplicated().sum())
    print(df.describe())                       # min, max, average'''