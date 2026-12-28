#extract 
import os
import requests 
from dotenv import load_dotenv
import logging
import pandas as pd 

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
                    response.raise_for_status()
                    logger.info("fetching response status ") 
            except:
                    logger.exception(f"failed to fetch {repo}")
                    raise
            
            logger.info(f"fetched {repo} with the status {response.status_code}")
            rows.append(response.json()) 
        
    return rows
